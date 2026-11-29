from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from . import config, storage

FEATURE_LABELS = [
    ("asof", "Market data as-of"),
    ("temperature", "Structural bubble temperature (0-100)"),
    ("temperature_v3", "Tactical 250d oscillator v3 (0-100)"),
    ("temp_chg_5d", "Temperature change vs 1wk ago (pts)"),
    ("temp_confidence", "Pillar coverage"),
    ("ai_mom_20d", "AI complex momentum 20d"),
    ("ai_mom_60d", "AI complex momentum 60d"),
    ("ai_mom_126d", "AI complex momentum 126d (6m)"),
    ("ai_cum_500d", "AI complex 500d (2y) cumulative run"),
    ("ai_drawdown_250d", "Drawdown from 250d high"),
    ("ai_drawdown_500d", "Drawdown from 500d high"),
    ("ai_breadth_20d", "AI complex breadth (% positive 20d)"),
    ("ai_dispersion_20d", "AI complex 20d return dispersion"),
    ("ai_cs_skew_20d", "Cross-sectional 20d return skewness"),
    ("ai_dvol_share", "AI share of tracked dollar volume (20d)"),
    ("rs_ai_spx_60d", "AI complex vs SPY 60d excess"),
    ("rs_ai_rsp_60d", "AI complex vs equal-weight S&P 60d"),
    ("rs_spy_rsp_60d", "Cap-vs-equal-weight spread 60d (concentration)"),
    ("smh_qqq_rs_60d", "Semiconductors (SMH) vs QQQ 60d spread"),
    ("arkk_spy_rs_60d", "Speculative tech (ARKK) vs SPY 60d spread"),
    ("power_mom_60d", "Power/utilities theme momentum 60d"),
    ("btc_mom_30d", "BTC momentum 30d (risk appetite)"),
    ("hy_oas", "US HY credit spread OAS (%)"),
    ("ig_oas", "US IG credit spread OAS (%)"),
    ("hy_ig_spread", "HY - IG credit compression (%)"),
    ("hy_oas_chg_5d", "HY spread change 5d (pts)"),
    ("hyg_lqd_mom_20d", "HYG vs LQD 20d credit appetite"),
    ("hy_oas_asof", "Credit spread data as-of"),
    ("vix_cls", "VIX close"),
    ("vix3m", "VIX3M (3-month implied vol)"),
    ("vix_term_ratio", "VIX / VIX3M term ratio"),
    ("vvix_cls", "VVIX (vol-of-vol)"),
    ("yz_vol_ai_20d", "AI Yang-Zhang realized vol 20d (ann.)"),
    ("vrp_spy", "SPY Variance Risk Premium (IV^2 - RV^2)"),
    ("rate_10y_proxy", "US 10Y yield (%)"),
    ("real_yield_10y", "US 10Y TIPS real yield (%)"),
    ("breakeven_10y", "US 10Y inflation breakeven (%)"),
    ("yield_curve_10y2y", "US 10Y-2Y yield curve spread (%)"),
    ("nfci", "Chicago Fed NFCI financial conditions"),
    ("sofr", "SOFR overnight funding rate (%)"),
    ("absorption_ratio", "Kritzman Absorption Ratio (top-20% PCs)"),
    ("ar_shift", "Kritzman standardized AR Shift (sigma)"),
    ("turbulence_20d", "Causal Mahalanobis Turbulence (20d MA)"),
    ("avg_corr_20d", "Pollet-Wilson average pairwise corr (20d)"),
    ("idio_vol_20d", "Idiosyncratic volatility (20d)"),
    ("bsadf_stat", "PSY HC1-BSADF exuberance statistic"),
    ("bsadf_crit_95", "PSY BSADF 95% wild-bootstrap threshold"),
    ("p_stress", "Causal HMM turbulence probability (P_stress)"),
    ("lppls_confidence", "DS-LPPLS multiscale confidence"),
    ("lppls_trust", "DS-LPPLS residual stationarity trust"),
    ("lppls_median_tc_days", "DS-LPPLS median trading days to t_c"),
    ("capex_usd_b", "Hyperscaler capex, latest qtr ($B)"),
    ("hyperscaler_ocf_usd_b", "Hyperscaler operating cash flow ($B)"),
    ("hyperscaler_fcf_usd_b", "Hyperscaler free cash flow ($B)"),
    ("capex_to_ocf", "Hyperscaler CapEx / Operating Cash Flow"),
    ("capex_to_depr", "Hyperscaler CapEx / Depreciation (x)"),
    ("capex_yoy_pct", "Hyperscaler capex YoY (%)"),
    ("nvda_rev_yoy_pct", "NVDA revenue YoY (%)"),
    ("nvda_gross_margin_pct", "NVDA GAAP gross margin (%)"),
    ("nvda_dio_days", "NVDA days inventory outstanding (DIO)"),
    ("nvda_decel_pts", "NVDA YoY deceleration QoQ (pts)"),
    ("capex_period", "Fundamentals anchor quarter"),
    ("capex_age_days", "Days since fundamentals quarter-end"),
    ("hn_bubble_stories_7d", "HN AI-bubble story count (7d)"),
    ("hn_bubble_share_7d", "HN bubble share of AI stories (7d)"),
    ("wiki_ai_bubble_7d", "Wikipedia 'AI bubble' views (7d)"),
]


def _fmt(v: Any) -> str:
    if v is None:
        return "-"
    if isinstance(v, float):
        return f"{v:,.3f}" if abs(v) < 1 else f"{v:,.2f}"
    return str(v)


def render(
    snap: dict,
    alerts: list[str],
    regime: tuple[str, str],
    proxy: dict,
    preds: list[dict],
    source_status: list[dict],
    leaderboard: pd.DataFrame | None,
    backtest_res: dict[str, Any] | None = None,
) -> str:
    lines = []
    temp = snap.get("temperature")
    temp_v3 = snap.get("temperature_v3")
    band = snap.get("temperature_band", "unknown")
    lines.append(f"# BubbleWatch Daily Research Digest — {pd.Timestamp.now('UTC').strftime('%Y-%m-%d %H:%M UTC')}")
    lines.append("")
    lines.append("## Verdict")
    if temp is not None:
        v3_str = f" | Tactical 250d v3: **{temp_v3:.0f}/100**" if temp_v3 is not None else ""
        lines.append(
            f"- **Structural Bubble Temperature ({config.MODEL_VERSION}):** **{temp:.0f}/100** ({band})"
            f"{v3_str} — pillar coverage {snap.get('temp_confidence', 0):.0%}"
        )
    else:
        lines.append("- **Bubble temperature:** warming up (insufficient history)")
    lines.append(f"- **Regime:** `{regime[0]}` — {regime[1]}")
    if proxy.get("status") == "ok":
        lines.append(
            f"- **Walk-Forward Model ({proxy.get('selected_model_5d', 'ensemble')})** "
            f"P(AI up 5d): **{proxy['p_ai_up_5d']:.0%}** | "
            f"P(AI up 21d): **{proxy.get('p_ai_up_21d', float('nan')):.0%}** | "
            f"P(21d tail <= -5%): **{proxy.get('p_tail_down_5pct_21d', float('nan')):.0%}** "
            f"(5d OOS Brier {proxy.get('brier', '-')} vs clim {proxy.get('base_rate_brier', '-')}, "
            f"DM p={proxy.get('dm_p', '-')}, asof {proxy.get('asof', '?')})"
        )
    else:
        lines.append(f"- **Direction model:** unavailable ({proxy.get('status')})")
    lines.append("")

    lines.append("## Key indicators")
    lines.append("| Indicator | Value |")
    lines.append("|---|---|")
    for key, label in FEATURE_LABELS:
        if key in snap:
            lines.append(f"| {label} | {_fmt(snap[key])} |")
    lines.append("")

    if preds:
        lines.append("## Today's predictions (logged to ledger)")
        lines.append("| Target | Horizon | Model P | Constant baseline | Note |")
        lines.append("|---|---|---|---|---|")
        for p in preds:
            pm = f"{p['p_model']:.3f}" if p["p_model"] is not None else "-"
            lines.append(f"| {p['target']} | {p['horizon_days']}d | {pm} | {p['p_constant']:.2f} | {p['note']} |")
        lines.append("")

    tournament = proxy.get("tournament") or []
    if tournament:
        lines.append("## Walk-Forward Out-of-Sample Model Tournament")
        tdf = pd.DataFrame(tournament)
        lines.append(tdf.to_markdown(index=False))
        lines.append("")

    if backtest_res and backtest_res.get("status") == "ok":
        lines.append(
            f"## Economic Utility Backtest ({backtest_res['start_date']} to {backtest_res['end_date']}, "
            f"{backtest_res['cost_bps']:.0f} bps tc)"
        )
        rows = [{"Strategy": k, **v} for k, v in backtest_res["metrics"].items()]
        lines.append(pd.DataFrame(rows).to_markdown(index=False))
        lines.append("")

    if alerts:
        lines.append("## Alerts")
        for a in alerts:
            lines.append(f"- {a}")
        lines.append("")

    lines.append("## Source status (this run)")
    lines.append("| Source | Status | Rows | Detail |")
    lines.append("|---|---|---|---|")
    for s in source_status:
        lines.append(f"| {s['source']} | {s['status']} | {s['rows']} | {str(s['detail'])[:90]} |")
    lines.append("")

    if leaderboard is not None and not leaderboard.empty:
        lines.append("## Live Append-Only Prediction Scoreboard (vs permanent baselines)")
        lines.append(leaderboard.to_markdown(index=False))
        lines.append("")

    lines.append("---")
    lines.append(
        "*Temperature v4 = structural + cyclical 6-pillar composite; causal HMM, PSY HC1-BSADF, "
        "DS-LPPLS, Kritzman AR/Turbulence, SEC EDGAR XBRL & Walk-Forward Purged CV. Not investment advice.*"
    )
    return "\n".join(lines)


def write_digest(content: str) -> Path:
    config.LOGS_DIR.mkdir(parents=True, exist_ok=True)
    out = config.LOGS_DIR / "digest.md"
    return storage.atomic_write_text(out, content)
