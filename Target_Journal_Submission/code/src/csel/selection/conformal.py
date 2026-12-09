"""Selection rules: conformal selection (Jin & Candes, 2023), Benjamini-Hochberg, Gaussian plug-in Bayes-FDR, naive top rule.

Null hypothesis for candidate j:  H_j : Y_j <= c  (the line does NOT exceed the benchmark c).
A *margin* is  (c - mu_hat(x)) / s(x)  where s is a positive scale (1 = raw, sqrt(se2 + PEV) = PEV-normalised, ...).
Small margins = strong evidence that the candidate exceeds c.
"""
from __future__ import annotations

import numpy as np
from scipy.stats import norm


def bh_select(p: np.ndarray, alpha: float) -> np.ndarray:
    """Benjamini-Hochberg step-up. Returns a boolean mask of rejected (= selected) hypotheses."""
    m = len(p)
    sel = np.zeros(m, dtype=bool)
    if m == 0:
        return sel
    order = np.argsort(p, kind="stable")
    ok = np.where(p[order] <= alpha * np.arange(1, m + 1) / m)[0]
    if len(ok):
        sel[order[: ok.max() + 1]] = True
    return sel


def clipped_pvalues(null_cal_margin: np.ndarray, n_cal: int, test_margin: np.ndarray,
                    w_null: np.ndarray | None = None, w_cal_total: float | None = None,
                    w_test: np.ndarray | None = None) -> np.ndarray:
    """Conformal p-values with the *clipped* score of Jin & Candes (2023).

    Calibration points with y_i > c carry an (effectively infinite) score and never count; calibration nulls
    (y_i <= c) carry the margin computed at y = c.  Unweighted:  p_j = (1 + #{i null : V_i < Vhat_j}) / (n_cal + 1).
    Weighted (covariate-shift form, heuristic here): numerator/denominator use density-ratio weights.
    """
    if w_null is None:
        s = np.sort(null_cal_margin)
        cnt = np.searchsorted(s, test_margin, side="left")
        return (1.0 + cnt) / (n_cal + 1.0)
    order = np.argsort(null_cal_margin, kind="stable")
    sm = null_cal_margin[order]
    cw = np.concatenate([[0.0], np.cumsum(w_null[order])])
    idx = np.searchsorted(sm, test_margin, side="left")
    return (cw[idx] + w_test) / (w_cal_total + w_test)


def residual_pvalues(cal_scores: np.ndarray, test_margin: np.ndarray, w_cal: np.ndarray | None = None,
                     w_test: np.ndarray | None = None) -> np.ndarray:
    """Conformal p-values with the (normalised) *residual* score V = (y - mu)/s evaluated at y = c for candidates:
    p_j = (1 + #{i : V_i <= Vhat_j}) / (n + 1); valid because Y_j <= c implies V_j <= Vhat_j."""
    n = len(cal_scores)
    if w_cal is None:
        s = np.sort(cal_scores)
        return (1.0 + np.searchsorted(s, test_margin, side="right")) / (n + 1.0)
    order = np.argsort(cal_scores, kind="stable")
    sm = cal_scores[order]
    cw = np.concatenate([[0.0], np.cumsum(w_cal[order])])
    idx = np.searchsorted(sm, test_margin, side="right")
    return (cw[idx] + w_test) / (w_cal.sum() + w_test)


def bayes_fdr_select(mu: np.ndarray, sd: np.ndarray, c: float, alpha: float) -> np.ndarray:
    """Gaussian plug-in rule: posterior null probability pi_j = Phi((c - mu_j)/sd_j); select the largest set whose
    *average* pi_j <= alpha (direct posterior-probability FDR control; relies on the Gaussian model being correct)."""
    pi0 = norm.cdf((c - mu) / sd)
    order = np.argsort(pi0, kind="stable")
    run = np.cumsum(pi0[order]) / np.arange(1, len(pi0) + 1)
    ok = np.where(run <= alpha)[0]
    sel = np.zeros(len(mu), dtype=bool)
    if len(ok):
        sel[order[: ok.max() + 1]] = True
    return sel


def naive_select(mu: np.ndarray, c: float) -> np.ndarray:
    """Breeder default: advance every candidate whose predicted value exceeds the benchmark (no error control)."""
    return mu > c


def truncation_select(mu: np.ndarray, frac: float) -> np.ndarray:
    """Breeder's truncation selection: advance the top ``frac`` of candidates by predicted value
    (selection intensity matched to the benchmark quantile, frac = 1 - q). No error control."""
    k = int(round(frac * len(mu)))
    sel = np.zeros(len(mu), dtype=bool)
    if k > 0:
        sel[np.argsort(-mu, kind="stable")[:k]] = True
    return sel
