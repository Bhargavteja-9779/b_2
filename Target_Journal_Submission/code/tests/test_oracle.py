import numpy as np
import pandas as pd

from csel.statistics.analysis import oracle_ceiling


def _cands(order_above_lists, scheme="random"):
    rows = []
    for rep, ab in enumerate(order_above_lists):
        for i, a in enumerate(ab):  # candidates are listed in decreasing mu
            rows.append(dict(panel="p", trait="t", scheme=scheme, group="" if scheme == "random" else 0, rep=rep, model="gblup",
                             mu=100.0 - i, above=bool(a)))
    return pd.DataFrame(rows)


def test_strict_oracle_takes_longest_prefix_with_fdp_below_alpha():
    # ranked truth: T T F T F F ...  prefix FDPs: 0, 0, 1/3, 1/4, 2/5 -> alpha 0.3 keeps k=4 (FDP 0.25), power 3/3
    c = _cands([[1, 1, 0, 1, 0, 0, 0, 0, 0, 0]])
    r = {x["kind"].split(" ")[0]: x for x in oracle_ceiling(c, 0.3)}
    o = next(x for x in oracle_ceiling(c, 0.3) if x["kind"].startswith("per-replicate"))
    assert o["mean_k"] == 4 and abs(o["power"] - 1.0) < 1e-12 and abs(o["fdr"] - 0.25) < 1e-12


def test_fixed_list_fdr_and_empty_when_top_is_false():
    c = _cands([[0, 1, 1, 1, 1, 0, 0, 0, 0, 0]])
    out = oracle_ceiling(c, 0.2)
    top1 = next(x for x in out if x["kind"] == "fixed top-1 list")
    assert top1["fdr"] == 1.0 and top1["power"] == 0.0
    o = next(x for x in out if x["kind"].startswith("per-replicate"))
    assert o["mean_k"] == 0 or o["fdr"] <= 0.2  # strict oracle never violates alpha in its own replicate


def test_average_oracle_respects_mean_fdp():
    rng = np.random.default_rng(1)
    reps = [list((rng.random(20) < np.linspace(0.8, 0.1, 20)).astype(int)) for _ in range(200)]
    out = oracle_ceiling(_cands(reps), 0.2)
    avg = next(x for x in out if x["kind"].startswith("average-FDR"))
    strict = next(x for x in out if x["kind"].startswith("per-replicate"))
    assert avg["fdr"] <= 0.2 + 1e-9 and avg["power"] >= strict["power"] - 1e-9
