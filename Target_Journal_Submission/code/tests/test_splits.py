import numpy as np
from csel.preprocessing.splits import make_split
from csel.preprocessing import genotype as gt


def _dup(n=200, n_dup=20, seed=0):
    rng = np.random.default_rng(seed)
    lab = np.arange(n)
    lab[rng.choice(n, n_dup, replace=False)] = rng.integers(0, 5, n_dup)   # force clones into 5 groups
    _, lab = np.unique(lab, return_inverse=True)
    return lab


def test_random_split_disjoint_and_clones_not_straddling():
    dup = _dup()
    for s in range(20):
        sp = make_split(200, dup, "random", None, None, np.random.default_rng(s), 0.25, 0.35, 60)
        a, b, c = set(sp.train), set(sp.cal), set(sp.test)
        assert not (a & b) and not (a & c) and not (b & c)
        pool_groups = set(dup[sp.train]) | set(dup[sp.cal])
        assert not (pool_groups & set(dup[sp.test]))
        assert len(sp.test) <= 60


def test_group_split_holds_out_group_and_drops_clones():
    n = 200
    labels = np.array([str(i % 4) for i in range(n)])
    dup = np.arange(n)
    dup[5] = dup[6]                                   # lines 5 (group '1') and 6 (group '2') are clones
    sp = make_split(n, dup, "cluster", labels, "1", np.random.default_rng(0), 0.25, 0.35, 60)
    assert set(labels[sp.test]) == {"1"}
    assert not (set(sp.train) | set(sp.cal)) & set(np.where(labels == "1")[0])
    if 5 in sp.test:
        assert 6 not in set(sp.train) | set(sp.cal)


def test_genotype_harmonisation_and_imputation():
    M = np.array([[-2, 0, 0], [0, 2, np.nan], [2, 2, 2], [np.nan, 0, 2]], dtype=np.float32)
    H = gt.harmonize_dosage(M)
    assert np.nanmin(H) == 0 and np.nanmax(H) == 2
    I = gt.impute(H)
    assert not np.isnan(I).any()


def test_duplicate_groups_detect_clones():
    rng = np.random.default_rng(0)
    M = rng.binomial(2, 0.5, size=(30, 500)).astype(np.float32)
    M[7] = M[3]
    G = gt.grm(M)
    lab = gt.duplicate_groups(G, 0.98)
    assert lab[3] == lab[7] and len(np.unique(lab)) == 29
