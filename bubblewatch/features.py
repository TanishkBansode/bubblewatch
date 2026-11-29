from __future__ import annotations

import numpy as np
import pandas as pd

from . import config, econometrics, storage

MODEL_FEATURES = [
    "ai_mom_20d",
    "ai_mom_60d",
    "ai_mom_126d",
    "ai_drawdown_250d",
    "rs_ai_spx_60d",
    "rs_ai_rsp_60d",
    "rs_spy_rsp_60d",
    "smh_qqq_rs_60d",
    "arkk_spy_rs_60d",
    "power_mom_60d",
    "btc_mom_30d",
    "hy_oas_chg_5d",
    "hy_ig_spread",
    "hyg_lqd_mom_20d",
    "nfci",
    "real_yield_10y",
    "yield_curve_10y2y",
    "vix_cls",
    "vix_chg_5d",
    "vix_term_proxy",
    "yz_vol_ai_20d",
    "vrp_spy",
    "ai_breadth_20d",
    "ai_dispersion_20d",
    "ai_cs_skew_20d",
    "absorption_ratio",
    "ar_shift",
    "avg_corr_20d",
    "turbulence_20d",
    "bsadf_stat",
    "p_stress",
]


def _equity_traded_dates(closes: pd.DataFrame) -> pd.Index:
    ref = [c for c in config.AI_COMPLEX + ["SPY"] if c in closes.columns]
    if ref:
        traded = closes[ref].notna().sum(axis=1) >= max(1, len(ref) // 2)
        return closes.index[traded]
    return closes.index


def market_closes(market: pd.DataFrame) -> pd.DataFrame:
    val_col = "adj_close" if "adj_close" in market.columns and market["adj_close"].notna().any() else "close"
    df = market.copy()
    if val_col == "adj_close":
        df["_px"] = df["adj_close"].combine_first(df["close"])
    else:
        df["_px"] = df["close"]
    closes = df.pivot_table(index="date", columns="symbol", values="_px", aggfunc="last")
    closes.index = pd.to_datetime(closes.index)
    closes = closes.sort_index()
    valid_idx = _equity_traded_dates(closes)
    return closes.loc[valid_idx].ffill()


def market_ohlcv(market: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Return split/dividend-adjusted Open, High, Low, Close, Volume panels on US trading dates."""
    closes = market_closes(market)
    idx = closes.index
    if not {"open", "high", "low", "volume"}.issubset(set(market.columns)):
        return {"close": closes}

    raw_c = market.pivot_table(index="date", columns="symbol", values="raw_close" if "raw_close" in market.columns else "close", aggfunc="last")
    raw_c.index = pd.to_datetime(raw_c.index)
    raw_c = raw_c.reindex(idx).ffill()

    adj_factor = (closes / raw_c.replace(0.0, np.nan)).replace([np.inf, -np.inf], np.nan).fillna(1.0)
    panels: dict[str, pd.DataFrame] = {"close": closes}
    for col in ("open", "high", "low"):
        p = market.pivot_table(index="date", columns="symbol", values=col, aggfunc="last")
        p.index = pd.to_datetime(p.index)
        p = p.reindex(idx).ffill()
        panels[col] = p * adj_factor

    vol = market.pivot_table(index="date", columns="symbol", values="volume", aggfunc="last")
    vol.index = pd.to_datetime(vol.index)
    panels["volume"] = vol.reindex(idx).fillna(0.0)
    return panels


def basket_index(rets: pd.DataFrame, members: list[str]) -> pd.Series:
    cols = [t for t in members if t in rets.columns]
    if not cols:
        return pd.Series(np.nan, index=rets.index)
    mean_ret = rets[cols].mean(axis=1)
    idx = (1.0 + mean_ret.fillna(0.0)).cumprod()
    start = mean_ret.first_valid_index()
    if start is not None:
        idx.loc[idx.index < start] = np.nan
    return idx


def _align_sec_point_in_time(dates: pd.DatetimeIndex, sec: pd.DataFrame | None) -> pd.DataFrame:
    """Strictly causal asof-filed join of quarterly SEC EDGAR fundamentals onto daily market index."""
    out = pd.DataFrame(index=dates)
    if sec is None or sec.empty or "asof_filed" not in sec.columns:
        return out
    valid = sec.dropna(subset=["asof_filed"]).copy()
    valid["filed_dt"] = pd.to_datetime(valid["asof_filed"], errors="coerce")
    valid = valid.dropna(subset=["filed_dt"]).sort_values(["filed_dt", "period"])
    if valid.empty:
        return out

    daily_df = pd.DataFrame({"date": dates}).sort_values("date")
    keep_cols = [
        c for c in ("capex_to_ocf", "capex_to_depr", "hyperscaler_fcf_usd_b", "capex_yoy_pct", "nvda_rev_yoy_pct")
        if c in valid.columns
    ]
    if not keep_cols:
        return out
    sec_sub = valid[["filed_dt"] + keep_cols].drop_duplicates(subset=["filed_dt"], keep="last")
    joined = pd.merge_asof(daily_df, sec_sub, left_on="date", right_on="filed_dt", direction="backward")
    joined = joined.set_index("date").reindex(dates)
    return joined[keep_cols]


def _align_narrative(dates: pd.DatetimeIndex, narrative: pd.DataFrame | None) -> pd.DataFrame:
    """Align causal 7-day rolling internet narrative & attention metrics onto equity trading sessions."""
    out = pd.DataFrame(index=dates)
    if narrative is None or narrative.empty or "date" not in narrative.columns:
        return out
    df = narrative.copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"]).sort_values("date").set_index("date")

    if "wiki_ai_bubble_views" in df.columns:
        out["wiki_ai_bubble_7d"] = df["wiki_ai_bubble_views"].rolling("7D").sum().reindex(dates, method="ffill")
    if "wiki_nvda_views" in df.columns:
        out["wiki_nvda_7d"] = df["wiki_nvda_views"].rolling("7D").sum().reindex(dates, method="ffill")
    if "hn_bubble_stories" in df.columns:
        b7 = df["hn_bubble_stories"].fillna(0.0).rolling("7D").sum()
        a7 = df["hn_ai_stories"].fillna(0.0).rolling("7D").sum().clip(lower=1.0)
        out["hn_bubble_stories_7d"] = b7.reindex(dates, method="ffill")
        out["hn_bubble_share_7d"] = (b7 / a7).reindex(dates, method="ffill")
        out["hn_bubble_points_7d"] = df["hn_bubble_points"].fillna(0.0).rolling("7D").sum().reindex(dates, method="ffill")
    return out


def build_feature_frame(
    market: pd.DataFrame,
    fred: pd.DataFrame | None,
    sec: pd.DataFrame | None = None,
    narrative: pd.DataFrame | None = None,
) -> pd.DataFrame:
    panels = market_ohlcv(market)
    closes = panels["close"]
    rets = closes.pct_change(fill_method=None)

    ai_idx = basket_index(rets, config.AI_COMPLEX)
    ai_cols = [c for c in config.AI_COMPLEX if c in rets.columns]
    ai_ret_mean = rets[ai_cols].mean(axis=1) if ai_cols else pd.Series(np.nan, index=closes.index)

    def _sum_n(sym: str, n: int) -> pd.Series:
        return rets[sym].rolling(n, min_periods=max(10, n * 2 // 3)).sum()

    feats = pd.DataFrame(index=closes.index)
    feats["ai_mom_5d"] = ai_idx.pct_change(5, fill_method=None)
    feats["ai_mom_20d"] = ai_idx.pct_change(20, fill_method=None)
    feats["ai_mom_60d"] = ai_idx.pct_change(60, fill_method=None)
    feats["ai_mom_126d"] = ai_idx.pct_change(126, fill_method=None)
    feats["ai_mom_250d"] = ai_idx.pct_change(250, fill_method=None)
    feats["ai_cum_500d"] = ai_idx.pct_change(500, fill_method=None)

    roll_max_250 = ai_idx.rolling(250, min_periods=60).max()
    feats["ai_drawdown_250d"] = ai_idx / roll_max_250 - 1.0
    roll_max_500 = ai_idx.rolling(500, min_periods=100).max()
    feats["ai_drawdown_500d"] = ai_idx / roll_max_500 - 1.0

    # Breadth, cross-sectional dispersion, skewness, and Bali-Cakici-Whitelaw lottery MAX effect
    if ai_cols:
        ai_20d_pct = closes[ai_cols].pct_change(20, fill_method=None)
        valid_counts = closes[ai_cols].notna().sum(axis=1)
        feats["ai_breadth_20d"] = (ai_20d_pct > 0).sum(axis=1) / valid_counts.where(valid_counts > 0)
        feats["ai_dispersion_20d"] = ai_20d_pct.std(axis=1)
        feats["ai_cs_skew_20d"] = ai_20d_pct.skew(axis=1)
        feats["ai_max_lottery_20d"] = rets[ai_cols].rolling(20, min_periods=10).max().mean(axis=1)

    if "SPY" in rets.columns:
        feats["rs_ai_spx_60d"] = ai_ret_mean.rolling(60, min_periods=40).sum() - _sum_n("SPY", 60)
    if "RSP" in rets.columns:
        feats["rs_ai_rsp_60d"] = ai_ret_mean.rolling(60, min_periods=40).sum() - _sum_n("RSP", 60)
        if "SPY" in rets.columns:
            feats["rs_spy_rsp_60d"] = _sum_n("SPY", 60) - _sum_n("RSP", 60)
    if "SMH" in rets.columns and "QQQ" in rets.columns:
        feats["smh_qqq_rs_60d"] = _sum_n("SMH", 60) - _sum_n("QQQ", 60)
    if "ARKK" in rets.columns and "SPY" in rets.columns:
        feats["arkk_spy_rs_60d"] = _sum_n("ARKK", 60) - _sum_n("SPY", 60)
    if "HYG" in rets.columns and "LQD" in rets.columns:
        feats["hyg_lqd_mom_20d"] = _sum_n("HYG", 20) - _sum_n("LQD", 20)
        feats["hyg_lqd_mom_60d"] = _sum_n("HYG", 60) - _sum_n("LQD", 60)

    power = basket_index(rets, config.POWER_THEME)
    feats["power_mom_60d"] = power.pct_change(60, fill_method=None)

    if "BTC-USD" in closes.columns:
        feats["btc_mom_30d"] = closes["BTC-USD"].pct_change(30, fill_method=None)
        feats["btc_mom_60d"] = closes["BTC-USD"].pct_change(60, fill_method=None)

    # OHLCV Range Volatility, Dollar-Volume Crowding & Amihud Illiquidity
    if "open" in panels and "high" in panels and "low" in panels:
        if ai_cols:
            yz_list = [
                econometrics.yang_zhang_volatility(
                    panels["open"][c], panels["high"][c], panels["low"][c], closes[c], window=20
                )
                for c in ai_cols
                if c in panels["open"].columns
            ]
            if yz_list:
                feats["yz_vol_ai_20d"] = pd.concat(yz_list, axis=1).mean(axis=1)
        if "SPY" in closes.columns and "SPY" in panels["open"].columns:
            feats["yz_vol_spy_20d"] = econometrics.yang_zhang_volatility(
                panels["open"]["SPY"], panels["high"]["SPY"], panels["low"]["SPY"], closes["SPY"], window=20
            )
        if "volume" in panels and ai_cols:
            dvol = closes * panels["volume"]
            ai_dvol = dvol[ai_cols].sum(axis=1)
            mkt_ref = [c for c in ("SPY", "QQQ") if c in dvol.columns] + ai_cols
            tot_dvol = dvol[list(dict.fromkeys(mkt_ref))].sum(axis=1).replace(0.0, np.nan)
            feats["ai_dvol_share"] = (
                ai_dvol.rolling(20, min_periods=10).sum() / tot_dvol.rolling(20, min_periods=10).sum()
            )
            illiq = (rets[ai_cols].abs() / (dvol[ai_cols].replace(0.0, np.nan) / 1e9)).mean(axis=1)
            feats["amihud_ai_20d"] = illiq.rolling(20, min_periods=10).mean()
    elif ai_cols:
        feats["yz_vol_ai_20d"] = ai_ret_mean.rolling(20, min_periods=10).std() * np.sqrt(252.0)

    # FRED Macro & Credit Series
    wide = pd.DataFrame()
    if fred is not None and not fred.empty:
        wide = fred.pivot_table(index="date", columns="series", values="value", aggfunc="last")
        wide.index = pd.to_datetime(wide.index)
        wide = wide.sort_index()

    if "hy_oas" in wide.columns:
        feats["hy_oas"] = wide["hy_oas"].reindex(feats.index).ffill(limit=5)
        feats["hy_oas_chg_5d"] = feats["hy_oas"].diff(5)
    if "ig_oas" in wide.columns:
        feats["ig_oas"] = wide["ig_oas"].reindex(feats.index).ffill(limit=5)
        if "hy_oas" in feats.columns:
            feats["hy_ig_spread"] = feats["hy_oas"] - feats["ig_oas"]
    if "real_yield_10y" in wide.columns:
        feats["real_yield_10y"] = wide["real_yield_10y"].reindex(feats.index).ffill(limit=5)
        feats["real_yield_chg_20d"] = feats["real_yield_10y"].diff(20)
    if "breakeven_10y" in wide.columns:
        feats["breakeven_10y"] = wide["breakeven_10y"].reindex(feats.index).ffill(limit=5)
    if "yield_curve_10y2y" in wide.columns:
        feats["yield_curve_10y2y"] = wide["yield_curve_10y2y"].reindex(feats.index).ffill(limit=5)
    if "nfci" in wide.columns:
        feats["nfci"] = wide["nfci"].reindex(feats.index).ffill(limit=10)
    if "sofr" in wide.columns:
        feats["sofr"] = wide["sofr"].reindex(feats.index).ffill(limit=5)

    # Volatility, Real VIX/VIX3M Term Structure & Variance Risk Premium
    vix = closes["^VIX"] if "^VIX" in closes.columns else pd.Series(np.nan, index=feats.index)
    if "vix_cls" in wide.columns:
        vix = vix.combine_first(wide["vix_cls"].reindex(feats.index).ffill(limit=5))
    if vix.notna().any():
        feats["vix_cls"] = vix
        feats["vix_chg_5d"] = vix.diff(5)
        if "^VIX3M" in closes.columns and closes["^VIX3M"].notna().sum() >= 10:
            vix3m = closes["^VIX3M"].replace(0.0, np.nan)
            feats["vix3m"] = vix3m
            feats["vix_term_ratio"] = vix / vix3m
            feats["vix_term_proxy"] = feats["vix_term_ratio"] - 1.0
        else:
            vix_ma20 = vix.rolling(20, min_periods=10).mean()
            feats["vix_term_proxy"] = vix / vix_ma20 - 1.0
            feats["vix_term_ratio"] = vix / vix_ma20
        if "yz_vol_spy_20d" in feats.columns:
            feats["vrp_spy"] = (vix / 100.0) ** 2 - (feats["yz_vol_spy_20d"]) ** 2

    if "^VVIX" in closes.columns:
        feats["vvix_cls"] = closes["^VVIX"]
    if "^TNX" in closes.columns:
        raw = closes["^TNX"].dropna()
        if not raw.empty:
            scale = 10.0 if float(raw.median()) > 20 else 1.0
            feats["rate_10y_proxy"] = closes["^TNX"] / scale

    # Systemic Coupling & Econometric Bubble Indicators (strictly causal)
    if len(ai_cols) >= 4 and len(rets) >= 60:
        ai_rets = rets[ai_cols]
        ar_df = econometrics.compute_absorption_ratio(ai_rets, window=250, min_periods=min(120, len(ai_rets)))
        feats["absorption_ratio"] = ar_df["absorption_ratio"]
        feats["ar_shift"] = ar_df["ar_shift"]

        pw20 = econometrics.compute_pollet_wilson(ai_rets, window=20, min_periods=12)
        feats["avg_corr_20d"] = pw20["avg_corr_20d"]
        feats["idio_vol_20d"] = pw20["idio_vol_20d"]
        pw60 = econometrics.compute_pollet_wilson(ai_rets, window=60, min_periods=30)
        feats["avg_corr_60d"] = pw60["avg_corr_60d"]

        if len(ai_rets) >= 130:
            ti_df = econometrics.compute_turbulence_index(ai_rets, window=252, min_periods=120, refit_stride=5)
            feats["turbulence_5d"] = ti_df["turbulence_5d"]
            feats["turbulence_20d"] = ti_df["turbulence_20d"]

    if ai_idx.dropna().shape[0] >= 55:
        psy = econometrics.compute_psy_bsadf(ai_idx, min_window=45, max_window=250, stride=5, bootstrap_reps=100)
        feats["bsadf_stat"] = psy["series"]
        feats.attrs["psy_meta"] = {k: v for k, v in psy.items() if k != "series"}

    # Point-in-time SEC EDGAR fundamentals & Narrative velocity
    sec_aligned = _align_sec_point_in_time(feats.index, sec)
    for col in sec_aligned.columns:
        feats[col] = sec_aligned[col]

    nar_aligned = _align_narrative(feats.index, narrative)
    for col in nar_aligned.columns:
        feats[col] = nar_aligned[col]

    # Build Multi-Pillar Composite Signals for Structural Temperature v4
    _attach_composites(feats)
    return add_temperature(feats)


def _z_expanding_or_roll(s: pd.Series, window: int = 750, min_periods: int = 100) -> pd.Series:
    if s.notna().sum() < 30:
        return pd.Series(np.nan, index=s.index)
    mp = min(min_periods, max(20, int(s.notna().sum() // 2)))
    roll = s.rolling(window, min_periods=mp)
    std = roll.std().replace(0.0, np.nan)
    return (s - roll.mean()) / std


def _attach_composites(feats: pd.DataFrame) -> None:
    """Synthesize interpretable, scale-normalized pillar composites prior to final z-scoring."""
    def _norm_blend(parts: list[tuple[str, float, tuple[float, float] | None]]) -> pd.Series:
        num = pd.Series(0.0, index=feats.index)
        den = pd.Series(0.0, index=feats.index)
        for col, sign, prior in parts:
            if col not in feats.columns or feats[col].notna().sum() < 20:
                continue
            s = feats[col]
            z_roll = _z_expanding_or_roll(s, window=750, min_periods=80)
            if prior is not None:
                z_struct = (s - prior[0]) / max(1e-6, prior[1])
                z_col = 0.5 * z_roll.fillna(z_struct) + 0.5 * z_struct
            else:
                z_col = z_roll
            valid = z_col.notna()
            num.loc[valid] += sign * z_col.loc[valid].clip(-2.5, 2.5)
            den.loc[valid] += 1.0
        return (num / den.where(den > 0)).where(den > 0)

    # Pillar 1: Multi-Year Cycle Extension (Greenwood-Shleifer-You inspired)
    feats["ai_cycle_composite"] = _norm_blend([
        ("ai_cum_500d", 1.0, config.STRUCTURAL_ANCHORS["ai_cum_500d"]),
        ("ai_mom_250d", 1.0, (0.20, 0.25)),
        ("ai_mom_60d", 1.0, (0.05, 0.12)),
        ("ai_drawdown_500d", 1.0, config.STRUCTURAL_ANCHORS["ai_drawdown_500d"]),
    ])

    # Pillar 3: Crowding & Concentration
    feats["crowding_composite"] = _norm_blend([
        ("rs_ai_rsp_60d", 1.0, (0.04, 0.10)),
        ("rs_spy_rsp_60d", 1.0, (0.01, 0.04)),
        ("smh_qqq_rs_60d", 1.0, (0.03, 0.10)),
        ("ai_dvol_share", 1.0, None),
    ])

    # Pillar 4: Systemic Coupling & Volatility Complacency (Kritzman + Pollet-Wilson + VIX term)
    feats["fragility_composite"] = _norm_blend([
        ("absorption_ratio", 1.0, config.STRUCTURAL_ANCHORS["absorption_ratio"]),
        ("avg_corr_20d", 1.0, (0.42, 0.15)),
        ("vix_term_ratio", -1.0, config.STRUCTURAL_ANCHORS["vix_term_ratio"]),  # contango = complacent/hot
    ])

    # Pillar 6: CapEx Strain & Speculative Risk Appetite
    feats["capex_risk_composite"] = _norm_blend([
        ("capex_to_ocf", 1.0, config.STRUCTURAL_ANCHORS["capex_to_ocf"]),
        ("btc_mom_60d", 1.0, (0.10, 0.30)),
        ("arkk_spy_rs_60d", 1.0, (0.0, 0.18)),
    ])


def _roll_z(frame: pd.DataFrame, col: str, window: int = 250, min_periods: int = 100) -> pd.Series:
    """How unusual today's value is versus the trailing `window` sessions (incl. today)."""
    if col not in frame.columns or frame[col].notna().sum() < 30:
        return pd.Series(np.nan, index=frame.index)
    s = frame[col]
    mp = min(min_periods, max(20, int(s.notna().sum() // 2)))
    roll = s.rolling(window, min_periods=mp)
    std = roll.std().replace(0.0, np.nan)
    return (s - roll.mean()) / std


def _hybrid_z(frame: pd.DataFrame, col: str, window: int = 750) -> pd.Series:
    """Blend trailing cycle z-score with structural long-run anchor when calibrated."""
    if col not in frame.columns or frame[col].notna().sum() < 20:
        return pd.Series(np.nan, index=frame.index)
    s = frame[col]
    z_roll = _roll_z(frame, col, window=window, min_periods=80)
    if col in config.STRUCTURAL_ANCHORS:
        mu, sd = config.STRUCTURAL_ANCHORS[col]
        z_struct = (s - mu) / max(1e-6, sd)
        return (0.5 * z_roll.fillna(z_struct) + 0.5 * z_struct)
    # Composite columns are already structurally anchored; clip cleanly after rolling calibration
    return z_roll.combine_first(s)


def _zscores(frame: pd.DataFrame) -> pd.DataFrame:
    z = pd.DataFrame(index=frame.index)
    for g in config.GAUGES:
        win = int(g.get("window", 750))
        z[g["key"]] = g["sign"] * _hybrid_z(frame, g["source"], window=win)
    return z


def add_temperature(feats: pd.DataFrame) -> pd.DataFrame:
    z = _zscores(feats)
    out = feats.copy()
    for col in z.columns:
        out[col] = z[col].clip(-2.0, 2.0)
    weights = config.TEMP_WEIGHTS
    total_w_present = pd.Series(0.0, index=out.index)
    weighted = pd.Series(0.0, index=out.index)
    for col, w in weights.items():
        if col not in out.columns:
            continue
        present = out[col].notna()
        weighted.loc[present] += w * out.loc[present, col]
        total_w_present.loc[present] += w
    mean_wz = weighted / total_w_present.where(total_w_present > 0)
    conf = (total_w_present / sum(weights.values())).clip(0, 1)
    out["temperature"] = (50.0 + 25.0 * mean_wz).clip(0, 100)
    out["temp_confidence"] = conf

    # Also compute legacy v3 250d tactical oscillator for transparency
    v3_num = pd.Series(0.0, index=out.index)
    v3_den = pd.Series(0.0, index=out.index)
    for g in config.LEGACY_V3_GAUGES:
        w = config.LEGACY_V3_WEIGHTS[g["key"]]
        zv = (g["sign"] * _roll_z(out, g["source"], window=250, min_periods=100)).clip(-2.0, 2.0)
        out[g["key"]] = zv
        present = zv.notna()
        v3_num.loc[present] += w * zv.loc[present]
        v3_den.loc[present] += w
    out["temperature_v3"] = (50.0 + 25.0 * (v3_num / v3_den.where(v3_den > 0))).clip(0, 100)
    return out


def temperature_band(temp: float | None) -> str:
    if temp is None or np.isnan(temp):
        return "unknown"
    if temp < 25:
        return "frost"
    if temp < 45:
        return "cool"
    if temp < 60:
        return "warm"
    if temp < 75:
        return "hot"
    return "euphoric"


def classify_regime(snap: dict) -> tuple[str, str]:
    dd = snap.get("ai_drawdown_250d")
    m20 = snap.get("ai_mom_20d")
    m60 = snap.get("ai_mom_60d")
    temp = snap.get("temperature")
    p_stress = snap.get("p_stress")

    if dd is None or m20 is None or m60 is None:
        return "unknown", "insufficient market history"
    if dd <= -0.30 and m20 > 0:
        return "capitulation_recovery", f"drawdown {dd:.0%} with 20d momentum turning up"
    if dd <= -0.25:
        stress_detail = f" (HMM stress {p_stress:.0%})" if p_stress is not None else ""
        return "contraction", f"AI complex in deep drawdown ({dd:.0%}){stress_detail}"
    if m20 < 0 and dd > -0.25:
        stress_detail = f" (HMM stress {p_stress:.0%})" if p_stress is not None else ""
        return "distribution", f"short-term momentum rolled over while above deep-bear zone{stress_detail}"
    if p_stress is not None and p_stress >= 0.75 and m60 < 0.05:
        return "distribution", f"statistical HMM volatility turbulence ({p_stress:.0%}) with softening momentum"
    if temp is not None and temp >= 70 and m60 > 0:
        return "euphoria", f"temperature {temp:.0f} with intact 60d trend"
    if m60 > 0:
        return "expansion", "uptrend intact without froth extremes"
    return "neutral", f"mixed tape: 60d momentum {m60:+.1%}, drawdown {dd:.0%}"


def capex_features(capex: pd.DataFrame | None, sec: pd.DataFrame | None = None) -> dict:
    out = {
        "capex_usd_b": None,
        "capex_yoy_pct": None,
        "hyperscaler_ocf_usd_b": None,
        "hyperscaler_fcf_usd_b": None,
        "capex_to_ocf": None,
        "capex_to_depr": None,
        "nvda_rev_yoy_pct": None,
        "nvda_gross_margin_pct": None,
        "nvda_dio_days": None,
        "nvda_decel_pts": None,
        "capex_age_days": None,
        "capex_period": None,
    }
    src_sec = sec if sec is not None and not sec.empty else None
    src_cap = capex if capex is not None and not capex.empty else None
    if src_sec is None and src_cap is None:
        return out

    if src_sec is not None:
        df = src_sec.sort_values("period").reset_index(drop=True)
        latest = df.iloc[-1]
        out["capex_usd_b"] = None if pd.isna(latest.get("hyperscaler_capex_usd_b")) else round(float(latest["hyperscaler_capex_usd_b"]), 1)
        out["capex_yoy_pct"] = None if pd.isna(latest.get("capex_yoy_pct")) else round(float(latest["capex_yoy_pct"]), 1)
        out["hyperscaler_ocf_usd_b"] = None if pd.isna(latest.get("hyperscaler_ocf_usd_b")) else round(float(latest["hyperscaler_ocf_usd_b"]), 1)
        out["hyperscaler_fcf_usd_b"] = None if pd.isna(latest.get("hyperscaler_fcf_usd_b")) else round(float(latest["hyperscaler_fcf_usd_b"]), 1)
        out["capex_to_ocf"] = None if pd.isna(latest.get("capex_to_ocf")) else round(float(latest["capex_to_ocf"]), 4)
        out["capex_to_depr"] = None if pd.isna(latest.get("capex_to_depr")) else round(float(latest["capex_to_depr"]), 2)
        out["capex_period"] = str(latest["period"])
        for col in ("nvda_gross_margin_pct", "nvda_dio_days"):
            valid_nv = df[col].dropna()
            if not valid_nv.empty:
                out[col] = round(float(valid_nv.iloc[-1]), 1)

    if src_cap is not None:
        cdf = src_cap.sort_values("period").reset_index(drop=True)
        if out["capex_usd_b"] is None:
            latest = cdf.iloc[-1]
            out["capex_usd_b"] = None if pd.isna(latest.get("hyperscaler_capex_usd_b")) else round(float(latest["hyperscaler_capex_usd_b"]), 1)
            out["capex_period"] = str(latest["period"])
            if len(cdf) >= 5 and pd.notna(latest["hyperscaler_capex_usd_b"]) and pd.notna(cdf.iloc[-5]["hyperscaler_capex_usd_b"]):
                prev = float(cdf.iloc[-5]["hyperscaler_capex_usd_b"])
                if prev > 0:
                    out["capex_yoy_pct"] = round((float(latest["hyperscaler_capex_usd_b"]) / prev - 1) * 100, 1)
        nv_valid = cdf.dropna(subset=["nvda_rev_yoy_pct"])
        if not nv_valid.empty:
            out["nvda_rev_yoy_pct"] = round(float(nv_valid.iloc[-1]["nvda_rev_yoy_pct"]), 1)
            if len(nv_valid) >= 2:
                out["nvda_decel_pts"] = round(float(nv_valid.iloc[-1]["nvda_rev_yoy_pct"]) - float(nv_valid.iloc[-2]["nvda_rev_yoy_pct"]), 1)

    if out["capex_period"]:
        try:
            year, quarter = out["capex_period"].split("Q")
            end = pd.Period(year=int(year), quarter=int(quarter), freq="Q").end_time.normalize()
            today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize()
            out["capex_age_days"] = int((today - end).days)
        except Exception:
            pass
    return out


SNAP_COLS = [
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
    "ai_cs_skew_20d",
    "ai_max_lottery_20d",
    "rs_ai_spx_60d",
    "rs_ai_rsp_60d",
    "rs_spy_rsp_60d",
    "smh_qqq_rs_60d",
    "arkk_spy_rs_60d",
    "power_mom_60d",
    "btc_mom_30d",
    "btc_mom_60d",
    "hy_oas",
    "hy_oas_chg_5d",
    "ig_oas",
    "hy_ig_spread",
    "hyg_lqd_mom_20d",
    "vix_cls",
    "vix3m",
    "vix_term_ratio",
    "vix_term_proxy",
    "vvix_cls",
    "yz_vol_ai_20d",
    "yz_vol_spy_20d",
    "vrp_spy",
    "ai_dvol_share",
    "amihud_ai_20d",
    "rate_10y_proxy",
    "real_yield_10y",
    "breakeven_10y",
    "yield_curve_10y2y",
    "nfci",
    "sofr",
    "absorption_ratio",
    "ar_shift",
    "turbulence_5d",
    "turbulence_20d",
    "avg_corr_20d",
    "avg_corr_60d",
    "idio_vol_20d",
    "bsadf_stat",
    "wiki_ai_bubble_7d",
    "wiki_nvda_7d",
    "hn_bubble_stories_7d",
    "hn_bubble_share_7d",
    "hn_bubble_points_7d",
    "temperature",
    "temperature_v3",
    "temp_confidence",
]


def _today_utc() -> pd.Timestamp:
    return pd.Timestamp.now(tz="UTC").tz_localize(None).normalize()


def current_snapshot(frame: pd.DataFrame | None = None) -> tuple[dict, list[str]]:
    market = storage.read_table("market_prices")
    fred = storage.read_table("fred_daily")
    capex = storage.read_table("capex_quarterly")
    sec = storage.read_table("sec_fundamentals")
    narrative = storage.read_table("narrative_daily")

    snap: dict = {}
    alerts: list[str] = []

    if frame is None and market is not None and not market.empty:
        frame = build_feature_frame(market, fred, sec=sec, narrative=narrative)
    if frame is not None and not frame.empty:
        valid = frame.dropna(subset=["ai_mom_60d"], how="any")
        if not valid.empty:
            last = valid.iloc[-1]
            snap["asof"] = valid.index[-1].strftime(config.RUN_DATE_FMT)
            for col in SNAP_COLS:
                if col in last.index and pd.notna(last[col]):
                    snap[col] = round(float(last[col]), 4)
            if pd.notna(last.get("temperature")):
                snap["temperature"] = round(float(last["temperature"]), 1)
                temps = valid["temperature"].dropna()
                if len(temps) > 5:
                    snap["temp_chg_5d"] = round(float(temps.iloc[-1] - temps.iloc[-6]), 1)
            if pd.notna(last.get("temperature_v3")):
                snap["temperature_v3"] = round(float(last["temperature_v3"]), 1)
            for gcol in config.GAUGE_KEYS:
                if gcol in last.index and pd.notna(last[gcol]):
                    snap[gcol] = round(float(last[gcol]), 3)
            psy_meta = frame.attrs.get("psy_meta")
            if psy_meta:
                snap["bsadf_crit_95"] = psy_meta.get("crit_95")
                snap["gsadf_stat"] = psy_meta.get("gsadf")
                snap["bsadf_exuberant"] = psy_meta.get("exuberant")

    if fred is not None and not fred.empty:
        oas_dates = fred.loc[fred["series"] == "hy_oas", "date"]
        if not oas_dates.empty:
            last_oas = pd.Timestamp(oas_dates.max())
            snap["hy_oas_asof"] = last_oas.strftime(config.RUN_DATE_FMT)
            snap["hy_oas_age_days"] = int((_today_utc() - last_oas).days)

    snap.update(capex_features(capex, sec=sec))

    temp = snap.get("temperature")
    if temp is not None:
        band = temperature_band(temp)
        snap["temperature_band"] = band
        if temp >= 70:
            alerts.append(f"Structural bubble temperature in froth zone ({temp:.0f}/100)")
        elif temp <= 25:
            alerts.append(f"Ice zone ({temp:.0f}/100): extreme pessimism often marks late-stage selloffs")

    if snap.get("bsadf_exuberant"):
        alerts.append(
            f"PSY BSADF explosive bubble test breaches 95% critical threshold "
            f"({snap.get('bsadf_stat'):.2f} > {snap.get('bsadf_crit_95'):.2f})"
        )
    if snap.get("ar_shift") is not None and snap["ar_shift"] >= 1.5:
        alerts.append(
            f"Kritzman Absorption Ratio shift elevated (+{snap['ar_shift']:.2f} sigma) — tight cross-stock fragility"
        )
    if snap.get("capex_to_ocf") is not None and snap["capex_to_ocf"] >= 1.0:
        alerts.append(
            f"Hyperscaler CapEx exceeds 100% of operating cash flow ({snap['capex_to_ocf']:.0%}; "
            f"FCF ${snap.get('hyperscaler_fcf_usd_b', 0):+.1f}B in {snap.get('capex_period')})"
        )

    oas_chg = snap.get("hy_oas_chg_5d")
    if oas_chg is not None and oas_chg >= 0.4:
        alerts.append(f"HY spreads jumped +{oas_chg * 100:.0f}bp in 5 days — credit stress")
    oas_age = snap.get("hy_oas_age_days")
    if oas_age is not None and oas_age > config.STALE_DAYS["credit"]:
        alerts.append(
            f"Credit-spread data is {oas_age} days old (last FRED print {snap['hy_oas_asof']}) — "
            "credit gauge attenuated until refresh"
        )
    dd = snap.get("ai_drawdown_250d")
    if dd is not None and dd <= -0.25:
        alerts.append(f"AI complex drawdown {dd:.0%} from highs")
    decel = snap.get("nvda_decel_pts")
    if decel is not None and decel <= -15:
        alerts.append(f"NVDA revenue growth decelerated {decel:+.0f}pts QoQ")
    age = snap.get("capex_age_days")
    if age is not None and age > config.STALE_DAYS["fundamentals"]:
        alerts.append(
            f"Fundamentals anchor stale (latest quarter {snap.get('capex_period')}, {age}d old)"
        )
    return snap, alerts


def build_and_store(snap: dict) -> None:
    df = pd.DataFrame([{"date": _today_utc().strftime(config.RUN_DATE_FMT), **{k: v for k, v in sorted(snap.items())}}])
    storage.write_table(df, "features_daily", ["date"])
