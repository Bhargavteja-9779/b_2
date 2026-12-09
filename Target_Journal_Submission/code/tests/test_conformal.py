import numpy as np
from scipy.stats import false_discovery_control
from csel.selection.conformal import (bayes_fdr_select, bh_select, clipped_pvalues, naive_select, residual_pvalues)


def test_bh_matches_scipy():
    rng = np.random.default_rng(1)
    for _ in range(50):
        p = np.r_[rng.uniform(0, 0.01, 10), rng.uniform(0, 1, 40)]
        sel = bh_select(p, 0.1)
        ref = false_discovery_control(p, method="bh") <= 0.1
        assert np.array_equal(sel, ref)


def _simulate(rng, n_cal=300, m=60, noise=1.0, sd_scale=None):
    """Exchangeable calibration/test lines from the same heteroscedastic model."""
    N = n_cal + m
    x = rng.normal(size=N)
    s = np.exp(0.5 * x) if sd_scale else np.ones(N)
    mu = 1.2 * x
    y = mu + noise * s * rng.normal(size=N)
    return mu[:n_cal], y[:n_cal], s[:n_cal], mu[n_cal:], y[n_cal:], s[n_cal:]


def test_clipped_and_residual_selection_control_fdr_under_exchangeability():
    rng = np.random.default_rng(7)
    alpha, c, reps = 0.2, 1.0, 1500
    fd = {"clip": [], "res": [], "clip_norm": [], "naive": []}
    for _ in range(reps):
        mu_c, y_c, s_c, mu_t, y_t, s_t = _simulate(rng, sd_scale=True)
        truth = y_t > c
        for name, (sc, st) in {"clip": (np.ones_like(s_c), np.ones_like(s_t)), "clip_norm": (s_c, s_t)}.items():
            nm = ((c - mu_c) / sc)[y_c <= c]
            p = clipped_pvalues(nm, len(y_c), (c - mu_t) / st)
            sel = bh_select(p, alpha)
            fd[name].append(((sel & ~truth).sum() / max(1, sel.sum())))
        p = residual_pvalues((y_c - mu_c) / s_c, (c - mu_t) / s_t)
        sel = bh_select(p, alpha)
        fd["res"].append(((sel & ~truth).sum() / max(1, sel.sum())))
        sel = naive_select(mu_t, c)
        fd["naive"].append(((sel & ~truth).sum() / max(1, sel.sum())))
    se = lambda v: np.std(v) / np.sqrt(len(v))
    for k in ("clip", "res", "clip_norm"):
        assert np.mean(fd[k]) <= alpha + 3 * se(fd[k]), (k, np.mean(fd[k]))
    assert np.mean(fd["naive"]) > alpha            # un-controlled rule exceeds the level in this design


def test_weighted_with_unit_weights_equals_unweighted():
    rng = np.random.default_rng(3)
    nm = rng.normal(size=80)
    mt = rng.normal(size=25) - 0.5
    p0 = clipped_pvalues(nm, 120, mt)
    pw = clipped_pvalues(nm, 120, mt, w_null=np.ones(80), w_cal_total=120.0, w_test=np.ones(25))
    assert np.allclose(p0, pw)
    rs = rng.normal(size=100)
    assert np.allclose(residual_pvalues(rs, mt), residual_pvalues(rs, mt, w_cal=np.ones(100), w_test=np.ones(25)))


def test_pvalues_monotone_and_in_unit_interval():
    rng = np.random.default_rng(5)
    nm = np.sort(rng.normal(size=50))
    mt = np.sort(rng.normal(size=30) - 1)
    p = clipped_pvalues(nm, 70, mt)
    assert np.all(np.diff(p) >= 0) and p.min() > 0 and p.max() <= 1


def test_bayes_fdr_is_nested_in_alpha():
    mu = np.linspace(-1, 3, 40)
    a = bayes_fdr_select(mu, np.ones(40), 1.0, 0.05).sum()
    b = bayes_fdr_select(mu, np.ones(40), 1.0, 0.3).sum()
    assert a <= b
