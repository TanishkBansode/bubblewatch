from __future__ import annotations

import json
import math
from typing import Any, Iterator

import numpy as np
import pandas as pd
from scipy.stats import norm
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import RobustScaler

from . import config, regime as regime_module, storage
from .features import MODEL_FEATURES, basket_index, build_feature_frame, market_closes

HORIZON_DAYS = 5


class PurgedKFold:
    """
    Marcos Lopez de Prado (2018) Purged & Embargoed K-Fold Cross-Validation.

    Given label evaluation end-times `t1` (index -> timestamp when outcome is observed),
    removes from each training fold:
      1. Any observation whose label interval [t_i, t1_i] overlaps the test window [t_start, t_end].
      2. An embargo buffer of `embargo_pct` observations immediately following t_end.
    """

    def __init__(self, n_splits: int = 5, embargo_pct: float = 0.02):
        self.n_splits = n_splits
        self.embargo_pct = embargo_pct

    def split(self, X: pd.DataFrame, t1: pd.Series) -> Iterator[tuple[np.ndarray, np.ndarray]]:
        n = len(X)
        if n < self.n_splits * 4:
            raise ValueError("Insufficient rows for PurgedKFold")
        indices = np.arange(n)
        embargo = max(1, int(math.ceil(n * self.embargo_pct)))
        fold_sizes = np.full(self.n_splits, n // self.n_splits, dtype=int)
        fold_sizes[: n % self.n_splits] += 1

        idx_times = X.index
        t1_aligned = t1.reindex(idx_times)

        current = 0
        for fold_size in fold_sizes:
            start = current
            stop = current + fold_size
            current = stop
            test_idx = indices[start:stop]
            t_test_start = idx_times[start]
            t_test_end = idx_times[stop - 1]
            t1_test_max = t1_aligned.iloc[test_idx].max()
            if pd.isna(t1_test_max):
                t1_test_max = t_test_end

            train_mask = np.ones(n, dtype=bool)
            train_mask[test_idx] = False

            # Purge prior training samples whose forward outcome overlaps test window start
            prior_idx = indices[:start]
            if len(prior_idx) > 0:
                overlap_prior = t1_aligned.iloc[prior_idx].to_numpy() >= np.datetime64(t_test_start)
                train_mask[prior_idx[overlap_prior]] = False

            # Purge/embargo post-test samples before t1_test_max + embargo bars
            after_start = stop
            embargo_stop = min(n, stop + embargo)
            train_mask[after_start:embargo_stop] = False
            post_idx = indices[embargo_stop:]
            if len(post_idx) > 0:
                overlap_post = idx_times[post_idx].to_numpy() <= np.datetime64(t1_test_max)
                train_mask[post_idx[overlap_post]] = False

            yield indices[train_mask], test_idx


def _ai_index(closes: pd.DataFrame) -> pd.Series:
    rets = closes.pct_change(fill_method=None)
    return basket_index(rets, config.AI_COMPLEX)


def compute_sample_weights(n: int, horizon_days: int, recency_halflife: int = 380) -> np.ndarray:
    """
    Combine overlapping-label uniqueness adjustment (1 / horizon_days baseline) with gentle
    exponential recency weighting normalized to mean=1.0.
    """
    ages = np.arange(n - 1, -1, -1, dtype=float)
    decay = np.exp(-np.log(2.0) * ages / max(50, recency_halflife))
    # Uniqueness scaling keeps gradient magnitudes well-behaved across horizons
    uniq = 1.0 / max(1.0, float(horizon_days))
    w = decay * uniq
    mean_w = float(np.mean(w))
    return w / mean_w if mean_w > 0 else np.ones(n, dtype=float)


def brier_decomposition(y_true: np.ndarray, y_prob: np.ndarray, n_bins: int = 5) -> dict[str, Any]:
    """
    Murphy (1973) Brier score calibration decomposition on binned probabilistic forecasts:
      Brier = Reliability - Resolution + Uncertainty
    """
    y = np.asarray(y_true, dtype=float)
    p = np.clip(np.asarray(y_prob, dtype=float), 1e-6, 1.0 - 1e-6)
    n = len(y)
    if n == 0:
        return {
            "brier": 0.0,
            "uncertainty": 0.0,
            "reliability": 0.0,
            "resolution": 0.0,
            "bins": [],
        }

    y_bar = float(y.mean())
    unc = y_bar * (1.0 - y_bar)
    bin_edges = np.linspace(0.0, 1.0, n_bins + 1)
    bin_idx = np.clip(np.digitize(p, bin_edges) - 1, 0, n_bins - 1)

    rel = 0.0
    res = 0.0
    bins_out = []
    for k in range(n_bins):
        mask = bin_idx == k
        nk = int(np.sum(mask))
        if nk > 0:
            pk = float(p[mask].mean())
            yk = float(y[mask].mean())
            rel += nk * ((pk - yk) ** 2)
            res += nk * ((yk - y_bar) ** 2)
            bins_out.append({
                "bin": f"{bin_edges[k]:.1f}-{bin_edges[k+1]:.1f}",
                "mean_pred": round(pk, 3),
                "emp_freq": round(yk, 3),
                "n": nk,
            })
    rel /= n
    res /= n
    brier = float(np.mean((p - y) ** 2))
    return {
        "brier": round(brier, 4),
        "uncertainty": round(unc, 4),
        "reliability": round(rel, 4),
        "resolution": round(res, 4),
        "bins": bins_out,
    }


def diebold_mariano_test(
    y_true: np.ndarray,
    p_model: np.ndarray,
    p_bench: np.ndarray,
    horizon: int = 5,
) -> dict[str, float | None]:
    """
    Diebold & Mariano (1995) test of equal Brier loss accuracy using Newey-West HAC variance
    with Bartlett kernel up to lag = max(1, horizon - 1) to handle overlapping forward horizons.
    Negative DM stat means model has LOWER loss (better) than benchmark.
    """
    y = np.asarray(y_true, dtype=float)
    pm = np.asarray(p_model, dtype=float)
    pb = np.asarray(p_bench, dtype=float)
    d = (pm - y) ** 2 - (pb - y) ** 2
    n = len(d)
    if n < 20:
        return {"dm_stat": None, "p_value": None}

    d_bar = float(np.mean(d))
    dc = d - d_bar
    max_lag = min(max(1, horizon - 1), n // 4)
    gamma0 = float(np.dot(dc, dc) / n)
    var_hac = gamma0
    for lag in range(1, max_lag + 1):
        weight = 1.0 - lag / (max_lag + 1.0)
        gamma_l = float(np.dot(dc[lag:], dc[:-lag]) / n)
        var_hac += 2.0 * weight * gamma_l

    if var_hac <= 1e-16:
        if abs(d_bar) <= 1e-16:
            return {"dm_stat": 0.0, "p_value": 1.0}
        return {"dm_stat": -99.0 if d_bar < 0 else 99.0, "p_value": 0.0}
    dm_stat = d_bar / math.sqrt(var_hac / n)
    # Two-sided normal p-value (Harvey-Leybourne-Newbold finite-sample correction optional)
    p_val = float(2.0 * (1.0 - norm.cdf(abs(dm_stat))))
    return {"dm_stat": round(dm_stat, 3), "p_value": round(p_val, 4)}


def pesaran_timmermann_test(y_true: np.ndarray, y_pred_bin: np.ndarray) -> dict[str, float | None]:
    """
    Pesaran & Timmermann (1992) nonparametric directional predictive accuracy test.
    Positive PT stat indicates directional skill above independent random chance.
    """
    y = (np.asarray(y_true, dtype=float) > 0.5).astype(float)
    x = (np.asarray(y_pred_bin, dtype=float) > 0.5).astype(float)
    n = len(y)
    if n < 20:
        return {"pt_stat": None, "p_value": None}

    py = float(y.mean())
    px = float(x.mean())
    p_hat = float((y == x).mean())
    p_star = py * px + (1.0 - py) * (1.0 - px)

    if p_star <= 0 or p_star >= 1 or px in (0.0, 1.0) or py in (0.0, 1.0):
        return {"pt_stat": 0.0, "p_value": 1.0}

    var_p = (p_star * (1.0 - p_star)) / n
    var_pstar = (
        ((2.0 * py - 1.0) ** 2 * px * (1.0 - px)) / n
        + ((2.0 * px - 1.0) ** 2 * py * (1.0 - py)) / n
        + (4.0 * px * py * (1.0 - px) * (1.0 - py)) / (n**2)
    )
    denom = var_p - var_pstar
    if denom <= 1e-16:
        return {"pt_stat": 0.0, "p_value": 1.0}
    pt = (p_hat - p_star) / math.sqrt(denom)
    p_val = float(1.0 - norm.cdf(pt))  # One-sided skill > random
    return {"pt_stat": round(pt, 3), "p_value": round(p_val, 4)}


def make_supervised(
    feats: pd.DataFrame,
    idx: pd.Series,
    horizon_days: int = HORIZON_DAYS,
    x_cols: list[str] | None = None,
    is_tail_risk: bool = False,
    tail_threshold: float = -0.05,
    bench_idx: pd.Series | None = None,
) -> pd.DataFrame:
    """
    Build supervised training frame with clean forward targets and exact `t1` label end timestamps.
    Does NOT perform full-sample median imputation (imputation must run strictly inside CV/walk-forward folds).
    """
    df = feats.copy()
    aligned_idx = idx.reindex(df.index)
    fwd = aligned_idx.shift(-horizon_days) / aligned_idx - 1.0

    if bench_idx is not None:
        aligned_b = bench_idx.reindex(df.index)
        fwd_b = aligned_b.shift(-horizon_days) / aligned_b - 1.0
        excess = fwd - fwd_b
        df["target"] = (excess > 0.0).astype(float).where(excess.notna())
    elif is_tail_risk:
        df["target"] = (fwd <= tail_threshold).astype(float).where(fwd.notna())
    else:
        df["target"] = (fwd > 0.0).astype(float).where(fwd.notna())

    # Exact observation timestamp when forward return completes (for PurgedKFold)
    t1_series = pd.Series(df.index, index=df.index).shift(-horizon_days)
    df["t1"] = t1_series

    cols = x_cols if x_cols is not None else [c for c in MODEL_FEATURES if c in df.columns]
    # Forward-fill tiny indicator holidays up to 5 days; keep NaNs for strictly in-fold imputation
    for col in cols:
        if col in df.columns:
            df[col] = df[col].ffill(limit=5)

    # Drop only rows where EVERY feature is NaN or target is unobservable
    if cols:
        df = df.dropna(subset=cols, how="all")
    df = df.dropna(subset=["target", "t1"])
    return df


def _candidate_pipelines() -> dict[str, Any]:
    """Candidate strongly regularized estimators with strictly in-fold imputation & scaling."""
    return {
        "Logistic_L2": make_pipeline(
            SimpleImputer(strategy="median", keep_empty_features=True),
            RobustScaler(),
            LogisticRegression(C=0.005, solver="lbfgs", max_iter=1000, random_state=42),
        ),
        "Logistic_L1_Sparse": make_pipeline(
            SimpleImputer(strategy="median", keep_empty_features=True),
            RobustScaler(),
            LogisticRegression(C=0.04, l1_ratio=1.0, solver="liblinear", max_iter=1000, random_state=42),
        ),
        "RandomForest_Shallow": make_pipeline(
            SimpleImputer(strategy="median", keep_empty_features=True),
            RandomForestClassifier(
                n_estimators=80,
                max_depth=2,
                min_samples_leaf=45,
                max_features="sqrt",
                n_jobs=1,
                random_state=42,
            ),
        ),
    }


def _skill_label(model_brier: float, benchmark_brier: float, n: int) -> str:
    if n < 30:
        return "too_early"
    if model_brier < benchmark_brier - 0.003:
        return "edge"
    if model_brier > benchmark_brier + 0.003:
        return "worse"
    return "neutral"


def _evaluate_horizon_target(
    feats: pd.DataFrame,
    idx: pd.Series,
    x_cols: list[str],
    horizon_days: int,
    target_name: str,
    is_tail_risk: bool = False,
    tail_threshold: float = -0.05,
    bench_idx: pd.Series | None = None,
) -> dict[str, Any]:
    """
    Run strict Expanding-Window Walk-Forward OOS Evaluation + Purged K-Fold tournament,
    then refit calibrated ensemble on full historical data for live forward forecasting.
    """
    data = make_supervised(
        feats,
        idx,
        horizon_days=horizon_days,
        x_cols=x_cols,
        is_tail_risk=is_tail_risk,
        tail_threshold=tail_threshold,
        bench_idx=bench_idx,
    )
    if len(data) < 120 or not x_cols:
        return {"status": "insufficient_history", "rows": len(data)}

    # Drop any feature columns that are 100% NaN in this target's training window
    usable_cols = [c for c in x_cols if data[c].notna().sum() >= 30]
    if not usable_cols:
        return {"status": "insufficient_features", "rows": len(data)}

    X_all = data[usable_cols]
    y_all = data["target"].to_numpy(dtype=float)
    t1_all = data["t1"]

    # 1. Expanding Walk-Forward OOS Backtest (zero leakage, retrained every 21 trading days)
    min_train = max(100, min(250, int(len(data) * 0.45)))
    step = 21
    purge_gap = horizon_days
    candidates = _candidate_pipelines()

    oof_preds: dict[str, list[float]] = {name: [] for name in candidates}
    oof_preds["Ensemble_Blend"] = []
    oof_base_rate: list[float] = []
    oof_y: list[float] = []
    oof_dates: list[str] = []

    for split_pos in range(min_train, len(data), step):
        train_end = max(20, split_pos - purge_gap)
        X_tr = X_all.iloc[:train_end]
        y_tr = y_all[:train_end]
        if len(np.unique(y_tr)) < 2:
            continue

        test_end = min(len(data), split_pos + step)
        X_te = X_all.iloc[split_pos:test_end]
        y_te = y_all[split_pos:test_end]
        if len(X_te) == 0:
            continue

        w_tr = compute_sample_weights(len(X_tr), horizon_days=horizon_days, recency_halflife=600)
        prior_tr = float(y_tr.mean())

        block_probs: dict[str, np.ndarray] = {}
        for name, est in candidates.items():
            clf = clone(est)
            last_step = clf.steps[-1][0]
            try:
                clf.fit(X_tr, y_tr, **{f"{last_step}__sample_weight": w_tr})
                p_raw = clf.predict_proba(X_te)[:, 1]
                # James-Stein shrinkage toward strictly causal expanding climatology prior
                p = np.clip(0.5 * prior_tr + 0.5 * p_raw, 0.02, 0.98)
            except Exception:
                p = np.full(len(X_te), prior_tr)
            block_probs[name] = p
            oof_preds[name].extend(p.tolist())

        # Ensemble = 50% Logistic_L2 + 50% RandomForest_Shallow (stabilized probability blend)
        ens = 0.5 * block_probs["Logistic_L2"] + 0.5 * block_probs["RandomForest_Shallow"]
        oof_preds["Ensemble_Blend"].extend(ens.tolist())
        oof_base_rate.extend([prior_tr] * len(y_te))
        oof_y.extend(y_te.tolist())
        oof_dates.extend([d.strftime(config.RUN_DATE_FMT) for d in data.index[split_pos:test_end]])

    y_oos = np.asarray(oof_y, dtype=float)
    p_base_oos = np.asarray(oof_base_rate, dtype=float)
    const_p = 0.15 if is_tail_risk else 0.50
    p_const_oos = np.full(len(y_oos), const_p, dtype=float)

    tournament: list[dict[str, Any]] = []
    best_name = "Ensemble_Blend"
    best_brier = 999.0

    if len(y_oos) >= 20:
        brier_clim = float(np.mean((p_base_oos - y_oos) ** 2))
        brier_const = float(np.mean((p_const_oos - y_oos) ** 2))
        for m_name in ["Logistic_L2", "Logistic_L1_Sparse", "RandomForest_Shallow", "Ensemble_Blend"]:
            p_m = np.asarray(oof_preds[m_name], dtype=float)
            bs = float(np.mean((p_m - y_oos) ** 2))
            bss = 1.0 - (bs / max(1e-12, brier_clim))
            ll = float(log_loss(y_oos, np.clip(p_m, 1e-6, 1.0 - 1e-6), labels=[0, 1]))
            acc = float(((p_m >= 0.5).astype(float) == y_oos).mean())
            auc = float(roc_auc_score(y_oos, p_m)) if len(np.unique(y_oos)) > 1 else None
            dm_clim = diebold_mariano_test(y_oos, p_m, p_base_oos, horizon=horizon_days)
            pt = pesaran_timmermann_test(y_oos, p_m >= 0.5)
            tournament.append({
                "target": target_name,
                "model": m_name,
                "n_oos": int(len(y_oos)),
                "brier": round(bs, 4),
                "bss_vs_clim": round(bss, 4),
                "log_loss": round(ll, 4),
                "roc_auc": round(auc, 3) if auc is not None else None,
                "accuracy": round(acc, 3),
                "dm_stat": dm_clim["dm_stat"],
                "dm_p": dm_clim["p_value"],
                "pt_stat": pt["pt_stat"],
                "pt_p": pt["p_value"],
            })
            if bs < best_brier:
                best_brier = bs
                best_name = m_name

        # Append baselines to tournament table
        tournament.append({
            "target": target_name,
            "model": "Causal_Climatology",
            "n_oos": int(len(y_oos)),
            "brier": round(brier_clim, 4),
            "bss_vs_clim": 0.0,
            "log_loss": round(float(log_loss(y_oos, np.clip(p_base_oos, 1e-6, 1.0 - 1e-6), labels=[0, 1])), 4),
            "roc_auc": 0.5,
            "accuracy": round(float(((p_base_oos >= 0.5).astype(float) == y_oos).mean()), 3),
            "dm_stat": None,
            "dm_p": None,
            "pt_stat": None,
            "pt_p": None,
        })
        tournament.append({
            "target": target_name,
            "model": f"Constant_{const_p:.2f}",
            "n_oos": int(len(y_oos)),
            "brier": round(brier_const, 4),
            "bss_vs_clim": round(1.0 - (brier_const / max(1e-12, brier_clim)), 4),
            "log_loss": round(float(log_loss(y_oos, p_const_oos, labels=[0, 1])), 4),
            "roc_auc": 0.5,
            "accuracy": round(float(((p_const_oos >= 0.5).astype(float) == y_oos).mean()), 3),
            "dm_stat": None,
            "dm_p": None,
            "pt_stat": None,
            "pt_p": None,
        })

        p_best_oos = np.asarray(oof_preds[best_name], dtype=float)
        decomp = brier_decomposition(y_oos, p_best_oos, n_bins=5)
    else:
        brier_clim = float("nan")
        brier_const = float("nan")
        decomp = {"brier": None, "uncertainty": None, "reliability": None, "resolution": None, "bins": []}

    # 2. Purged K-Fold check for internal diagnostic cross-check
    purged_brier = None
    try:
        pkf = PurgedKFold(n_splits=5, embargo_pct=0.02)
        pkf_p, pkf_y = [], []
        for tr_i, te_i in pkf.split(X_all, t1_all):
            if len(tr_i) < 30 or len(np.unique(y_all[tr_i])) < 2:
                continue
            clf = clone(candidates["Logistic_L2"])
            w_tr = compute_sample_weights(len(tr_i), horizon_days=horizon_days)
            clf.fit(X_all.iloc[tr_i], y_all[tr_i], logisticregression__sample_weight=w_tr)
            pkf_p.extend(clf.predict_proba(X_all.iloc[te_i])[:, 1].tolist())
            pkf_y.extend(y_all[te_i].tolist())
        if len(pkf_y) >= 30:
            purged_brier = round(float(np.mean((np.asarray(pkf_p) - np.asarray(pkf_y)) ** 2)), 4)
    except Exception:
        purged_brier = None

    # 3. Refit full historical models strictly using in-fold pipeline for live inference
    latest = feats[usable_cols].iloc[[-1]].ffill()
    w_full = compute_sample_weights(len(X_all), horizon_days=horizon_days, recency_halflife=600)
    prior_full = float(y_all.mean())

    fitted_full: dict[str, Any] = {}
    live_probs: dict[str, float] = {}
    if len(np.unique(y_all)) >= 2:
        for name, est in candidates.items():
            clf = clone(est)
            last_step = clf.steps[-1][0]
            clf.fit(X_all, y_all, **{f"{last_step}__sample_weight": w_full})
            fitted_full[name] = clf
            p_raw = float(clf.predict_proba(latest)[0, 1])
            live_probs[name] = float(np.clip(0.5 * prior_full + 0.5 * p_raw, 0.02, 0.98))
        live_probs["Ensemble_Blend"] = 0.5 * live_probs["Logistic_L2"] + 0.5 * live_probs["RandomForest_Shallow"]
    else:
        live_probs[best_name] = float(y_all.mean())

    p_live = float(live_probs.get(best_name, float(y_all.mean())))

    # Extract standardized linear coefficients for interpretability
    coef_list: list[dict[str, Any]] = []
    if "Logistic_L2" in fitted_full:
        lr_step = fitted_full["Logistic_L2"].named_steps["logisticregression"]
        coefs = lr_step.coef_[0]
        coef_list = [
            {"feature": f, "coef": round(float(c), 4)}
            for f, c in sorted(zip(usable_cols, coefs), key=lambda kv: abs(kv[1]), reverse=True)
        ]

    # Walk-forward OOS series for charting/backtest
    oos_series = {
        "dates": oof_dates,
        "probs": [round(float(v), 4) for v in oof_preds.get(best_name, [])],
        "y": [int(v) for v in oof_y],
    }

    best_row = next((r for r in tournament if r["model"] == best_name), {})
    return {
        "status": "ok",
        "target": target_name,
        "selected_model": best_name,
        "train_rows": int(len(data)),
        "test_rows": int(len(y_oos)),
        "purged_rows": int(purge_gap),
        "purged_cv_brier": purged_brier,
        "features_used": usable_cols,
        "features_dropped": [c for c in MODEL_FEATURES if c not in usable_cols],
        "train_base_rate": round(float(y_all.mean()), 3),
        "p_live": round(p_live, 3),
        "brier": best_row.get("brier"),
        "bss_vs_clim": best_row.get("bss_vs_clim"),
        "base_rate_brier": round(float(brier_clim), 4) if np.isfinite(brier_clim) else None,
        "constant_brier": round(float(brier_const), 4) if np.isfinite(brier_const) else None,
        "brier_uncertainty": decomp["uncertainty"],
        "brier_reliability": decomp["reliability"],
        "brier_resolution": decomp["resolution"],
        "calibration_bins": decomp["bins"],
        "accuracy": best_row.get("accuracy"),
        "roc_auc": best_row.get("roc_auc"),
        "majority_baseline_acc": round(float(max(y_oos.mean(), 1.0 - y_oos.mean())), 3) if len(y_oos) else None,
        "test_base_rate_up": round(float(y_oos.mean()), 3) if len(y_oos) else None,
        "dm_stat": best_row.get("dm_stat"),
        "dm_p": best_row.get("dm_p"),
        "pt_stat": best_row.get("pt_stat"),
        "pt_p": best_row.get("pt_p"),
        "skill": _skill_label(best_brier, brier_clim, len(y_oos)) if np.isfinite(brier_clim) else "too_early",
        "skill_vs_coinflip": _skill_label(best_brier, brier_const, len(y_oos)) if np.isfinite(brier_const) else "too_early",
        "tournament": tournament,
        "coefficients": coef_list[:12],
        "oos_series": oos_series,
    }


def train_direction_model(hmm_p_stress_series: pd.Series | None = None) -> dict[str, Any]:
    market = storage.read_table("market_prices")
    fred = storage.read_table("fred_daily")
    sec = storage.read_table("sec_fundamentals")
    narrative = storage.read_table("narrative_daily")
    if market is None or market.empty:
        return {"status": "no_data"}

    closes = market_closes(market)
    idx = _ai_index(closes)
    spy_idx = closes["SPY"] if "SPY" in closes.columns else None
    feats = build_feature_frame(market, fred, sec=sec, narrative=narrative).dropna(how="all")
    feats = feats.dropna(subset=["ai_mom_60d"])
    if feats.empty:
        return {"status": "no_data"}

    # Strictly causal expanding-window OOS HMM regime stress probability
    if hmm_p_stress_series is None:
        try:
            rets_ai = closes[[c for c in config.AI_COMPLEX if c in closes.columns]].mean(axis=1).pct_change(fill_method=None).dropna()
            hmm_p_stress_series = regime_module.expanding_causal_p_stress(rets_ai, min_train=180, refit_stride=21)
        except Exception:
            hmm_p_stress_series = None

    if hmm_p_stress_series is not None:
        feats["p_stress"] = hmm_p_stress_series.reindex(feats.index).ffill(limit=5)

    x_cols = [c for c in MODEL_FEATURES if c in feats.columns]
    res_5d = _evaluate_horizon_target(feats, idx, x_cols, horizon_days=5, target_name="AI_complex_dir_5d")
    if res_5d.get("status") != "ok":
        return res_5d

    res_21d = _evaluate_horizon_target(feats, idx, x_cols, horizon_days=21, target_name="AI_complex_dir_21d")
    res_tail21 = _evaluate_horizon_target(
        feats, idx, x_cols, horizon_days=21, target_name="AI_complex_tail_21d", is_tail_risk=True, tail_threshold=-0.05
    )
    res_excess21 = (
        _evaluate_horizon_target(
            feats, idx, x_cols, horizon_days=21, target_name="AI_complex_excess_21d", bench_idx=spy_idx
        )
        if spy_idx is not None
        else {"status": "no_benchmark"}
    )

    # Top-level summary fields preserve clean compatibility with existing templates & tests
    result: dict[str, Any] = {
        "status": "ok",
        "asof": str(feats.index[-1].date()),
        "trained_to": str(feats.index[-1].date()),
        "train_rows": res_5d["train_rows"],
        "test_rows": res_5d["test_rows"],
        "purged_rows": res_5d["purged_rows"],
        "purged_cv_brier": res_5d["purged_cv_brier"],
        "features_used": res_5d["features_used"],
        "features_dropped": res_5d["features_dropped"],
        "train_base_rate": res_5d["train_base_rate"],
        "selected_model_5d": res_5d["selected_model"],
        "p_ai_up_5d": res_5d["p_live"],
        "brier": res_5d["brier"],
        "bss_vs_clim": res_5d["bss_vs_clim"],
        "base_rate_brier": res_5d["base_rate_brier"],
        "constant_brier": res_5d["constant_brier"],
        "brier_uncertainty": res_5d["brier_uncertainty"],
        "brier_reliability": res_5d["brier_reliability"],
        "brier_resolution": res_5d["brier_resolution"],
        "calibration_bins": res_5d["calibration_bins"],
        "accuracy": res_5d["accuracy"],
        "roc_auc": res_5d["roc_auc"],
        "majority_baseline_acc": res_5d["majority_baseline_acc"],
        "test_base_rate_up": res_5d["test_base_rate_up"],
        "dm_stat": res_5d["dm_stat"],
        "dm_p": res_5d["dm_p"],
        "pt_stat": res_5d["pt_stat"],
        "pt_p": res_5d["pt_p"],
        "skill": res_5d["skill"],
        "skill_vs_coinflip": res_5d["skill_vs_coinflip"],
        "coefficients": res_5d["coefficients"],
        "tournament": [],
        "horizons": {
            "dir_5d": res_5d,
        },
    }

    combined_tournament = list(res_5d.get("tournament", []))
    if res_21d.get("status") == "ok":
        result["p_ai_up_21d"] = res_21d["p_live"]
        result["horizons"]["dir_21d"] = res_21d
        combined_tournament.extend(res_21d.get("tournament", []))
    if res_tail21.get("status") == "ok":
        result["p_tail_down_5pct_21d"] = res_tail21["p_live"]
        result["horizons"]["tail_21d"] = res_tail21
        combined_tournament.extend(res_tail21.get("tournament", []))
    if res_excess21.get("status") == "ok":
        result["p_ai_beat_spy_21d"] = res_excess21["p_live"]
        result["horizons"]["excess_21d"] = res_excess21
        combined_tournament.extend(res_excess21.get("tournament", []))

    result["tournament"] = combined_tournament
    return result


def direction_predictions(proxy: dict[str, Any]) -> list[dict[str, Any]]:
    ok = proxy.get("status") == "ok"
    p5 = proxy.get("p_ai_up_5d") if ok else None
    p21 = proxy.get("p_ai_up_21d") if ok else None
    ptail21 = proxy.get("p_tail_down_5pct_21d") if ok else None
    pexcess21 = proxy.get("p_ai_beat_spy_21d") if ok else None
    base5 = proxy.get("train_base_rate", 0.58)
    asof = proxy.get("asof") if ok else None

    preds: list[dict[str, Any]] = [
        {
            "target": "AI_complex_dir_5d",
            "horizon_days": 5,
            "horizon_unit": "trading_days",
            "asof": asof,
            "p_model": p5,
            "p_constant": 0.5,
            "p_base_rate": base5,
            "note": f"walk-forward calibrated {proxy.get('selected_model_5d', 'ensemble')}; purged CV",
        }
    ]

    if p21 is not None:
        preds.append(
            {
                "target": "AI_complex_dir_21d",
                "horizon_days": 21,
                "horizon_unit": "trading_days",
                "asof": asof,
                "p_model": p21,
                "p_constant": 0.5,
                "note": "21-trading-day walk-forward calibrated direction forecast (~1 month)",
            }
        )

    if ptail21 is not None:
        preds.append(
            {
                "target": "AI_complex_tail_21d",
                "horizon_days": 21,
                "horizon_unit": "trading_days",
                "asof": asof,
                "p_model": ptail21,
                "p_constant": 0.15,
                "note": "21-trading-day tail risk hazard: P(return <= -5%)",
            }
        )

    if pexcess21 is not None:
        preds.append(
            {
                "target": "AI_complex_excess_21d",
                "horizon_days": 21,
                "horizon_unit": "trading_days",
                "asof": asof,
                "p_model": pexcess21,
                "p_constant": 0.5,
                "note": "21-trading-day relative alpha: P(AI complex beats SPY)",
            }
        )

    return preds


def append_run_to_ledger(
    snap: dict[str, Any],
    regime: tuple[str, str],
    proxy: dict[str, Any],
    preds: list[dict[str, Any]],
) -> bool:
    from .storage import append_ledger, features_hash

    # Omit heavy nested tournament/oos_series arrays when persisting daily JSONL ledger compactly
    compact_proxy = {
        k: v
        for k, v in proxy.items()
        if k not in ("status", "tournament", "horizons", "calibration_bins", "coefficients")
    }
    now_utc = pd.Timestamp.now("UTC")
    record = {
        "ts": now_utc.isoformat(timespec="seconds"),
        "run_date": now_utc.strftime(config.RUN_DATE_FMT),
        "model_version": config.MODEL_VERSION,
        "features_hash": features_hash({k: v for k, v in snap.items()}),
        "regime": regime[0],
        "temperature": snap.get("temperature"),
        "proxy_direction_model": compact_proxy,
        "predictions": preds,
        "features_snapshot": snap,
    }
    return append_ledger(record, dedupe_same_day=True)


def evaluate_ledger() -> pd.DataFrame:
    if not config.LEDGER_PATH.exists():
        return pd.DataFrame()
    records = []
    with open(config.LEDGER_PATH, encoding="utf-8") as fh:
        for line in fh:
            try:
                records.append(json.loads(line))
            except Exception:
                continue
    if not records:
        return pd.DataFrame()

    market = storage.read_table("market_prices")
    if market is None or market.empty:
        return pd.DataFrame()
    closes = market_closes(market)
    idx = _ai_index(closes).dropna()
    spy = closes["SPY"].dropna() if "SPY" in closes.columns else None
    dates = list(idx.index)
    date_to_idx = {d: i for i, d in enumerate(dates)}

    rows = []
    for rec in records:
        run_d = pd.Timestamp(rec["run_date"])
        for pred in rec.get("predictions", []):
            ref_str = pred.get("asof") or rec["run_date"]
            ref_d = pd.Timestamp(ref_str)
            valid_dates = [d for d in dates if d <= ref_d]
            if not valid_dates:
                continue
            base_d = valid_dates[-1]
            base_pos = date_to_idx[base_d]

            h = int(pred.get("horizon_days", HORIZON_DAYS))
            unit = pred.get("horizon_unit", "calendar_days")
            target = pred.get("target", "AI_complex_dir_5d")
            outcome = None

            if "trading" in str(unit):
                target_pos = base_pos + h
                if target_pos < len(dates):
                    target_d = dates[target_pos]
                    ret = float(idx.iloc[target_pos] / idx.iloc[base_pos] - 1.0)
                    if "tail" in target:
                        outcome = 1.0 if ret <= -0.05 else 0.0
                    elif "excess" in target and spy is not None and target_d in spy.index and base_d in spy.index:
                        spy_ret = float(spy.loc[target_d] / spy.loc[base_d] - 1.0)
                        outcome = 1.0 if (ret - spy_ret) > 0.0 else 0.0
                    else:
                        outcome = 1.0 if ret > 0.0 else 0.0
            else:
                due = run_d + pd.Timedelta(days=h)
                future_dates = [d for d in dates if d >= due]
                if future_dates:
                    target_d = future_dates[0]
                    ret = float(idx.loc[target_d] / idx.loc[base_d] - 1.0)
                    if "tail" in target:
                        outcome = 1.0 if ret <= -0.05 else 0.0
                    else:
                        outcome = 1.0 if ret > 0.0 else 0.0

            if outcome is not None:
                rows.append({
                    "run_date": rec["run_date"],
                    "target": target,
                    "p_model": pred.get("p_model"),
                    "p_constant": pred.get("p_constant", 0.5),
                    "outcome": outcome,
                })

    if not rows:
        return pd.DataFrame()
    ledger_df = pd.DataFrame(rows)
    # Deduplicate same-day re-runs keeping latest prediction per (run_date, target)
    ledger_df = ledger_df.drop_duplicates(subset=["run_date", "target"], keep="last")
    scored = ledger_df.dropna(subset=["outcome"])
    if scored.empty:
        return pd.DataFrame()

    summary = []
    for target, grp in scored.groupby("target"):
        const_brier = float(((grp["p_constant"].astype(float) - grp["outcome"]) ** 2).mean())
        for model_col, name in [("p_model", "p_model"), ("p_constant", "p_constant")]:
            valid = grp.dropna(subset=[model_col]).copy()
            if valid.empty:
                continue
            p_vals = valid[model_col].astype(float).to_numpy()
            y_vals = valid["outcome"].astype(float).to_numpy()
            brier = float(np.mean((p_vals - y_vals) ** 2))
            bss = 1.0 - (brier / max(1e-12, const_brier))
            acc = float(((p_vals >= 0.5).astype(float) == y_vals).mean())
            summary.append({
                "target": target,
                "model": name,
                "n": int(len(valid)),
                "brier": round(brier, 4),
                "bss": round(bss, 4),
                "accuracy": round(acc, 3),
            })
    return pd.DataFrame(summary)
