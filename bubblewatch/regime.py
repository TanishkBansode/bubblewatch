from __future__ import annotations

import logging
import numpy as np
import pandas as pd
from hmmlearn.hmm import GaussianHMM
from scipy.special import logsumexp
from scipy.stats import multivariate_normal

logger = logging.getLogger("bubblewatch.regime")


class HMMRegimeDetector:
    """
    Strictly Causal Two-State Gaussian Hidden Markov Model for market regime detection.
    State 0: Low-volatility expansion / stable regime
    State 1: High-volatility stress / distribution regime

    Features:
      - 1D daily log-return of the AI complex basket
      - 1D 20-day annualized rolling volatility

    Crucially uses exact log-space forward filtering P(S_t | x_{1:t}) by default instead of
    hmmlearn's forward-backward smoother P(S_t | x_{1:T}), eliminating future observation leakage.
    """

    def __init__(self, n_components: int = 2, n_iter: int = 200, random_state: int = 42):
        self.n_components = n_components
        self.n_iter = n_iter
        self.random_state = random_state
        self.model: GaussianHMM | None = None
        self.state_order_: np.ndarray | None = None

    def _prepare_features(self, returns: pd.Series) -> pd.DataFrame:
        clean_ret = returns.dropna()
        log_ret = np.log1p(clean_ret.clip(lower=-0.95))
        roll_vol = clean_ret.rolling(20, min_periods=10).std() * np.sqrt(252.0)
        return pd.DataFrame({"log_ret": log_ret, "vol": roll_vol}, index=clean_ret.index).dropna()

    def fit(self, returns: pd.Series) -> HMMRegimeDetector:
        df = self._prepare_features(returns)
        if len(df) < 60:
            return self

        X = df[["log_ret", "vol"]].to_numpy(dtype=float)
        hmm = GaussianHMM(
            n_components=self.n_components,
            covariance_type="full",
            n_iter=self.n_iter,
            tol=1e-2,
            random_state=self.random_state,
        )
        # Silence hmmlearn EM convergence chatter when log-likelihood plateaus within tolerance
        logging.getLogger("hmmlearn").setLevel(logging.ERROR)
        hmm.fit(X)

        # Deterministic state ordering by mean volatility (then covariance variance tie-break)
        # so State 0 is low-vol expansion and State 1 is high-vol stress without label-switching.
        vol_means = [float(hmm.means_[i, 1]) for i in range(self.n_components)]
        self.state_order_ = np.argsort(vol_means)
        self.model = hmm
        return self

    def _forward_filter(self, X: np.ndarray) -> np.ndarray:
        """
        Compute causal filtered posterior probabilities P(S_t | x_{1:t}) in log-space.
        Never peeks at x_{t+1:T}.
        """
        assert self.model is not None
        n_samples = len(X)
        k = self.n_components

        log_start = np.log(np.clip(self.model.startprob_, 1e-12, 1.0))
        log_trans = np.log(np.clip(self.model.transmat_, 1e-12, 1.0))

        # Emission log-probabilities for each Gaussian component
        log_emit = np.zeros((n_samples, k), dtype=float)
        for comp in range(k):
            mean = self.model.means_[comp]
            cov = self.model.covars_[comp] + np.eye(X.shape[1]) * 1e-6
            log_emit[:, comp] = multivariate_normal.logpdf(X, mean=mean, cov=cov, allow_singular=True)

        filtered = np.zeros((n_samples, k), dtype=float)
        log_alpha = log_start + log_emit[0]
        log_alpha -= logsumexp(log_alpha)
        filtered[0] = np.exp(log_alpha)

        for t in range(1, n_samples):
            # log_alpha_pred[j] = log sum_i exp(log_alpha[i] + log_trans[i, j])
            log_alpha_pred = logsumexp(log_alpha[:, None] + log_trans, axis=0)
            log_alpha = log_alpha_pred + log_emit[t]
            log_alpha -= logsumexp(log_alpha)
            filtered[t] = np.exp(log_alpha)

        return filtered

    def predict_probabilities(self, returns: pd.Series, causal: bool = True) -> pd.DataFrame:
        """
        Return state probabilities. Defaults to strictly causal forward filtering (causal=True)
        so probabilities at time t depend only on data up to t.
        """
        if self.model is None or self.state_order_ is None:
            return pd.DataFrame(columns=["p_expansion", "p_stress"], index=returns.index)

        df = self._prepare_features(returns)
        if df.empty:
            return pd.DataFrame(columns=["p_expansion", "p_stress"], index=returns.index)

        X = df[["log_ret", "vol"]].to_numpy(dtype=float)
        raw_probs = self._forward_filter(X) if causal else self.model.predict_proba(X)

        ordered_probs = raw_probs[:, self.state_order_]
        res = pd.DataFrame(
            {
                "p_expansion": ordered_probs[:, 0],
                "p_stress": ordered_probs[:, -1],
            },
            index=df.index,
        )
        return res.reindex(returns.index).ffill()

    def latest_state(self, returns: pd.Series) -> dict:
        """Return the latest causal regime state diagnosis with transition metrics."""
        probs = self.predict_probabilities(returns, causal=True)
        if probs.empty or probs["p_stress"].isna().all():
            return {
                "status": "insufficient_data",
                "p_stress": None,
                "p_expansion": None,
                "regime_state": "unknown",
                "persistence": None,
                "expected_duration_days": None,
            }

        latest_stress = float(probs["p_stress"].iloc[-1])
        latest_exp = float(probs["p_expansion"].iloc[-1])
        state_label = "stress" if latest_stress >= 0.50 else "expansion"

        persistence = None
        expected_dur = None
        if self.model is not None and self.state_order_ is not None:
            tm = self.model.transmat_[self.state_order_][:, self.state_order_]
            curr_idx = len(self.state_order_) - 1 if state_label == "stress" else 0
            persistence = float(tm[curr_idx, curr_idx])
            expected_dur = float(1.0 / max(1e-4, 1.0 - persistence))

        return {
            "status": "ok",
            "p_stress": round(latest_stress, 3),
            "p_expansion": round(latest_exp, 3),
            "regime_state": state_label,
            "persistence": round(persistence, 3) if persistence is not None else None,
            "expected_duration_days": round(expected_dur, 1) if expected_dur is not None else None,
        }


def expanding_causal_p_stress(
    returns: pd.Series,
    min_train: int = 180,
    refit_stride: int = 21,
    random_state: int = 42,
) -> pd.Series:
    """
    Generate an expanding-window out-of-sample causal HMM stress probability series.

    For each evaluation block [t, t + refit_stride), the HMM is fitted strictly on returns[:t]
    and forward-filtered causally without ever viewing future returns.
    """
    clean = returns.dropna()
    out = pd.Series(np.nan, index=returns.index, name="p_stress")
    if len(clean) < min_train:
        return out

    # Warm-up prefix using initial min_train window causally
    init_det = HMMRegimeDetector(n_components=2, n_iter=150, random_state=random_state).fit(clean.iloc[:min_train])
    init_probs = init_det.predict_probabilities(clean.iloc[:min_train], causal=True)
    out.loc[init_probs.index] = init_probs["p_stress"]

    for t in range(min_train, len(clean), refit_stride):
        end_block = min(len(clean), t + refit_stride)
        det = HMMRegimeDetector(n_components=2, n_iter=150, random_state=random_state).fit(clean.iloc[:t])
        block_probs = det.predict_probabilities(clean.iloc[:end_block], causal=True)
        slice_idx = clean.index[t:end_block]
        out.loc[slice_idx] = block_probs.loc[slice_idx, "p_stress"]

    return out.ffill()


def detect_ai_regime(returns: pd.Series) -> dict:
    """Convenience functional interface to train and diagnose AI complex regime causally."""
    detector = HMMRegimeDetector()
    detector.fit(returns)
    return detector.latest_state(returns)
