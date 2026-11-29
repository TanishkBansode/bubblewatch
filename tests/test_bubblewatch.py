import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from bubblewatch import backtest, config, econometrics, features, lppls_model, models, regime, storage, webgen
from bubblewatch.ingest import sec_edgar


class TestBubbleWatchFeatures(unittest.TestCase):
    def setUp(self):
        dates = pd.date_range("2024-01-01", periods=150, freq="B")
        np.random.seed(42)
        p_nvda = 100.0 * np.cumprod(1.0 + np.random.normal(0.001, 0.02, size=len(dates)))
        p_spy = 400.0 * np.cumprod(1.0 + np.random.normal(0.0005, 0.01, size=len(dates)))

        rows = []
        for d, v in zip(dates, p_nvda):
            rows.append({"date": d.strftime("%Y-%m-%d"), "symbol": "NVDA", "close": v})
        for d, v in zip(dates, p_spy):
            rows.append({"date": d.strftime("%Y-%m-%d"), "symbol": "SPY", "close": v})
        self.market_df = pd.DataFrame(rows)

    def test_basket_index(self):
        closes = self.market_df.pivot_table(index="date", columns="symbol", values="close", aggfunc="last")
        rets = closes.pct_change(fill_method=None)
        idx = features.basket_index(rets, ["NVDA"])
        self.assertIsInstance(idx, pd.Series)
        valid = idx.dropna()
        self.assertFalse(valid.empty)
        expected_first = 1.0 + rets["NVDA"].dropna().iloc[0]
        self.assertAlmostEqual(valid.iloc[0], expected_first, places=4)

    def test_market_closes(self):
        closes = features.market_closes(self.market_df)
        self.assertIn("NVDA", closes.columns)
        self.assertIn("SPY", closes.columns)
        self.assertEqual(len(closes), 150)

    def test_roll_z(self):
        s = pd.Series(np.linspace(10, 20, 120))
        df = pd.DataFrame({"val": s})
        z = features._roll_z(df, "val", window=100, min_periods=50)
        self.assertTrue(pd.isna(z.iloc[0]))
        self.assertFalse(pd.isna(z.iloc[-1]))
        self.assertGreater(z.iloc[-1], 0)

    def test_add_temperature_bounds(self):
        dates = pd.date_range("2024-01-01", periods=120, freq="B")
        df = pd.DataFrame(index=dates)
        for g in config.GAUGES:
            df[g["source"]] = np.random.normal(0.0, 1.0, size=len(dates))

        res = features.add_temperature(df)
        self.assertIn("temperature", res.columns)
        self.assertIn("temperature_v3", res.columns)
        valid_temps = res["temperature"].dropna()
        self.assertTrue((valid_temps >= 0.0).all())
        self.assertTrue((valid_temps <= 100.0).all())

    def test_classify_regime(self):
        snap_expansion = {"ai_drawdown_250d": -0.05, "ai_mom_20d": 0.05, "ai_mom_60d": 0.10, "temperature": 55.0}
        reg, _ = features.classify_regime(snap_expansion)
        self.assertEqual(reg, "expansion")

        snap_contraction = {"ai_drawdown_250d": -0.28, "ai_mom_20d": -0.05, "ai_mom_60d": -0.15, "temperature": 30.0}
        reg, _ = features.classify_regime(snap_contraction)
        self.assertEqual(reg, "contraction")

        snap_hmm_stress = {"ai_drawdown_250d": -0.10, "ai_mom_20d": 0.01, "ai_mom_60d": 0.02, "p_stress": 0.95}
        reg, _ = features.classify_regime(snap_hmm_stress)
        self.assertEqual(reg, "distribution")


class TestHMMRegimeDetector(unittest.TestCase):
    def test_regime_detector_fit(self):
        np.random.seed(42)
        calm = np.random.normal(0.001, 0.005, 100)
        turb = np.random.normal(-0.002, 0.03, 100)
        rets = pd.Series(np.concatenate([calm, turb]), index=pd.date_range("2024-01-01", periods=200, freq="B"))

        detector = regime.HMMRegimeDetector(n_components=2, n_iter=100, random_state=42)
        detector.fit(rets)
        probs = detector.predict_probabilities(rets, causal=True)

        self.assertIn("p_expansion", probs.columns)
        self.assertIn("p_stress", probs.columns)
        latest = detector.latest_state(rets)
        self.assertEqual(latest["status"], "ok")
        self.assertGreater(latest["p_stress"], 0.70)
        self.assertEqual(latest["regime_state"], "stress")

    def test_hmm_causal_filter_no_future_leakage(self):
        """Causal forward filter at t<=149 must be strictly invariant to future shocks appended after t=149."""
        np.random.seed(7)
        base_rets = pd.Series(
            np.concatenate([np.random.normal(0.001, 0.007, 100), np.random.normal(-0.001, 0.022, 50)]),
            index=pd.date_range("2024-01-01", periods=150, freq="B"),
        )
        det = regime.HMMRegimeDetector(n_components=2, n_iter=100, random_state=42).fit(base_rets)
        probs_prefix = det.predict_probabilities(base_rets, causal=True)["p_stress"].dropna()

        future_shock = pd.Series(
            np.random.normal(-0.04, 0.06, 50),
            index=pd.date_range(base_rets.index[-1] + pd.offsets.BDay(1), periods=50, freq="B"),
        )
        extended = pd.concat([base_rets, future_shock])
        probs_ext = det.predict_probabilities(extended, causal=True)["p_stress"].loc[probs_prefix.index]

        np.testing.assert_allclose(probs_prefix.to_numpy(), probs_ext.to_numpy(), atol=1e-10)


class TestEconometricsAndLPPLS(unittest.TestCase):
    def test_lppls_insufficient_history(self):
        short_idx = pd.Series([100.0, 101.0, 102.0])
        res = lppls_model.compute_lppls_hazard(short_idx)
        self.assertEqual(res["status"], "insufficient_history")
        self.assertEqual(res["confidence"], 0.0)

    def test_lppls_execution_and_keys(self):
        t = np.arange(120, dtype=float)
        p = 100.0 * np.exp(0.005 * t)
        idx = pd.Series(p, index=pd.date_range("2024-01-01", periods=120, freq="B"))
        res = lppls_model.compute_lppls_hazard(idx, windows=[90, 100], max_searches=5)
        self.assertEqual(res["status"], "ok")
        self.assertTrue(0.0 <= res["confidence"] <= 1.0)
        self.assertTrue(0.0 <= res["trust"] <= 1.0)
        self.assertIn("antibubble_confidence", res)

    def test_psy_bsadf_detects_explosive_bubble(self):
        rng = np.random.default_rng(123)
        dates = pd.date_range("2024-01-01", periods=140, freq="B")
        rw = pd.Series(100.0 * np.exp(np.cumsum(rng.normal(0.0, 0.01, 140))), index=dates)
        # Accelerating super-exponential path
        t = np.arange(140, dtype=float)
        exp_path = pd.Series(100.0 * np.exp(0.00022 * (t ** 2) + rng.normal(0.0, 0.002, 140)), index=dates)

        res_rw = econometrics.compute_psy_bsadf(rw, min_window=40, max_window=120, stride=5, bootstrap_reps=40)
        res_exp = econometrics.compute_psy_bsadf(exp_path, min_window=40, max_window=120, stride=5, bootstrap_reps=40)
        self.assertGreater(res_exp["latest_bsadf"], res_rw["latest_bsadf"])
        self.assertTrue(res_exp["exuberant"])

    def test_absorption_ratio_and_turbulence(self):
        rng = np.random.default_rng(42)
        dates = pd.date_range("2024-01-01", periods=180, freq="B")
        common = rng.normal(0, 0.02, 180)
        # Tightly coupled 6-asset panel
        coupled = pd.DataFrame({f"S{i}": 0.9 * common + rng.normal(0, 0.004, 180) for i in range(6)}, index=dates)
        # Independent 6-asset panel
        indep = pd.DataFrame({f"S{i}": rng.normal(0, 0.02, 180) for i in range(6)}, index=dates)

        ar_coupled = econometrics.compute_absorption_ratio(coupled, window=140, min_periods=100)["absorption_ratio"].dropna()
        ar_indep = econometrics.compute_absorption_ratio(indep, window=140, min_periods=100)["absorption_ratio"].dropna()
        self.assertGreater(ar_coupled.iloc[-1], ar_indep.iloc[-1] + 0.20)

        # Turbulence spike on out-of-distribution shock
        indep.iloc[-1] = np.array([0.12, -0.11, 0.14, -0.10, 0.11, -0.12])
        ti = econometrics.compute_turbulence_index(indep, window=140, min_periods=100, refit_stride=5)
        self.assertGreater(ti["turbulence_raw"].iloc[-1], ti["turbulence_raw"].iloc[:-1].median() * 5.0)

    def test_yang_zhang_volatility(self):
        dates = pd.date_range("2024-01-01", periods=60, freq="B")
        o = pd.Series(np.full(60, 100.0), index=dates)
        h = pd.Series(np.full(60, 102.0), index=dates)
        l = pd.Series(np.full(60, 98.0), index=dates)
        c = pd.Series(np.full(60, 100.5), index=dates)
        yz = econometrics.yang_zhang_volatility(o, h, l, c, window=20, min_periods=10).dropna()
        self.assertFalse(yz.empty)
        self.assertTrue((yz > 0.05).all())


class TestSECEdgarParser(unittest.TestCase):
    def test_sec_edgar_ytd_deaccumulation_and_first_filed(self):
        payload = {
            "facts": {
                "us-gaap": {
                    "PaymentsToAcquirePropertyPlantAndEquipment": {
                        "units": {
                            "USD": [
                                {"start": "2025-01-01", "end": "2025-03-31", "val": 10e9, "form": "10-Q", "fp": "Q1", "filed": "2025-04-28"},
                                # Cumulative 6M in Q2
                                {"start": "2025-01-01", "end": "2025-06-30", "val": 25e9, "form": "10-Q", "fp": "Q2", "filed": "2025-07-29"},
                                # Cumulative 9M in Q3
                                {"start": "2025-01-01", "end": "2025-09-30", "val": 45e9, "form": "10-Q", "fp": "Q3", "filed": "2025-10-29"},
                                # Full Year 10-K + comparative Q1 restatement check
                                {"start": "2025-01-01", "end": "2025-12-31", "val": 70e9, "form": "10-K", "fp": "FY", "filed": "2026-02-04"},
                                {"start": "2025-01-01", "end": "2025-03-31", "val": 10e9, "form": "10-Q", "fp": "Q1", "filed": "2026-04-28"},
                            ]
                        }
                    },
                    "NetCashProvidedByUsedInOperatingActivities": {
                        "units": {
                            "USD": [
                                {"start": "2025-01-01", "end": "2025-03-31", "val": 20e9, "form": "10-Q", "fp": "Q1", "filed": "2025-04-28"},
                                {"start": "2025-01-01", "end": "2025-06-30", "val": 42e9, "form": "10-Q", "fp": "Q2", "filed": "2025-07-29"},
                                {"start": "2025-01-01", "end": "2025-09-30", "val": 66e9, "form": "10-Q", "fp": "Q3", "filed": "2025-10-29"},
                                {"start": "2025-01-01", "end": "2025-12-31", "val": 95e9, "form": "10-K", "fp": "FY", "filed": "2026-02-04"},
                            ]
                        }
                    },
                }
            }
        }
        qdf = sec_edgar.parse_company_facts("TEST", payload)
        self.assertEqual(qdf["period"].tolist(), ["2025Q1", "2025Q2", "2025Q3", "2025Q4"])
        np.testing.assert_allclose(qdf["capex_usd_b"].to_numpy(), [10.0, 15.0, 20.0, 25.0], atol=1e-6)
        np.testing.assert_allclose(qdf["fcf_usd_b"].to_numpy(), [10.0, 7.0, 4.0, 4.0], atol=1e-6)
        # Q1 must retain its original 2025-04-28 first_filed date, not 2026 comparative filing
        self.assertEqual(qdf.loc[qdf["period"] == "2025Q1", "filed"].iloc[0], "2025-04-28")


class TestModelsAndCalibration(unittest.TestCase):
    def test_brier_decomposition(self):
        y_true = np.array([1, 0, 1, 1, 0, 1, 0, 0, 1, 1])
        y_prob = np.array([0.7, 0.3, 0.8, 0.6, 0.4, 0.65, 0.35, 0.2, 0.75, 0.8])
        decomp = models.brier_decomposition(y_true, y_prob, n_bins=5)
        self.assertIn("brier", decomp)
        self.assertIn("uncertainty", decomp)
        self.assertIn("reliability", decomp)
        self.assertIn("resolution", decomp)
        self.assertGreater(decomp["uncertainty"], 0.0)
        self.assertGreaterEqual(decomp["reliability"], 0.0)

    def test_make_supervised_purging(self):
        dates = pd.date_range("2024-01-01", periods=100, freq="B")
        feats = pd.DataFrame({"ai_mom_20d": np.random.randn(100), "ai_mom_60d": np.random.randn(100)}, index=dates)
        idx = pd.Series(np.cumprod(1.0 + np.random.randn(100) * 0.01), index=dates)

        sup = models.make_supervised(feats, idx, horizon_days=5, x_cols=["ai_mom_20d", "ai_mom_60d"])
        self.assertEqual(len(sup), 95)
        self.assertIn("target", sup.columns)
        self.assertIn("t1", sup.columns)
        self.assertFalse(sup["target"].isna().any())

    def test_purged_kfold_no_overlap(self):
        dates = pd.date_range("2024-01-01", periods=120, freq="B")
        X = pd.DataFrame({"f1": np.arange(120, dtype=float)}, index=dates)
        t1 = pd.Series(dates, index=dates).shift(-5).bfill()
        pkf = models.PurgedKFold(n_splits=4, embargo_pct=0.05)
        for tr_idx, te_idx in pkf.split(X, t1):
            te_start = dates[te_idx[0]]
            te_end = dates[te_idx[-1]]
            prior_tr = [i for i in tr_idx if i < te_idx[0]]
            for i in prior_tr:
                self.assertLess(t1.iloc[i], te_start)
            post_tr = [i for i in tr_idx if i > te_idx[-1]]
            for i in post_tr:
                self.assertGreater(dates[i], te_end)

    def test_statistical_evaluation_and_sharpe(self):
        rng = np.random.default_rng(9)
        y = rng.integers(0, 2, size=100).astype(float)
        p_good = np.where(y == 1, 0.75, 0.25)
        p_bad = np.full(100, 0.50)
        dm = models.diebold_mariano_test(y, p_good, p_bad, horizon=5)
        self.assertLess(dm["dm_stat"], -5.0)
        self.assertLess(dm["p_value"], 0.01)

        pt = models.pesaran_timmermann_test(y, p_good >= 0.5)
        self.assertGreater(pt["pt_stat"], 5.0)

        pos_rets = pd.Series(rng.normal(0.002, 0.01, size=250))
        psr = backtest.probabilistic_sharpe_ratio(pos_rets)
        dsr = backtest.deflated_sharpe_ratio(pos_rets, n_trials=4)
        self.assertGreater(psr, 0.90)
        self.assertLessEqual(dsr, psr)

    def test_direction_predictions_structure(self):
        proxy = {
            "status": "ok",
            "p_ai_up_5d": 0.62,
            "p_ai_up_21d": 0.70,
            "p_tail_down_5pct_21d": 0.09,
            "p_ai_beat_spy_21d": 0.55,
            "train_base_rate": 0.60,
            "asof": "2026-10-30",
        }
        preds = models.direction_predictions(proxy)
        self.assertEqual(len(preds), 4)
        targets = [p["target"] for p in preds]
        self.assertIn("AI_complex_dir_5d", targets)
        self.assertIn("AI_complex_dir_21d", targets)
        self.assertIn("AI_complex_tail_21d", targets)
        self.assertIn("AI_complex_excess_21d", targets)

    def test_p_stress_and_vix_in_model_features(self):
        self.assertIn("p_stress", features.MODEL_FEATURES)
        self.assertIn("vix_cls", features.MODEL_FEATURES)
        self.assertIn("vix_term_proxy", features.MODEL_FEATURES)
        self.assertIn("absorption_ratio", features.MODEL_FEATURES)
        self.assertIn("bsadf_stat", features.MODEL_FEATURES)


class TestWebgenAndStorageIntegration(unittest.TestCase):
    def test_atomic_parquet_duckdb_and_webgen_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            orig_lake = config.LAKE_DIR
            orig_web = webgen._WEB_DIR
            try:
                config.LAKE_DIR = tmp_path / "lake"
                webgen._WEB_DIR = tmp_path / "web"

                df = pd.DataFrame([{"date": "2026-01-02", "symbol": "NVDA", "close": 100.0}])
                n = storage.write_table(df, "market_prices", ["symbol", "date"])
                self.assertEqual(n, 1)
                qdf = storage.sql("SELECT symbol, close FROM market_prices")
                self.assertEqual(len(qdf), 1)
                self.assertEqual(qdf["symbol"].iloc[0], "NVDA")

                html_path = webgen.build(
                    state={
                        "snap": {"asof": "2026-01-02", "temperature": 55.0, "temperature_band": "warm"},
                        "alerts": [],
                        "regime": ("expansion", "synthetic test"),
                        "proxy": {"status": "ok", "p_ai_up_5d": 0.55, "tournament": []},
                        "preds": [{"target": "AI_complex_dir_5d", "horizon_days": 5, "p_model": 0.55, "p_constant": 0.5, "note": "test"}],
                        "backtest": {"status": "no_data"},
                    }
                )
                content = html_path.read_text(encoding="utf-8")
                self.assertNotIn("__BUBBLEWATCH_PAYLOAD__", content)
                self.assertNotIn("ENGINE v2", content)
                self.assertIn("ENGINE V4", content.upper())
            finally:
                config.LAKE_DIR = orig_lake
                webgen._WEB_DIR = orig_web

    def test_visualizer_causal_snapping_and_registry_coverage(self):
        labs = {m["lab"] for m in config.FRONTIER_MODEL_RELEASES}
        self.assertEqual(
            labs,
            {"OpenAI", "Google", "Anthropic", "Meta", "DeepSeek", "xAI", "Alibaba", "Mistral"},
        )
        self.assertGreaterEqual(len(config.FRONTIER_MODEL_RELEASES), 60)
        dates_cfg = [m["date"] for m in config.FRONTIER_MODEL_RELEASES]
        self.assertEqual(dates_cfg, sorted(dates_cfg))

        # Build synthetic trading calendar spanning Llama 4 weekend (2025-04-04 Fri -> 2025-04-07 Mon)
        bdays = pd.bdate_range("2025-01-02", "2025-05-30")
        rng = np.random.default_rng(7)
        frame = pd.DataFrame(
            {
                "temperature": np.linspace(45.0, 62.0, len(bdays)),
                "temperature_v3": np.linspace(40.0, 58.0, len(bdays)),
                "bsadf_stat": rng.normal(0.5, 0.4, len(bdays)),
            },
            index=bdays,
        )
        rows = []
        for sym, base in (("NVDA", 120.0), ("SPY", 550.0), ("GOOGL", 170.0), ("MSFT", 410.0)):
            px = base * np.cumprod(1.0 + rng.normal(0.001, 0.015, len(bdays)))
            for dt, p in zip(bdays, px):
                rows.append({"date": dt.strftime("%Y-%m-%d"), "symbol": sym, "close": float(p), "adj_close": float(p)})
        mkt = pd.DataFrame(rows)
        charts = {"rebase": {"dates": bdays.strftime("%Y-%m-%d").tolist(), "ai": list(np.linspace(100.0, 125.0, len(bdays)))}}

        vis = webgen._build_visualizer_payload(frame, charts, market=mkt)
        by_name = {m["name"]: m for m in vis["models"]}
        self.assertIn("Llama 4", by_name)
        self.assertEqual(by_name["Llama 4"]["market_date"], "2025-04-07")
        self.assertGreaterEqual(by_name["DeepSeek-R1"]["market_date"], "2025-01-20")
        self.assertIsNotNone(by_name["Llama 4"]["ai_ar0"])
        self.assertIsNotNone(vis["eventStudy"]["aiAr0"]["pVal"])



if __name__ == "__main__":
    unittest.main()
