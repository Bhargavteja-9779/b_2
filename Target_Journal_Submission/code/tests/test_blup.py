import numpy as np
from csel.models.blup import KernelBLUP


def _data(n=40, p=60, seed=0, gscale=1.5):
    rng = np.random.default_rng(seed)
    M = rng.binomial(2, 0.4, size=(n + 10, p)).astype(float)
    Z = M - M.mean(0)
    G = Z @ Z.T
    G /= np.mean(np.diag(G))
    beta = rng.normal(0, 1, p) / np.sqrt(p)
    g = Z @ beta * gscale
    y = 3.0 + g + rng.normal(0, 0.8, n + 10)
    return G, y


def _reml_direct(K, y, logd):
    n = len(y)
    d = np.exp(logd)
    V = K + d * np.eye(n)
    Vi = np.linalg.inv(V)
    one = np.ones(n)
    sa = one @ Vi @ one
    mu = one @ Vi @ y / sa
    r = y - mu
    sg2 = r @ Vi @ r / (n - 1)
    return 0.5 * ((n - 1) * np.log(sg2) + np.linalg.slogdet(V)[1] + np.log(sa))


def test_reml_optimum_matches_direct_likelihood():
    G, y = _data(n=110, p=400, seed=3, gscale=1.5)
    tr = np.arange(110)
    m = KernelBLUP().fit(G[np.ix_(tr, tr)], y[tr])
    grid = np.linspace(-6, 6, 241)
    best = grid[np.argmin([_reml_direct(G[np.ix_(tr, tr)], y[tr], g) for g in grid])]
    assert -5.9 < best < 5.9, 'optimum must be interior for this test to be meaningful'
    assert abs(np.log(m.delta) - best) < 0.05


def test_blup_and_pev_match_dense_formulas():
    G, y = _data()
    tr, te = np.arange(40), np.arange(40, 50)
    m = KernelBLUP().fit(G[np.ix_(tr, tr)], y[tr])
    K, Kst = G[np.ix_(tr, tr)], G[np.ix_(te, tr)]
    Vi = np.linalg.inv(K + m.delta * np.eye(40))
    pred = m.mu + Kst @ Vi @ (y[tr] - m.mu)
    assert np.allclose(pred, m.predict(Kst), atol=1e-8)
    pev = m.sg2 * (np.diag(G[np.ix_(te, te)]) - np.einsum("ij,jk,ik->i", Kst, Vi, Kst))
    assert np.allclose(pev, m.pev(Kst, np.diag(G[np.ix_(te, te)])), atol=1e-8)
    assert np.all(m.pev(Kst, np.diag(G[np.ix_(te, te)])) > 0)
    rel = m.reliability(pev, np.diag(G[np.ix_(te, te)]))
    assert np.all((rel >= 0) & (rel <= 1))


def test_loo_residuals_equal_explicit_refit_with_fixed_mu_and_delta():
    G, y = _data()
    tr = np.arange(40)
    K = G[np.ix_(tr, tr)]
    m = KernelBLUP().fit(K, y[tr])
    loo = m.loo_residuals(y[tr])
    for i in (0, 7, 23):
        keep = np.delete(tr, i)
        Kk = G[np.ix_(keep, keep)]
        a = np.linalg.solve(Kk + m.delta * np.eye(39), y[keep] - m.mu)
        pred_i = m.mu + G[i, keep] @ a
        assert abs((y[i] - pred_i) - loo[i]) < 1e-8


def test_pev_grows_for_unrelated_candidates():
    G, y = _data()
    tr = np.arange(40)
    m = KernelBLUP().fit(G[np.ix_(tr, tr)], y[tr])
    near = G[np.ix_([41], tr)]
    far = near * 0.0                                   # a candidate unrelated to every training line
    assert m.pev(far, np.array([1.0]))[0] > m.pev(near, np.array([1.0]))[0] * 0.999
