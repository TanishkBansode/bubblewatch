from __future__ import annotations

import logging
from typing import Any

import numpy as np
import pandas as pd
from lppls.lppls import LPPLS

logger = logging.getLogger("bubblewatch.lppls")


def _residual_stationarity_score(residuals: np.ndarray) -> float:
    """
    Test whether LPPLS residuals behave like stationary mean-reverting noise (high trust)
    rather than an uncaptured random-walk trend, via fast ADF AR(1) t-statistic.
    """
    if len(residuals) < 25:
        return 0.0
    dy = np.diff(residuals)
    y_lag = residuals[:-1]
    X = np.column_stack([np.ones(len(dy)), y_lag])
    try:
        beta, *_ = np.linalg.lstsq(X, dy, rcond=None)
        err = dy - X @ beta
        dof = max(1, len(dy) - 2)
        s2 = float((err @ err) / dof)
        cov = s2 * np.linalg.pinv(X.T @ X)
        se = float(np.sqrt(max(1e-18, cov[1, 1])))
        t_stat = float(beta[1] / se)
    except Exception:
        return 0.0
    # Dickey-Fuller 5% critical value ~ -2.88; map [-4.5, -1.5] -> [1.0, 0.0]
    return float(np.clip((-t_stat - 1.5) / 3.0, 0.0, 1.0))


def compute_lppls_hazard(
    index_series: pd.Series,
    windows: list[int] | None = None,
    max_searches: int = 12,
) -> dict[str, Any]:
    """
    Filimonov-Sornette (2013) Multi-Scale DS-LPPLS Confidence & Trust Indicators.

    Filtering criteria (Sornette, Demos, & Zhang standard):
      - 0.10 <= m <= 0.90 (super-exponential power-law acceleration)
      - 4.0 <= omega <= 15.0 (log-periodic angular frequency)
      - B < 0 (positive bubble acceleration) [also scans symmetric anti-bubble B > 0]
      - t2 < t_c <= t2 + 126 (critical singularity within 6 months)
      - O >= 2.0 (minimum log-periodic oscillation cycles)
      - D >= 0.5 (damping condition D = m|B| / (omega|C|) ensuring non-negative hazard rate)

    Returns DS-LPPLS Confidence (fraction of passing windows), DS-LPPLS Trust (residual
    stationarity & oscillation coherence across passing fits), median/IQR days to t_c,
    and symmetric negative anti-bubble confidence.
    """
    clean_series = index_series.dropna()
    if len(clean_series) < 100:
        return {
            "status": "insufficient_history",
            "confidence": 0.0,
            "trust": 0.0,
            "antibubble_confidence": 0.0,
            "hazard_level": "none",
            "median_days_to_tc": None,
            "iqr_days_to_tc": None,
            "passing_fits": 0,
            "total_windows": 0,
        }

    if windows is None:
        # 18 nested multiscale windows from 60d (~3m) to 230d (~11m)
        windows = list(range(60, 235, 10))

    usable_windows = [w for w in windows if w <= len(clean_series)]
    if not usable_windows:
        return {
            "status": "insufficient_history",
            "confidence": 0.0,
            "trust": 0.0,
            "antibubble_confidence": 0.0,
            "hazard_level": "none",
            "median_days_to_tc": None,
            "iqr_days_to_tc": None,
            "passing_fits": 0,
            "total_windows": 0,
        }

    log_prices = np.log(clean_series.to_numpy(dtype=float))
    total_len = len(log_prices)
    time_arr = np.arange(total_len, dtype=float)

    valid_fits = 0
    antibubble_fits = 0
    tc_offsets: list[float] = []
    trust_scores: list[float] = []

    for w in usable_windows:
        w_time = time_arr[-w:]
        w_log_p = log_prices[-w:]

        t_start = float(w_time[0])
        shifted_time = w_time - t_start
        t2 = float(shifted_time[-1])
        obs = np.array([shifted_time, w_log_p])

        try:
            model = LPPLS(observations=obs)
            tc, m, omega, a, b, c, c1, c2, O, D = model.fit(max_searches=max_searches)

            tc_f = float(tc)
            m_f = float(m)
            w_f = float(omega)
            b_f = float(b)
            c_mag = float(np.hypot(c1, c2))
            O_f = float(O)
            D_f = (m_f * abs(b_f)) / (w_f * c_mag) if (w_f > 0 and c_mag > 1e-12) else float(D)

            is_super_exp = 0.10 <= m_f <= 0.90
            is_valid_omega = 4.0 <= w_f <= 15.0
            is_forward_tc = t2 < tc_f <= (t2 + 126.0)
            is_oscillating = O_f >= 2.0
            is_damped = np.isfinite(D_f) and D_f >= 0.50

            if is_super_exp and is_valid_omega and is_forward_tc and is_oscillating and is_damped:
                if b_f < 0:
                    valid_fits += 1
                    tc_offsets.append(tc_f - t2)
                    yhat = model.lppls(shifted_time, tc_f, m_f, w_f, float(a), b_f, float(c1), float(c2))
                    resid = w_log_p - yhat
                    stat_score = _residual_stationarity_score(resid)
                    # Goodness of fit relative to linear trend
                    ss_tot = float(np.sum((w_log_p - np.mean(w_log_p)) ** 2))
                    r2 = 1.0 - float(np.sum(resid**2)) / max(1e-12, ss_tot)
                    trust_scores.append(0.5 * stat_score + 0.5 * float(np.clip(r2, 0.0, 1.0)))
                elif b_f > 0:
                    antibubble_fits += 1
        except Exception:
            continue

    total_w = len(usable_windows)
    confidence = float(valid_fits / total_w) if total_w > 0 else 0.0
    antibubble_conf = float(antibubble_fits / total_w) if total_w > 0 else 0.0
    trust = float(np.mean(trust_scores) * confidence) if trust_scores else 0.0

    if confidence >= 0.50 and trust >= 0.25:
        hazard_level = "critical"
    elif confidence >= 0.30:
        hazard_level = "elevated"
    elif confidence >= 0.15:
        hazard_level = "low"
    else:
        hazard_level = "none"

    median_days = float(np.median(tc_offsets)) if tc_offsets else None
    iqr_days = float(np.percentile(tc_offsets, 75) - np.percentile(tc_offsets, 25)) if len(tc_offsets) >= 2 else None

    return {
        "status": "ok",
        "confidence": round(confidence, 3),
        "trust": round(trust, 3),
        "antibubble_confidence": round(antibubble_conf, 3),
        "hazard_level": hazard_level,
        "median_days_to_tc": round(median_days, 1) if median_days is not None else None,
        "iqr_days_to_tc": round(iqr_days, 1) if iqr_days is not None else None,
        "passing_fits": valid_fits,
        "total_windows": total_w,
    }


def compute_lppls_history(
    index_series: pd.Series,
    lookback_days: int = 120,
    step: int = 10,
    max_searches: int = 8,
) -> dict[str, list[Any]]:
    """Compute historical DS-LPPLS Confidence & Trust trajectory over recent sessions for visualization."""
    clean = index_series.dropna()
    if len(clean) < 120:
        return {"dates": [], "confidence": [], "trust": []}

    start_pos = max(100, len(clean) - lookback_days)
    eval_positions = list(range(start_pos, len(clean), step))
    if (len(clean) - 1) not in eval_positions:
        eval_positions.append(len(clean) - 1)

    dates: list[str] = []
    confs: list[float] = []
    trusts: list[float] = []
    compact_windows = [60, 90, 120, 150, 180, 210]

    for pos in eval_positions:
        sub = clean.iloc[: pos + 1]
        res = compute_lppls_hazard(sub, windows=compact_windows, max_searches=max_searches)
        dates.append(clean.index[pos].strftime("%Y-%m-%d"))
        confs.append(round(float(res.get("confidence", 0.0)), 3))
        trusts.append(round(float(res.get("trust", 0.0)), 3))

    return {"dates": dates, "confidence": confs, "trust": trusts}
