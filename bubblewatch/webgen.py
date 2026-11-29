from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

import pandas as pd

from . import backtest, config, features, lppls_model, models, regime as regime_module, storage
from .features import basket_index, market_closes

_WEB_DIR = config.BASE_DIR / "web"
_TEMPLATES_DIR = Path(__file__).parent / "templates"
_TEMPLATE = _TEMPLATES_DIR / "dashboard.html"
_VIS_TEMPLATE = _TEMPLATES_DIR / "visualizer.html"
_PLACEHOLDER = "__BUBBLEWATCH_PAYLOAD__"
_VIS_PLACEHOLDER = "__BUBBLEWATCH_VISUALIZER_PAYLOAD__"

_STATIC_PAGES = [
    "about.html",
    "guide.html",
    "method.html",
    "plain.html",
    "legal.html",
    "disclaimer.html",
    "terms.html",
    "privacy.html",
]
_ASSETS_DIR = _TEMPLATES_DIR / "assets"


def _clean_series_list(s: pd.Series, decimals: int = 3) -> list[float | None]:
    return [None if pd.isna(v) else round(float(v), decimals) for v in s]


def _rebased(closes: pd.DataFrame, series: dict[str, pd.Series]) -> dict:
    if not series:
        return {}
    starts = []
    for s in series.values():
        valid = s.dropna()
        if not valid.empty:
            starts.append(valid.index[0])
    if not starts:
        return {}
    common_start = min(starts)
    full = closes.index[closes.index >= common_start]
    out: dict[str, Any] = {"dates": [d.strftime("%Y-%m-%d") for d in full]}
    for name, s in series.items():
        s2 = s.reindex(full).ffill()
        first_valid = s2.first_valid_index()
        if first_valid is None:
            out[name] = [None] * len(full)
            continue
        base = float(s2.loc[first_valid])
        out[name] = [
            round(float(v) / base * 100.0, 2) if pd.notna(v) and base != 0 else None
            for v in s2
        ]
    return out


def _chart_frames(
    market: pd.DataFrame,
    frame: pd.DataFrame | None = None,
    fred: pd.DataFrame | None = None,
    sec: pd.DataFrame | None = None,
    narrative: pd.DataFrame | None = None,
) -> tuple[dict, pd.DataFrame]:
    closes = market_closes(market)
    rets = closes.pct_change(fill_method=None)
    ai_idx = basket_index(rets, config.AI_COMPLEX).dropna()

    trio_series = {"ai": ai_idx}
    if "SPY" in closes.columns:
        trio_series["spx"] = closes["SPY"]
    if "RSP" in closes.columns:
        trio_series["eqw"] = closes["RSP"]
    rebase = _rebased(closes, trio_series)

    duo = {"ai": ai_idx}
    power = basket_index(rets, config.POWER_THEME)
    if not power.dropna().empty:
        duo["power"] = power
    if "SMH" in closes.columns:
        duo["smh"] = closes["SMH"]
    if "ARKK" in closes.columns:
        duo["arkk"] = closes["ARKK"]
    theme = _rebased(closes, duo)

    if frame is None:
        frame = features.build_feature_frame(market, fred, sec=sec, narrative=narrative)

    valid_temp = frame.dropna(subset=["temperature"])
    temp_chart = {
        "dates": valid_temp.index.strftime("%Y-%m-%d").tolist(),
        "values": [round(float(v), 1) for v in valid_temp["temperature"]],
        "v3_values": _clean_series_list(valid_temp["temperature_v3"], 1) if "temperature_v3" in valid_temp.columns else [],
    }

    oas_chart: dict[str, Any] = {"dates": [], "hy": [], "ig": []}
    if "hy_oas" in frame.columns:
        oas_valid = frame.dropna(subset=["hy_oas"])
        if not oas_valid.empty:
            oas_chart = {
                "dates": oas_valid.index.strftime("%Y-%m-%d").tolist(),
                "hy": _clean_series_list(oas_valid["hy_oas"], 2),
                "ig": _clean_series_list(oas_valid["ig_oas"], 2) if "ig_oas" in oas_valid.columns else [],
            }

    # Econometric & Systemic Fragility charts
    econ_mask = frame[["absorption_ratio", "bsadf_stat", "vix_term_ratio"]].notna().any(axis=1) if all(
        c in frame.columns for c in ("absorption_ratio", "bsadf_stat", "vix_term_ratio")
    ) else pd.Series(False, index=frame.index)
    econ_df = frame.loc[econ_mask]
    psy_meta = frame.attrs.get("psy_meta") or {}
    econ_chart = {
        "dates": econ_df.index.strftime("%Y-%m-%d").tolist(),
        "bsadf": _clean_series_list(econ_df["bsadf_stat"], 3) if "bsadf_stat" in econ_df.columns else [],
        "crit_95": psy_meta.get("crit_95"),
        "ar": _clean_series_list(econ_df["absorption_ratio"], 3) if "absorption_ratio" in econ_df.columns else [],
        "ar_shift": _clean_series_list(econ_df["ar_shift"], 2) if "ar_shift" in econ_df.columns else [],
        "turbulence": _clean_series_list(econ_df["turbulence_20d"], 2) if "turbulence_20d" in econ_df.columns else [],
        "avg_corr": _clean_series_list(econ_df["avg_corr_20d"], 3) if "avg_corr_20d" in econ_df.columns else [],
        "vix_ratio": _clean_series_list(econ_df["vix_term_ratio"], 3) if "vix_term_ratio" in econ_df.columns else [],
        "vrp_spy": _clean_series_list(econ_df["vrp_spy"] * 100.0, 3) if "vrp_spy" in econ_df.columns else [],
        "p_stress": _clean_series_list(econ_df["p_stress"], 3) if "p_stress" in econ_df.columns else [],
    }

    nar_chart: dict[str, Any] = {"dates": [], "wiki_bubble": [], "hn_share": [], "hn_stories": []}
    if narrative is not None and not narrative.empty:
        nd = narrative.sort_values("date").tail(180)
        nar_chart = {
            "dates": nd["date"].tolist(),
            "wiki_bubble": _clean_series_list(nd["wiki_ai_bubble_views"], 0) if "wiki_ai_bubble_views" in nd.columns else [],
            "wiki_nvda": _clean_series_list(nd["wiki_nvda_views"], 0) if "wiki_nvda_views" in nd.columns else [],
            "hn_stories": _clean_series_list(nd["hn_bubble_stories"], 0) if "hn_bubble_stories" in nd.columns else [],
            "hn_share": _clean_series_list(nd["hn_bubble_share"] * 100.0, 1) if "hn_bubble_share" in nd.columns else [],
        }

    return {
        "rebase": rebase,
        "theme": theme,
        "temp": temp_chart,
        "oas": oas_chart,
        "econ": econ_chart,
        "narrative": nar_chart,
    }, frame


_PCT_DECIMAL_KEYS = {
    "temp_confidence",
    "ai_mom_5d",
    "ai_mom_20d",
    "ai_mom_60d",
    "ai_mom_126d",
    "ai_mom_250d",
    "ai_cum_500d",
    "ai_drawdown_250d",
    "ai_drawdown_500d",
    "ai_breadth_20d",
    "ai_dispersion_20d",
    "ai_dvol_share",
    "rs_ai_spx_60d",
    "rs_ai_rsp_60d",
    "rs_spy_rsp_60d",
    "smh_qqq_rs_60d",
    "arkk_spy_rs_60d",
    "power_mom_60d",
    "btc_mom_30d",
    "hyg_lqd_mom_20d",
    "yz_vol_ai_20d",
    "yz_vol_spy_20d",
    "p_stress",
    "lppls_confidence",
    "lppls_trust",
    "capex_to_ocf",
    "hn_bubble_share_7d",
}


def _indicator_rows(snap: dict) -> list[dict]:
    from .report import FEATURE_LABELS

    rows = []
    for key, label in FEATURE_LABELS:
        if key not in snap:
            continue
        v = snap[key]
        unit = ""
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            if key in _PCT_DECIMAL_KEYS:
                val = round(float(v) * 100.0, 2)
                unit = "%"
            elif key in ("hy_oas", "ig_oas", "hy_ig_spread", "rate_10y_proxy", "real_yield_10y", "breakeven_10y", "yield_curve_10y2y", "sofr", "capex_yoy_pct", "nvda_rev_yoy_pct", "nvda_gross_margin_pct"):
                val = round(float(v), 2)
                unit = "%"
            elif key == "hy_oas_chg_5d":
                val = round(float(v) * 100.0, 1)
                unit = " bp"
            elif key in ("capex_usd_b", "hyperscaler_ocf_usd_b", "hyperscaler_fcf_usd_b"):
                val = round(float(v), 1)
                unit = " $B"
            elif key == "capex_to_depr":
                val = round(float(v), 2)
                unit = "x"
            elif key in ("nvda_dio_days", "capex_age_days", "lppls_median_tc_days"):
                val = round(float(v), 1)
                unit = " d"
            else:
                val = round(float(v), 3) if abs(float(v)) < 10 else round(float(v), 2)
        else:
            val = v
        rows.append({"key": key, "label": label, "value": val, "unit": unit})
    return rows


def _fundamentals(capex: pd.DataFrame | None, sec: pd.DataFrame | None) -> dict:
    if sec is not None and not sec.empty:
        df = sec.sort_values("period")
        return {
            "source": "SEC EDGAR XBRL (10-Q / 10-K)",
            "periods": df["period"].tolist(),
            "capex": _clean_series_list(df["hyperscaler_capex_usd_b"], 1),
            "ocf": _clean_series_list(df["hyperscaler_ocf_usd_b"], 1),
            "fcf": _clean_series_list(df["hyperscaler_fcf_usd_b"], 1),
            "depr": _clean_series_list(df["hyperscaler_depr_usd_b"], 1),
            "capex_to_ocf": _clean_series_list(df["capex_to_ocf"] * 100.0, 1),
            "capex_to_depr": _clean_series_list(df["capex_to_depr"], 2),
            "nvda_yoy": _clean_series_list(df["nvda_rev_yoy_pct"], 1),
            "nvda_gm": _clean_series_list(df["nvda_gross_margin_pct"], 1),
            "nvda_dio": _clean_series_list(df["nvda_dio_days"], 1),
            "asof_filed": df["asof_filed"].astype(str).tolist(),
        }
    if capex is None or capex.empty:
        return {}
    df = capex.sort_values("period")
    return {
        "source": "Manual CSV",
        "periods": df["period"].tolist(),
        "capex": _clean_series_list(df["hyperscaler_capex_usd_b"], 1),
        "nvda_yoy": _clean_series_list(df["nvda_rev_yoy_pct"], 1),
    }


def _ledger_rows(limit: int = 30) -> list[dict]:
    if not config.LEDGER_PATH.exists():
        return []
    rows = []
    with open(config.LEDGER_PATH, encoding="utf-8") as fh:
        for line in fh:
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            for pred in rec.get("predictions", []):
                rows.append({
                    "date": rec.get("run_date"),
                    "target": pred.get("target"),
                    "p_model": pred.get("p_model"),
                    "p_const": pred.get("p_constant"),
                    "regime": rec.get("regime"),
                    "temperature": rec.get("temperature"),
                })
    return rows[-limit:]


def _build_visualizer_payload(frame: pd.DataFrame, charts: dict) -> dict[str, Any]:
    valid = frame.dropna(subset=["temperature"]).copy()
    dates = valid.index.strftime("%Y-%m-%d").tolist()
    temps = [round(float(v), 1) for v in valid["temperature"]]
    temps_v3 = _clean_series_list(valid["temperature_v3"], 1) if "temperature_v3" in valid.columns else []
    bsadf = _clean_series_list(valid["bsadf_stat"], 2) if "bsadf_stat" in valid.columns else []

    rebase = charts.get("rebase", {})
    ai_series = []
    if rebase.get("dates") and rebase.get("ai"):
        r_map = dict(zip(rebase["dates"], rebase["ai"]))
        ai_series = [r_map.get(d) for d in dates]

    models_out = []
    if dates:
        idx_dt = pd.to_datetime(dates)
        for m in config.FRONTIER_MODEL_RELEASES:
            target_dt = pd.Timestamp(m["date"])
            if target_dt < idx_dt.min() - pd.Timedelta(days=30):
                continue
            pos = int(abs(idx_dt - target_dt).argmin())
            temp_val = temps[pos]
            band = features.temperature_band(temp_val).capitalize()
            models_out.append({
                "name": m["name"],
                "lab": m["lab"],
                "date": m["date"],
                "color": m["color"],
                "notes": m["notes"],
                "market_date": dates[pos],
                "temp": temp_val,
                "band": band,
            })

    return {
        "generated": pd.Timestamp.now("UTC").isoformat(timespec="seconds"),
        "modelVersion": config.MODEL_VERSION,
        "series": {
            "dates": dates,
            "temps": temps,
            "temps_v3": temps_v3,
            "bsadf": bsadf,
            "ai_rebased": ai_series,
        },
        "models": models_out,
    }


def build(state: dict | None = None) -> Path:
    st = state or {}
    market = storage.read_table("market_prices")
    fred = storage.read_table("fred_daily")
    capex = storage.read_table("capex_quarterly")
    sec = storage.read_table("sec_fundamentals")
    narrative = storage.read_table("narrative_daily")

    frame: pd.DataFrame | None = st.get("frame")
    if frame is None and market is not None and not market.empty:
        frame = features.build_feature_frame(market, fred, sec=sec, narrative=narrative)

    if "snap" in st and "alerts" in st:
        snap, alerts = st["snap"], st["alerts"]
    else:
        snap, alerts = features.current_snapshot(frame=frame)

    hmm_p_stress_series = None
    lppls_hist = st.get("lppls_hist")

    if market is not None and not market.empty:
        closes = features.market_closes(market)
        rets = (
            closes[[c for c in config.AI_COMPLEX if c in closes.columns]]
            .mean(axis=1)
            .pct_change(fill_method=None)
            .dropna()
        )
        idx = features.basket_index(closes.pct_change(fill_method=None), config.AI_COMPLEX).dropna()

        if "p_stress" not in snap:
            try:
                hmm_p_stress_series = regime_module.expanding_causal_p_stress(rets, min_train=180, refit_stride=21)
                if frame is not None and hmm_p_stress_series is not None:
                    frame["p_stress"] = hmm_p_stress_series.reindex(frame.index).ffill(limit=5)
                h = regime_module.detect_ai_regime(rets)
                if h.get("status") == "ok":
                    snap["p_stress"] = h.get("p_stress")
                    snap["p_expansion"] = h.get("p_expansion")
                    snap["hmm_regime"] = h.get("regime_state")
                    snap["hmm_persistence"] = h.get("persistence")
                    snap["hmm_expected_duration_days"] = h.get("expected_duration_days")
            except Exception:
                pass
        elif frame is not None and "p_stress" not in frame.columns:
            try:
                hmm_p_stress_series = regime_module.expanding_causal_p_stress(rets, min_train=180, refit_stride=21)
                frame["p_stress"] = hmm_p_stress_series.reindex(frame.index).ffill(limit=5)
            except Exception:
                pass

        if "lppls_confidence" not in snap:
            try:
                lp = lppls_model.compute_lppls_hazard(idx)
                if lp.get("status") == "ok":
                    snap["lppls_confidence"] = lp.get("confidence")
                    snap["lppls_trust"] = lp.get("trust")
                    snap["lppls_antibubble_conf"] = lp.get("antibubble_confidence")
                    snap["lppls_hazard_level"] = lp.get("hazard_level")
                    snap["lppls_median_tc_days"] = lp.get("median_days_to_tc")
                    snap["lppls_iqr_tc_days"] = lp.get("iqr_days_to_tc")
            except Exception:
                pass

        if lppls_hist is None:
            try:
                lppls_hist = lppls_model.compute_lppls_history(idx, lookback_days=120, step=15, max_searches=6)
            except Exception:
                lppls_hist = {"dates": [], "confidence": [], "trust": []}

    regime = st.get("regime") or features.classify_regime(snap)
    proxy = st.get("proxy") or models.train_direction_model(hmm_p_stress_series=hmm_p_stress_series)
    preds = st.get("preds") or models.direction_predictions(proxy)
    bt = st.get("backtest") or (
        backtest.run_walkforward_backtest(frame, proxy)
        if frame is not None and not frame.empty and proxy.get("status") == "ok"
        else {"status": "no_data"}
    )

    if market is not None and not market.empty:
        charts, frame = _chart_frames(market, frame=frame, fred=fred, sec=sec, narrative=narrative)
    else:
        charts = {}
    if lppls_hist:
        charts["lppls"] = lppls_hist

    scoreboard: list[dict] = []
    try:
        board = models.evaluate_ledger()
        if not board.empty:
            scoreboard = board.to_dict(orient="records")
    except Exception:
        pass

    gauges_data = [
        {
            "key": g["key"],
            "name": g["name"],
            "question": g["question"],
            "source": g["source"],
            "weight": config.TEMP_WEIGHTS.get(g["key"], 0.0),
            "z": snap.get(g["key"]),
            "raw": snap.get(g["source"]),
        }
        for g in config.GAUGES
    ]

    # Strip large per-day OOS arrays from proxy payload before serializing HTML
    compact_proxy = {k: v for k, v in proxy.items() if k != "horizons"}
    if "horizons" in proxy:
        compact_proxy["horizons"] = {
            hk: {k: v for k, v in hv.items() if k != "oos_series"}
            for hk, hv in proxy["horizons"].items()
        }

    payload = {
        "generated": pd.Timestamp.now("UTC").isoformat(timespec="seconds"),
        "modelVersion": config.MODEL_VERSION,
        "snap": snap,
        "alerts": alerts,
        "regime": {"label": regime[0], "reason": regime[1]},
        "proxy": compact_proxy,
        "preds": preds,
        "gauges": gauges_data,
        "charts": charts,
        "indicators": _indicator_rows(snap),
        "fundamentals": _fundamentals(capex, sec),
        "backtest": bt,
        "ledger": _ledger_rows(),
        "scoreboard": scoreboard,
    }

    _WEB_DIR.mkdir(parents=True, exist_ok=True)
    if _ASSETS_DIR.exists():
        target_assets = _WEB_DIR / "assets"
        target_assets.mkdir(parents=True, exist_ok=True)
        shutil.copytree(_ASSETS_DIR, target_assets, dirs_exist_ok=True)

    for page in _STATIC_PAGES:
        src = _TEMPLATES_DIR / page
        if src.exists():
            shutil.copyfile(src, _WEB_DIR / page)

    # Render synced interactive visualizer
    if _VIS_TEMPLATE.exists() and frame is not None and not frame.empty:
        vis_payload = _build_visualizer_payload(frame, charts)
        vis_html = _VIS_TEMPLATE.read_text(encoding="utf-8").replace(
            _VIS_PLACEHOLDER, json.dumps(vis_payload, default=str).replace("</", "<\\/")
        )
        storage.atomic_write_text(_WEB_DIR / "visualizer.html", vis_html)

    html = _TEMPLATE.read_text(encoding="utf-8").replace(
        _PLACEHOLDER, json.dumps(payload, default=str).replace("</", "<\\/")
    )
    out = _WEB_DIR / "index.html"
    return storage.atomic_write_text(out, html)
