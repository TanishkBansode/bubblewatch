from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, skew

from . import config, storage
from .features import basket_index, market_closes


def probabilistic_sharpe_ratio(returns: pd.Series, sr_benchmark: float = 0.0) -> float | None:
    """
    Bailey & Lopez de Prado (2012) Probabilistic Sharpe Ratio (PSR).
    Accounts for non-normality (skewness and excess kurtosis) of daily returns.
    """
    r = returns.dropna().to_numpy(dtype=float)
    n = len(r)
    if n < 30:
        return None
    std = float(np.std(r, ddof=1))
    if std <= 1e-12:
        return None
    sr_daily = float(np.mean(r) / std)
    sr_bench_daily = sr_benchmark / math.sqrt(252.0)
    sk = float(skew(r, bias=False))
    # Fisher excess kurtosis; Pearson kurtosis = ex_kurt + 3
    ku_pearson = float(kurtosis(r, fisher=False, bias=False))

    denom_sq = 1.0 - sk * sr_daily + ((ku_pearson - 1.0) / 4.0) * (sr_daily**2)
    if denom_sq <= 1e-12:
        return None
    z = (sr_daily - sr_bench_daily) * math.sqrt(n - 1.0) / math.sqrt(denom_sq)
    return round(float(norm.cdf(z)), 4)


def deflated_sharpe_ratio(returns: pd.Series, n_trials: int = 4) -> float | None:
    """
    Bailey & Lopez de Prado (2014) Deflated Sharpe Ratio (DSR) correcting for multiple testing
    across `n_trials` strategy specifications.
    """
    r = returns.dropna().to_numpy(dtype=float)
    n = len(r)
    if n < 30 or n_trials <= 1:
        return probabilistic_sharpe_ratio(returns, sr_benchmark=0.0)
    euler_gamma = 0.5772156649
    # Expected maximum daily SR under independent null trials
    z1 = norm.ppf(1.0 - 1.0 / n_trials)
    z2 = norm.ppf(1.0 - 1.0 / (n_trials * math.e))
    sr_var_cross = 1.0 / max(1.0, n)
    sr_max_daily = math.sqrt(sr_var_cross) * ((1.0 - euler_gamma) * z1 + euler_gamma * z2)
    return probabilistic_sharpe_ratio(returns, sr_benchmark=sr_max_daily * math.sqrt(252.0))


def _perf_metrics(rets: pd.Series, turnover_daily: pd.Series | None = None, n_trials: int = 4) -> dict[str, Any]:
    r = rets.dropna()
    if len(r) < 20:
        return {}
    eq = (1.0 + r).cumprod()
    n_years = len(r) / 252.0
    total_ret = float(eq.iloc[-1] - 1.0)
    cagr = float((eq.iloc[-1]) ** (1.0 / max(1e-6, n_years)) - 1.0)
    ann_vol = float(r.std(ddof=1) * math.sqrt(252.0))
    sharpe = float((r.mean() * 252.0) / ann_vol) if ann_vol > 1e-12 else 0.0
    downside = r[r < 0.0]
    down_vol = float(downside.std(ddof=1) * math.sqrt(252.0)) if len(downside) > 2 else ann_vol
    sortino = float((r.mean() * 252.0) / down_vol) if down_vol > 1e-12 else 0.0
    dd = eq / eq.cummax() - 1.0
    max_dd = float(dd.min())
    calmar = float(cagr / abs(max_dd)) if abs(max_dd) > 1e-12 else 0.0
    ann_turn = float(turnover_daily.mean() * 252.0) if turnover_daily is not None else 0.0
    return {
        "total_return_pct": round(total_ret * 100.0, 2),
        "cagr_pct": round(cagr * 100.0, 2),
        "ann_vol_pct": round(ann_vol * 100.0, 2),
        "sharpe": round(sharpe, 3),
        "sortino": round(sortino, 3),
        "max_drawdown_pct": round(max_dd * 100.0, 2),
        "calmar": round(calmar, 3),
        "ann_turnover": round(ann_turn, 2),
        "psr": probabilistic_sharpe_ratio(r, sr_benchmark=0.0),
        "dsr": deflated_sharpe_ratio(r, n_trials=n_trials),
    }


def run_walkforward_backtest(
    feats: pd.DataFrame,
    proxy: dict[str, Any],
    cost_bps: float = 10.0,
) -> dict[str, Any]:
    """
    Evaluate strictly causal out-of-sample Regime-Adaptive Risk Overlay on AI Complex
    vs AI Buy & Hold and SPY over the walk-forward OOS horizon.

    Every allocation weight w_t applied on day t depends strictly on signals known at t-1.
    """
    market = storage.read_table("market_prices")
    if market is None or market.empty or feats.empty:
        return {"status": "no_data"}

    closes = market_closes(market)
    rets = closes.pct_change(fill_method=None)
    ai_cols = [c for c in config.AI_COMPLEX if c in rets.columns]
    if not ai_cols:
        return {"status": "no_data"}
    ai_ret = rets[ai_cols].mean(axis=1).dropna()
    spy_ret = rets["SPY"].reindex(ai_ret.index).fillna(0.0) if "SPY" in rets.columns else pd.Series(0.0, index=ai_ret.index)

    # Pull causal walk-forward tail probability series if available
    tail_info = (proxy.get("horizons") or {}).get("tail_21d", {})
    oos_tail = tail_info.get("oos_series", {})
    if oos_tail.get("dates") and oos_tail.get("probs"):
        tail_s = pd.Series(
            oos_tail["probs"],
            index=pd.to_datetime(oos_tail["dates"]),
            dtype=float,
        ).reindex(ai_ret.index).ffill()
        start_dt = tail_s.first_valid_index()
    else:
        tail_s = pd.Series(0.15, index=ai_ret.index)
        start_dt = ai_ret.index[min(len(ai_ret) - 1, 250)]

    if start_dt is None:
        return {"status": "insufficient_history"}

    eval_idx = ai_ret.index[ai_ret.index >= start_dt]
    if len(eval_idx) < 40:
        return {"status": "insufficient_history"}

    # Construct strictly lagged (t-1) causal risk exposure score in [0.25, 1.00]
    temp_s = feats["temperature"].reindex(eval_idx).ffill().fillna(50.0)
    stress_s = feats["p_stress"].reindex(eval_idx).ffill().fillna(0.0) if "p_stress" in feats.columns else pd.Series(0.0, index=eval_idx)
    bread_s = feats["ai_breadth_20d"].reindex(eval_idx).ffill().fillna(0.5) if "ai_breadth_20d" in feats.columns else pd.Series(0.5, index=eval_idx)
    t_prob = tail_s.reindex(eval_idx).ffill().fillna(0.15)

    # Smooth defensive throttle when causal tail risk, turbulence, or narrowing froth spikes
    raw_w = pd.Series(1.0, index=eval_idx)
    raw_w -= ((t_prob - 0.18).clip(lower=0.0) * 1.6)
    raw_w -= (0.25 * (stress_s >= 0.70).astype(float))
    raw_w -= (0.20 * ((temp_s >= 72.0) & (bread_s < 0.45)).astype(float))
    raw_w = raw_w.clip(0.25, 1.0)

    # Smooth 5-day EMA and lag by 1 trading day so w_t only uses information <= t-1
    target_w = raw_w.ewm(span=5, min_periods=1).mean().shift(1).fillna(1.0)
    turnover = target_w.diff().abs().fillna(0.0)
    tc = turnover * (cost_bps / 10000.0)

    ai_eval = ai_ret.reindex(eval_idx).fillna(0.0)
    spy_eval = spy_ret.reindex(eval_idx).fillna(0.0)
    strat_eval = target_w * ai_eval - tc

    eq_strat = (1.0 + strat_eval).cumprod() * 100.0
    eq_ai = (1.0 + ai_eval).cumprod() * 100.0
    eq_spy = (1.0 + spy_eval).cumprod() * 100.0

    dd_strat = (eq_strat / eq_strat.cummax() - 1.0) * 100.0
    dd_ai = (eq_ai / eq_ai.cummax() - 1.0) * 100.0

    return {
        "status": "ok",
        "start_date": eval_idx[0].strftime(config.RUN_DATE_FMT),
        "end_date": eval_idx[-1].strftime(config.RUN_DATE_FMT),
        "n_days": int(len(eval_idx)),
        "cost_bps": cost_bps,
        "latest_weight": round(float(target_w.iloc[-1]), 3),
        "avg_weight": round(float(target_w.mean()), 3),
        "metrics": {
            "BubbleWatch_RiskScaled": _perf_metrics(strat_eval, turnover_daily=turnover, n_trials=4),
            "AI_Complex_BuyHold": _perf_metrics(ai_eval, n_trials=1),
            "SPY_Benchmark": _perf_metrics(spy_eval, n_trials=1),
        },
        "series": {
            "dates": [d.strftime(config.RUN_DATE_FMT) for d in eval_idx],
            "strategy": [round(float(v), 2) for v in eq_strat],
            "ai_bh": [round(float(v), 2) for v in eq_ai],
            "spy": [round(float(v), 2) for v in eq_spy],
            "weight": [round(float(v), 3) for v in target_w],
            "dd_strategy": [round(float(v), 2) for v in dd_strat],
            "dd_ai": [round(float(v), 2) for v in dd_ai],
        },
    }
