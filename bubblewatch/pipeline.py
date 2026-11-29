from __future__ import annotations

import argparse
import json
import logging
import traceback
from datetime import datetime, timezone

import pandas as pd

from . import backtest, config, features, lppls_model, models, regime as regime_module, report, storage
from .ingest import capex, equities, fred, narrative, sec_edgar

logger = logging.getLogger("bubblewatch.pipeline")


def _recent_runs() -> list[dict]:
    path = config.LOGS_DIR / "runs.jsonl"
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    today = datetime.now(timezone.utc).strftime(config.RUN_DATE_FMT)
    todays = [line for line in lines if f'"{today}' in line]
    keep, seen = [], set()
    for line in reversed(todays):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("source") not in seen:
            seen.add(d["source"])
            keep.append(d)
    return list(reversed(keep))


def run(report_only: bool = False) -> None:
    storage.configure_logging()

    if not report_only:
        for name, module in [
            ("equities", equities),
            ("fred", fred),
            ("sec_edgar", sec_edgar),
            ("capex", capex),
            ("narrative", narrative),
        ]:
            try:
                module.run()
            except Exception as exc:  # noqa: BLE001
                storage.log_run(name, "crashed", detail=f"{type(exc).__name__}: {exc}"[:200])
                traceback.print_exc()

    market = storage.read_table("market_prices")
    fred_df = storage.read_table("fred_daily")
    sec_df = storage.read_table("sec_fundamentals")
    nar_df = storage.read_table("narrative_daily")

    frame: pd.DataFrame | None = None
    hmm_p_stress_series: pd.Series | None = None
    lppls_hist: dict | None = None

    if market is not None and not market.empty:
        frame = features.build_feature_frame(market, fred_df, sec=sec_df, narrative=nar_df)
        closes = features.market_closes(market)
        rets = (
            closes[[c for c in config.AI_COMPLEX if c in closes.columns]]
            .mean(axis=1)
            .pct_change(fill_method=None)
            .dropna()
        )
        idx = features.basket_index(closes.pct_change(fill_method=None), config.AI_COMPLEX).dropna()

        # 1. Strictly Causal Expanding-Window HMM Regime Detection
        try:
            hmm_p_stress_series = regime_module.expanding_causal_p_stress(rets, min_train=180, refit_stride=21)
            if hmm_p_stress_series is not None and not hmm_p_stress_series.dropna().empty:
                frame["p_stress"] = hmm_p_stress_series.reindex(frame.index).ffill(limit=5)
        except Exception as exc:  # noqa: BLE001
            storage.log_run("hmm_regime", "error", detail=str(exc)[:200])

        snap, alerts = features.current_snapshot(frame=frame)

        try:
            detector = regime_module.HMMRegimeDetector(n_components=2, n_iter=150, random_state=42)
            detector.fit(rets)
            hmm_res = detector.latest_state(rets)
            if hmm_res.get("status") == "ok":
                snap["p_stress"] = hmm_res.get("p_stress")
                snap["p_expansion"] = hmm_res.get("p_expansion")
                snap["hmm_regime"] = hmm_res.get("regime_state")
                snap["hmm_persistence"] = hmm_res.get("persistence")
                snap["hmm_expected_duration_days"] = hmm_res.get("expected_duration_days")
                if hmm_res.get("p_stress", 0) >= 0.80:
                    alerts.append(
                        f"Causal HMM detects elevated turbulence regime (P_stress = {hmm_res['p_stress']:.0%})"
                    )
        except Exception as exc:  # noqa: BLE001
            storage.log_run("hmm_regime", "error", detail=str(exc)[:200])

        # 2. Filimonov-Sornette Multiscale DS-LPPLS Singularity Confidence & Trust
        try:
            lppls_res = lppls_model.compute_lppls_hazard(idx)
            if lppls_res.get("status") == "ok":
                snap["lppls_confidence"] = lppls_res.get("confidence")
                snap["lppls_trust"] = lppls_res.get("trust")
                snap["lppls_antibubble_conf"] = lppls_res.get("antibubble_confidence")
                snap["lppls_hazard_level"] = lppls_res.get("hazard_level")
                snap["lppls_median_tc_days"] = lppls_res.get("median_days_to_tc")
                snap["lppls_iqr_tc_days"] = lppls_res.get("iqr_days_to_tc")
                if lppls_res.get("confidence", 0) >= 0.30:
                    tc_days = lppls_res.get("median_days_to_tc")
                    alerts.append(
                        f"DS-LPPLS singularity alert ({lppls_res['confidence']:.0%} conf, "
                        f"trust {lppls_res.get('trust', 0):.0%}; critical tc ~{tc_days}d)"
                    )
            lppls_hist = lppls_model.compute_lppls_history(idx, lookback_days=120, step=10, max_searches=8)
        except Exception as exc:  # noqa: BLE001
            storage.log_run("lppls", "error", detail=str(exc)[:200])
    else:
        snap, alerts = features.current_snapshot()

    regime = features.classify_regime(snap)
    proxy = models.train_direction_model(hmm_p_stress_series=hmm_p_stress_series)
    preds = models.direction_predictions(proxy)

    bt = (
        backtest.run_walkforward_backtest(frame, proxy)
        if frame is not None and not frame.empty and proxy.get("status") == "ok"
        else {"status": "no_data"}
    )

    try:
        features.build_and_store(snap)
    except Exception as exc:  # noqa: BLE001
        storage.log_run("features_store", "error", detail=str(exc)[:200])

    if not report_only:
        try:
            models.append_run_to_ledger(snap, regime, proxy, preds)
        except Exception as exc:  # noqa: BLE001
            storage.log_run("ledger", "error", detail=str(exc)[:200])

    leaderboard = None
    try:
        leaderboard = models.evaluate_ledger()
    except Exception as exc:  # noqa: BLE001
        storage.log_run("eval", "error", detail=str(exc)[:200])

    content = report.render(
        snap=snap,
        alerts=alerts,
        regime=regime,
        proxy=proxy,
        preds=preds,
        source_status=_recent_runs(),
        leaderboard=leaderboard,
        backtest_res=bt,
    )
    out = report.write_digest(content)
    print(f"digest written: {out}")

    try:
        from . import webgen

        page = webgen.build(
            state={
                "proxy": proxy,
                "preds": preds,
                "snap": snap,
                "alerts": alerts,
                "regime": regime,
                "frame": frame,
                "backtest": bt,
                "lppls_hist": lppls_hist,
            }
        )
        print(f"dashboard written: {page}")
    except Exception as exc:  # noqa: BLE001
        storage.log_run("webgen", "error", detail=f"{type(exc).__name__}: {exc}"[:200])
        traceback.print_exc()

    temp = snap.get("temperature")
    print(f"temperature={temp if temp is not None else '?'} band={snap.get('temperature_band', 'unknown')} regime={regime[0]}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="bubblewatch")
    parser.add_argument("command", choices=["run", "report", "eval", "sql"])
    parser.add_argument("query", nargs="?", default=None, help="SQL query when command=sql")
    args = parser.parse_args()
    if args.command == "run":
        run()
    elif args.command == "report":
        run(report_only=True)
    elif args.command == "eval":
        board = models.evaluate_ledger()
        print(board.to_string(index=False) if not board.empty else "no scored predictions yet")
    elif args.command == "sql":
        if not args.query:
            parser.error("sql command requires a query string")
        print(storage.sql(args.query).to_string(index=False))


if __name__ == "__main__":
    main()
