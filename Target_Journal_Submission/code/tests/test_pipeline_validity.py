"""End-to-end validity check of run_task on a simulated structured panel (truth known).
Under exchangeable ('random') splits every conformal rule must keep mean FDP <= alpha (+3 SE)."""
import numpy as np
import pandas as pd
import pytest

from csel.config import load_config
from csel.preprocessing import genotype as gt
from csel.training import runner
from csel.training.context import Context


def _synthetic_ctx(n=700, p=1500, seed=11):
    rng = np.random.default_rng(seed)
    sub = rng.integers(0, 3, n)
    freq = np.clip(rng.beta(2, 2, size=(3, p)), 0.05, 0.95)
    M = rng.binomial(2, freq[sub]).astype(np.float32)
    beta = rng.normal(0, 1, p)
    Z = M - M.mean(0)
    g = Z @ beta
    g = (g - g.mean()) / g.std() * np.sqrt(0.5)
    y = g + rng.normal(0, np.sqrt(0.5), n)
    G = gt.grm(M)
    pcs = gt.top_pcs(G, 10)
    dup = gt.duplicate_groups(G, 0.98)
    cl = gt.cluster_groups(pcs, 3, 1).astype(str)
    return Context("synthetic", "sim", np.array([f"L{i}" for i in range(n)]), G.astype(np.float32), pcs, dup, M[:, ::3],
                   pd.DataFrame({"t1": y}), {"cluster": cl}, {}), cl


@pytest.mark.slow
def test_random_split_fdr_is_controlled_end_to_end():
    cfg = load_config("config/quick.yaml")
    cfg["models"]["use"] = ["gblup"]
    cfg["selection"]["tc_budgets"] = []
    ctx, _ = _synthetic_ctx()
    runner._CTX["synthetic"] = ctx
    rows = []
    for r in range(120):
        res = runner.run_task(cfg, "synthetic", "t1", "random", "random", r)
        rows += res["rows"]
    df = pd.DataFrame(rows)
    sub = df[(df.alpha == 0.2) & (df.q == 0.8) & (df.method.isin(["cs_clip_raw", "cs_clip_pev", "cs_res_raw", "cs_res_pev", "cs_clip_learned"]))]
    g = sub.groupby("method").fdp
    for meth, v in g:
        mean, se = v.mean(), v.std() / np.sqrt(len(v))
        assert mean <= 0.2 + 3 * se, (meth, mean, se)
    trunc = df[(df.method == "truncation") & (df.q == 0.8)]
    assert (trunc.n_sel == round(0.2 * 60)).all()          # truncation advances exactly the top 20 % of candidates
    assert sub[sub.method == "cs_clip_raw"].n_sel.mean() > 0.3   # conformal rule is not vacuous in this strong-signal panel
