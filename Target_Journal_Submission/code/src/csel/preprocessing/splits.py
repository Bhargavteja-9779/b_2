"""Leakage-aware split construction.

Roles per task: proper-training set T1 (model fitting + difficulty model), calibration set C, candidate set S.
Invariants (asserted in tests/test_splits.py):
  * T1, C, S are mutually disjoint;
  * lines in the same duplicate-genotype group never straddle S and the labelled pool;
  * for group-held-out schemes S is a subset of one group and the pool contains no line of that group;
  * the selection threshold c is computed from T1 labels only.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class Split:
    train: np.ndarray      # indices into the trait-specific line list
    cal: np.ndarray
    test: np.ndarray       # candidate set S (<= m_cap)
    scheme: str
    group: str


def _grouped_partition(idx: np.ndarray, dup: np.ndarray, frac: float, rng: np.random.Generator):
    """Randomly split ``idx`` into (A, B) with |B| ~ frac*|idx| keeping duplicate-genotype groups intact."""
    ugroups = np.unique(dup[idx])
    rng.shuffle(ugroups)
    target = int(round(frac * len(idx)))
    b_groups, count = set(), 0
    for g in ugroups:
        if count >= target:
            break
        b_groups.add(g)
        count += int((dup[idx] == g).sum())
    in_b = np.array([dup[i] in b_groups for i in idx])
    return idx[~in_b], idx[in_b]


def make_split(n: int, dup: np.ndarray, scheme: str, group_labels: np.ndarray | None, group: str | None,
               rng: np.random.Generator, test_frac: float, cal_frac: float, m_cap: int) -> Split:
    all_idx = np.arange(n)
    if scheme == "random":
        pool, test_all = _grouped_partition(all_idx, dup, test_frac, rng)
        gname = "random"
    else:
        assert group_labels is not None and group is not None
        test_all = np.where(group_labels == group)[0]
        pool = np.setdiff1d(all_idx, test_all)
        leaky = np.isin(dup[pool], np.unique(dup[test_all]))       # clones of test lines in the pool -> dropped
        pool = pool[~leaky]
        gname = str(group)
    test = rng.permutation(test_all)[:m_cap]
    train, cal = _grouped_partition(pool, dup, cal_frac, rng)
    return Split(train=np.sort(train), cal=np.sort(cal), test=np.sort(test), scheme=scheme, group=gname)


def eligible_groups(labels: np.ndarray, min_size: int) -> list[str]:
    u, c = np.unique(labels, return_counts=True)
    return [str(g) for g, k in zip(u, c) if k >= min_size]
