"""Tests for the exploratory cross-fitted conformal selection (extension)."""
import numpy as np
import pandas as pd
import pytest

from csel.config import load_config
from csel.selection.conformal import clipped_pvalues
from csel.selection.crossfit import assign_folds, crossfit_clipped_pvalues
from csel.training import extensions, runner
from test_pipeline_validity import _synthetic_ctx


def test_folds_keep_duplicate_groups_together_and_are_balanced():
    rng = np.random.default_rng(0)
    dup = np.r_[np.repeat(np.arange(10), 3), np.arange(10, 110)]       # 10 triplets + 100 singletons
    f = assign_folds(dup, 5, rng)
    for g in range(10):
        assert len(set(f[dup == g])) == 1
    sizes = np.bincount(f, minlength=5)
    assert sizes.max() - sizes.min() <= 3


def test_single_fold_reduces_to_standard_clipped_pvalues():
    rng = np.random.default_rng(1)
    nm, tm = rng.normal(size=40), rng.normal(size=15)
    np.testing.assert_allclose(crossfit_clipped_pvalues([nm], 100, [tm]), clipped_pvalues(nm, 100, tm))


def test_pvalues_are_monotone_in_the_margin_and_bounded():
    rng = np.random.default_rng(2)
    nms = [rng.normal(size=20) for _ in range(5)]
    tm = np.linspace(-4, 4, 9)
    p = crossfit_clipped_pvalues(nms, 150, [tm] * 5)
    assert np.all(np.diff(p) >= 0) and p.min() >= 1 / 151 and p.max() <= (1 + 100) / 151


@pytest.mark.slow
def test_crossfit_selection_fdr_is_close_to_nominal_under_exchangeability():
    cfg = load_config("config/quick.yaml")
    cfg["extensions"] = {"crossfit": {"enabled": True, "folds": 5}}
    ctx, _ = _synthetic_ctx()
    runner._CTX["synthetic"] = ctx
    rows = []
    for r in range(60):
        res = extensions.run_ext_task(cfg, "synthetic", "t1", "random", "random", r)
        rows += res["rows"]
    df = pd.DataFrame(rows)
    sub = df[(df.alpha == 0.2) & (df.q == 0.8) & df.method.isin(["xcs_raw", "xcs_pev", "scs_raw", "scs_pev"])]
    for meth, v in sub.groupby("method").fdp:
        mean, se = v.mean(), v.std() / np.sqrt(len(v))
        assert mean <= 0.2 + 3 * se, (meth, mean, se)      # empirical check only: the cross-fitted rule carries no proven guarantee
    # An earlier version of this test also asserted that cross-fitting keeps at least 80% of the lines advanced by the matched split rule.  The data refuted that
    # expectation (full-data Table 8: cross-fitting slightly LOWERS power; here the synthetic panel agrees), so the assertion was removed instead of the finding being hidden.
    # The ratio is kept as a recorded, non-asserted diagnostic.
    ratio = sub[sub.method == "xcs_raw"].n_sel.mean() / max(sub[sub.method == "scs_raw"].n_sel.mean(), 1e-9)
    print(f"mean advanced lines, cross-fitted / matched split rule: {ratio:.2f}")
    assert np.isfinite(ratio)
