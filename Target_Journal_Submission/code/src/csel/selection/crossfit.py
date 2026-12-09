"""Cross-fitted ("CV+"-style) conformal selection -- EXPLORATORY extension (not pre-registered; no finite-sample FDR guarantee is claimed).

Rationale: with a single calibration split, only ~35 % of the labelled pool calibrates the p-values, so the smallest attainable
p-value is 1/(n_cal + 1) and Benjamini-Hochberg cannot reject when m / (alpha * (n_cal + 1)) > 1.  Cross-fitting lets every labelled line
serve once as a calibration point (scored by a model that did not see it) while the model of each fold is trained on the other K-1 folds.
"""
from __future__ import annotations

import numpy as np


def assign_folds(dup: np.ndarray, K: int, rng: np.random.Generator) -> np.ndarray:
    """Fold index per line; duplicate-genotype groups never straddle folds; folds are balanced greedily by size."""
    groups = np.unique(dup)
    rng.shuffle(groups)
    size = {g: int((dup == g).sum()) for g in groups}
    load = np.zeros(K)
    fold_of = {}
    for g in sorted(groups, key=lambda g: -size[g]):       # largest groups first, into the lightest fold
        k = int(np.argmin(load))
        fold_of[g] = k
        load[k] += size[g]
    return np.array([fold_of[g] for g in dup])


def crossfit_clipped_pvalues(null_margins: list[np.ndarray], n_total: int, test_margins: list[np.ndarray]) -> np.ndarray:
    """p_j = (1 + sum_k #{i in fold k, y_i <= c : V_i^(k) < Vhat_j^(k)}) / (n_total + 1).

    ``null_margins[k]``: clipped margins (c - mu_k(x_i)) / s_k(x_i) of the NULL points of fold k scored by the model trained without fold k;
    ``test_margins[k]``: the same margin of every candidate under that fold's model; ``n_total`` = all labelled calibration points."""
    cnt = np.zeros(len(test_margins[0]))
    for nm, tm in zip(null_margins, test_margins):
        cnt += np.searchsorted(np.sort(nm), tm, side="left")
    return (1.0 + cnt) / (n_total + 1.0)
