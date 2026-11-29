from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd
from sklearn.covariance import LedoitWolf


def yang_zhang_volatility(
    open_p: pd.Series,
    high_p: pd.Series,
    low_p: pd.Series,
    close_p: pd.Series,
    window: int = 20,
    min_periods: int = 10,
) -> pd.Series:
    """
    Yang & Zhang (2000) minimum-variance unbiased range-based volatility estimator (annualized).
    Handles overnight jumps and intraday drift cleanly; falls back to close-to-close vol if OHLC missing.
    """
    c = close_p.where(close_p > 0)
    o = open_p.where(open_p > 0)
    h = high_p.where(high_p > 0)
    l = low_p.where(low_p > 0)

    if o.notna().sum() < min_periods or h.notna().sum() < min_periods or l.notna().sum() < min_periods:
        cc_ret = np.log(c / c.shift(1))
        return cc_ret.rolling(window, min_periods=min_periods).std() * np.sqrt(252.0)

    prev_c = c.shift(1)
    log_oc = np.log(o / prev_c)
    log_co = np.log(c / o)
    log_ho = np.log(h / o)
    log_lo = np.log(l / o)
    log_hc = np.log(h / c)
    log_lc = np.log(l / c)

    rs = log_hc * log_ho + log_lc * log_lo
    sigma_o2 = log_oc.rolling(window, min_periods=min_periods).var()
    sigma_c2 = log_co.rolling(window, min_periods=min_periods).var()
    sigma_rs2 = rs.rolling(window, min_periods=min_periods).mean()

    k = 0.34 / (1.34 + (window + 1.0) / max(1.0, window - 1.0))
    yz_var = (sigma_o2 + k * sigma_c2 + (1.0 - k) * sigma_rs2).clip(lower=0.0)
    yz_vol = np.sqrt(yz_var * 252.0)

    # Fallback where OHLC was partially unavailable early in series
    cc_vol = np.log(c / prev_c).rolling(window, min_periods=min_periods).std() * np.sqrt(252.0)
    return yz_vol.combine_first(cc_vol)


def compute_absorption_ratio(
    rets: pd.DataFrame,
    window: int = 250,
    min_periods: int = 120,
    top_frac: float = 0.20,
) -> pd.DataFrame:
    """
    Kritzman, Li, Page, & Rigobon (2011) Absorption Ratio (AR) and Standardized AR Shift.

    AR_t = sum(top k eigenvalues of correlation matrix) / sum(all N eigenvalues).
    Standardized AR Shift = (AR_15d_MA - AR_250d_MA) / AR_250d_STD.
    Strictly causal (uses only trailing returns up to day t).
    """
    n_dates = len(rets)
    ar_vals = np.full(n_dates, np.nan, dtype=float)
    arr = rets.to_numpy(dtype=float)

    for t in range(min_periods - 1, n_dates):
        start = max(0, t - window + 1)
        win = arr[start : t + 1]
        # Keep constituents with >= 80% valid observations in window
        valid_cols = np.sum(~np.isnan(win), axis=0) >= max(30, int(0.8 * len(win)))
        sub = win[:, valid_cols]
        if sub.shape[1] < 3:
            continue
        # Zero-fill residual isolated missing cells after demeaning valid entries
        col_means = np.nanmean(sub, axis=0)
        col_stds = np.nanstd(sub, axis=0)
        good_var = col_stds > 1e-10
        sub = sub[:, good_var]
        if sub.shape[1] < 3:
            continue
        sub = (sub - col_means[good_var]) / col_stds[good_var]
        sub = np.nan_to_num(sub, nan=0.0)

        corr = (sub.T @ sub) / max(1, sub.shape[0] - 1)
        eigvals = np.linalg.eigvalsh(corr)
        eigvals = np.sort(np.maximum(eigvals, 0.0))[::-1]
        total_var = float(np.sum(eigvals))
        if total_var <= 0:
            continue
        k = max(1, int(math.ceil(top_frac * len(eigvals))))
        ar_vals[t] = float(np.sum(eigvals[:k]) / total_var)

    ar_s = pd.Series(ar_vals, index=rets.index, name="absorption_ratio")
    ar_fast = ar_s.rolling(15, min_periods=5).mean()
    ar_slow = ar_s.rolling(window, min_periods=60).mean()
    ar_std = ar_s.rolling(window, min_periods=60).std().replace(0.0, np.nan)
    ar_shift = (ar_fast - ar_slow) / ar_std
    return pd.DataFrame({"absorption_ratio": ar_s, "ar_shift": ar_shift}, index=rets.index)


def compute_turbulence_index(
    rets: pd.DataFrame,
    window: int = 252,
    min_periods: int = 120,
    refit_stride: int = 5,
) -> pd.DataFrame:
    """
    Kritzman & Li (2010) Strictly Causal Mahalanobis Financial Turbulence Index.

    At day t, (mu_{t-1}, Sigma_{t-1}) is estimated via Ledoit-Wolf shrinkage strictly over
    trailing [t - window : t] (excluding day t), eliminating any look-ahead leakage.
    """
    n_dates = len(rets)
    ti_vals = np.full(n_dates, np.nan, dtype=float)
    arr = rets.to_numpy(dtype=float)

    cached_step = -999
    cached_cols: np.ndarray | None = None
    cached_mu: np.ndarray | None = None
    cached_prec: np.ndarray | None = None

    for t in range(min_periods, n_dates):
        if (t - cached_step) >= refit_stride or cached_prec is None:
            start = max(0, t - window)
            hist = arr[start:t]  # strictly prior to day t
            valid_cols = np.sum(~np.isnan(hist), axis=0) >= max(40, int(0.85 * len(hist)))
            sub = hist[:, valid_cols]
            if sub.shape[1] >= 3:
                # Filter rows where all selected cols are present (or median-fill isolated NaNs from hist only)
                meds = np.nanmedian(sub, axis=0)
                sub_filled = np.where(np.isnan(sub), meds, sub)
                stds = np.std(sub_filled, axis=0)
                non_const = stds > 1e-10
                if np.sum(non_const) >= 3:
                    idx_cols = np.where(valid_cols)[0][non_const]
                    clean_hist = sub_filled[:, non_const]
                    try:
                        lw = LedoitWolf(store_precision=True).fit(clean_hist)
                        cached_cols = idx_cols
                        cached_mu = lw.location_
                        cached_prec = lw.precision_
                        cached_step = t
                    except Exception:
                        cached_prec = None

        if cached_prec is not None and cached_cols is not None and cached_mu is not None:
            r_t = arr[t, cached_cols]
            if np.isnan(r_t).any():
                r_t = np.where(np.isnan(r_t), cached_mu, r_t)
            diff = r_t - cached_mu
            d2 = float(diff @ cached_prec @ diff) / len(cached_cols)
            ti_vals[t] = max(0.0, d2)

    ti_s = pd.Series(ti_vals, index=rets.index, name="turbulence_raw")
    return pd.DataFrame(
        {
            "turbulence_raw": ti_s,
            "turbulence_5d": ti_s.rolling(5, min_periods=1).mean(),
            "turbulence_20d": ti_s.rolling(20, min_periods=5).mean(),
        },
        index=rets.index,
    )


def compute_pollet_wilson(
    rets: pd.DataFrame,
    window: int = 20,
    min_periods: int = 12,
) -> pd.DataFrame:
    """
    Pollet & Wilson (2010) Average Pairwise Stock Correlation and Idiosyncratic Variance.

    Average correlation: (1^T R 1 - N) / (N (N - 1)), using only valid constituents in window.
    """
    n_dates = len(rets)
    avg_corr = np.full(n_dates, np.nan, dtype=float)
    idio_vol = np.full(n_dates, np.nan, dtype=float)
    arr = rets.to_numpy(dtype=float)

    for t in range(min_periods - 1, n_dates):
        start = max(0, t - window + 1)
        win = arr[start : t + 1]
        valid_cols = np.sum(~np.isnan(win), axis=0) >= min_periods
        sub = win[:, valid_cols]
        if sub.shape[1] < 3:
            continue
        stds = np.nanstd(sub, axis=0)
        non_const = stds > 1e-10
        sub = sub[:, non_const]
        n_assets = sub.shape[1]
        if n_assets < 3:
            continue

        means = np.nanmean(sub, axis=0)
        stds = np.nanstd(sub, axis=0)
        z = np.nan_to_num((sub - means) / stds, nan=0.0)
        corr = (z.T @ z) / max(1, sub.shape[0] - 1)
        np.fill_diagonal(corr, 1.0)
        corr = np.clip(corr, -1.0, 1.0)
        avg_rho = (float(np.sum(corr)) - n_assets) / (n_assets * (n_assets - 1))
        avg_corr[t] = float(np.clip(avg_rho, -1.0, 1.0))

        # Average constituent annualized variance minus equal-weight basket variance
        mean_stock_var = float(np.mean(stds**2) * 252.0)
        valid_rows = ~np.all(np.isnan(sub), axis=1)
        if np.any(valid_rows):
            basket_ret = np.nanmean(sub[valid_rows], axis=1)
            basket_var = float(np.var(basket_ret) * 252.0)
        else:
            basket_var = 0.0
        idio_vol[t] = float(math.sqrt(max(0.0, mean_stock_var - basket_var)))

    return pd.DataFrame(
        {
            f"avg_corr_{window}d": avg_corr,
            f"idio_vol_{window}d": idio_vol,
        },
        index=rets.index,
    )


def _hc1_adf_tstat(y: np.ndarray, dy: np.ndarray, dy_lag: np.ndarray) -> float:
    """
    Compute right-tailed Augmented Dickey-Fuller t-statistic for beta on y_{t-1}
    with White (1980) HC1 heteroskedasticity-robust standard errors.
    Model: dy_t = alpha + beta * y_{t-1} + gamma * dy_{t-1} + eps_t.
    """
    n = len(dy)
    if n < 15:
        return np.nan
    X = np.column_stack([np.ones(n), y, dy_lag])
    k = X.shape[1]
    xtx = X.T @ X
    try:
        xtx_inv = np.linalg.inv(xtx)
    except np.linalg.LinAlgError:
        xtx_inv = np.linalg.pinv(xtx)
    beta = xtx_inv @ (X.T @ dy)
    resid = dy - X @ beta

    # White HC1 sandwich: (n / (n - k)) * (X'X)^-1 (X' diag(e^2) X) (X'X)^-1
    scale = n / max(1, n - k)
    Xw = X * resid[:, None]
    meat = Xw.T @ Xw
    cov = scale * (xtx_inv @ meat @ xtx_inv)
    se_beta1 = float(np.sqrt(max(1e-18, cov[1, 1])))
    return float(beta[1] / se_beta1)


def compute_psy_bsadf(
    price_series: pd.Series,
    min_window: int = 45,
    max_window: int = 250,
    stride: int = 5,
    bootstrap_reps: int = 120,
    seed: int = 42,
) -> dict[str, Any]:
    """
    Phillips, Shi, & Yu (2015) Causal Backward Sup ADF (BSADF) & GSADF explosive bubble test,
    upgraded with White HC1 heteroskedasticity-robust t-statistics (addressing stochastic volatility
    over-rejection) and wild-bootstrap finite-sample critical values.

    Strictly causal: BSADF_t depends ONLY on prices up to date t.
    """
    clean = price_series.dropna()
    clean = clean[clean > 0]
    if len(clean) < min_window + 5:
        return {
            "series": pd.Series(np.nan, index=price_series.index, name="bsadf_stat"),
            "gsadf": np.nan,
            "crit_90": np.nan,
            "crit_95": np.nan,
            "crit_99": np.nan,
            "latest_bsadf": np.nan,
            "exuberant": False,
        }

    log_p = np.log(clean.to_numpy(dtype=float))
    n = len(log_p)
    # Build aligned regression arrays starting at t=2 (len = n - 2)
    dy_all = np.diff(log_p)[1:]       # dy_t = y_t - y_{t-1}, t=2..n-1
    y_lag_all = log_p[1:-1]           # y_{t-1}
    dy_lag_all = np.diff(log_p)[:-1]  # dy_{t-1}
    m = len(dy_all)

    bsadf_arr = np.full(n, np.nan, dtype=float)
    min_obs = max(25, min_window - 2)

    for end_idx in range(min_obs, m + 1):
        earliest_start = max(0, end_idx - max_window)
        starts = list(range(earliest_start, end_idx - min_obs + 1, stride))
        if 0 not in starts and end_idx <= max_window * 2:
            starts.append(0)
        if not starts:
            starts = [earliest_start]
        sup_t = -np.inf
        for s_idx in starts:
            t_val = _hc1_adf_tstat(y_lag_all[s_idx:end_idx], dy_all[s_idx:end_idx], dy_lag_all[s_idx:end_idx])
            if np.isfinite(t_val) and t_val > sup_t:
                sup_t = t_val
        if np.isfinite(sup_t):
            # end_idx in regression space corresponds to original index end_idx + 1
            bsadf_arr[end_idx + 1] = sup_t

    bsadf_clean = pd.Series(bsadf_arr, index=clean.index, name="bsadf_stat")
    gsadf = float(np.nanmax(bsadf_arr)) if np.isfinite(bsadf_arr).any() else np.nan

    # Wild bootstrap finite-sample critical values under random walk null calibrated to empirical shocks
    rng = np.random.default_rng(seed)
    emp_dy = np.diff(log_p)
    boot_len = min(len(emp_dy), max_window)
    emp_dy_tail = emp_dy[-boot_len:]
    boot_sup = []
    boot_min = max(25, min_window - 2)
    for _ in range(bootstrap_reps):
        signs = rng.choice([-1.0, 1.0], size=boot_len)
        sim_dy = emp_dy_tail * signs
        sim_y = np.concatenate([[0.0], np.cumsum(sim_dy)])
        b_dy = np.diff(sim_y)[1:]
        b_ylag = sim_y[1:-1]
        b_dylag = np.diff(sim_y)[:-1]
        # Sample representative final horizon sup statistic for BSADF null distribution
        end_i = len(b_dy)
        sup_b = -np.inf
        for s_i in range(0, end_i - boot_min + 1, max(stride, 8)):
            tv = _hc1_adf_tstat(b_ylag[s_i:end_i], b_dy[s_i:end_i], b_dylag[s_i:end_i])
            if np.isfinite(tv) and tv > sup_b:
                sup_b = tv
        if np.isfinite(sup_b):
            boot_sup.append(sup_b)

    if boot_sup:
        c90, c95, c99 = np.percentile(boot_sup, [90, 95, 99])
    else:
        c90, c95, c99 = 1.25, 1.65, 2.35

    aligned_series = bsadf_clean.reindex(price_series.index)
    latest_val = float(bsadf_clean.dropna().iloc[-1]) if not bsadf_clean.dropna().empty else np.nan

    return {
        "series": aligned_series,
        "gsadf": round(gsadf, 4) if np.isfinite(gsadf) else None,
        "crit_90": round(float(c90), 4),
        "crit_95": round(float(c95), 4),
        "crit_99": round(float(c99), 4),
        "latest_bsadf": round(latest_val, 4) if np.isfinite(latest_val) else None,
        "exuberant": bool(np.isfinite(latest_val) and latest_val > float(c95)),
    }
