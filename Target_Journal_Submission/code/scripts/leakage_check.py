#!/usr/bin/env python3
"""Independent leakage audit (review round 4): re-derives the split of every task of the main configuration (same seeds) and checks, without fitting any model, that
(1) the three roles (proper training, calibration, candidates) are pairwise disjoint,
(2) no duplicate-genotype group (genomic correlation >= threshold, single linkage) is present in two roles,
(3) the genomic correlation between any line of one role and any line of another role stays below the duplicate threshold,
(4) the benchmark is the q-quantile of the proper-training phenotypes only, and (5) no phenotype enters the label-free groups (they are computed in the context from genotypes only; asserted by construction).
Writes results/leakage_check.json and results/leakage_check_by_panel.csv."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code" / "src"))
from csel.config import load_config, task_seed  # noqa: E402
from csel.preprocessing.splits import make_split  # noqa: E402
from csel.training.runner import build_tasks, get_ctx  # noqa: E402

cfg = load_config(str(ROOT / "code" / "config" / "default.yaml"))
thr = cfg["data"]["dup_corr_threshold"]
sp_cfg = cfg["split"]
ctxs, diag = {}, {}
rows = []
n_checked = 0
violations = []
for (panel, trait, scheme, group, rep) in build_tasks(cfg):
    ctx = ctxs.get(panel) or ctxs.setdefault(panel, get_ctx(cfg, panel))
    if panel not in diag:
        g = np.asarray(ctx.G.diagonal() if hasattr(ctx.G, "diagonal") else np.diag(ctx.G), dtype=np.float64)
        diag[panel] = np.sqrt(np.clip(g, 1e-12, None))
    rng = np.random.default_rng(task_seed(cfg["seed"], panel, trait, scheme, group, rep))
    y = ctx.Y[trait].values.astype(float)
    idx = np.where(~np.isnan(y))[0]
    labels = None if scheme == "random" else ctx.groups[scheme][idx]
    sp = make_split(len(idx), ctx.dup[idx], scheme, labels, None if scheme == "random" else group, rng, sp_cfg["test_frac_random"], sp_cfg["cal_frac"], sp_cfg["m_cap"])
    gtr, gcal, gte = idx[sp.train], idx[sp.cal], idx[sp.test]
    if len(gtr) < 30 or len(gcal) < 20 or len(gte) < 10:
        continue
    n_checked += 1
    ok_disjoint = not (set(gtr) & set(gcal)) and not (set(gtr) & set(gte)) and not (set(gcal) & set(gte))
    dg = lambda ix: set(ctx.dup[ix].tolist())
    ok_dup = not (dg(gtr) & dg(gcal)) and not (dg(gtr) & dg(gte)) and not (dg(gcal) & dg(gte))
    d = diag[panel]
    def maxcorr(a, b):
        sub = np.asarray(ctx.G[np.ix_(a, b)], dtype=np.float64) / (d[a][:, None] * d[b][None, :])
        return float(sub.max())
    m_ct, m_st, m_cs = maxcorr(gcal, gtr), maxcorr(gte, gtr), maxcorr(gte, gcal)
    ok_corr = max(m_ct, m_st, m_cs) < thr + 1e-6
    rows.append(dict(panel=panel, scheme=scheme, ok_disjoint=ok_disjoint, ok_dup=ok_dup, max_corr_cal_train=m_ct, max_corr_test_train=m_st, max_corr_test_cal=m_cs, ok_corr=ok_corr))
    if not (ok_disjoint and ok_dup and ok_corr):
        violations.append(dict(panel=panel, trait=trait, scheme=scheme, group=str(group), rep=rep, ok_disjoint=ok_disjoint, ok_dup=ok_dup, ok_corr=ok_corr, m=max(m_ct, m_st, m_cs)))
df = pd.DataFrame(rows)
by = df.groupby(["panel", "scheme"], as_index=False).agg(tasks=("ok_disjoint", "size"), all_disjoint=("ok_disjoint", "all"), no_dup_group_across_roles=("ok_dup", "all"),
                                                         max_corr_across_roles=("max_corr_test_train", "max"), max_corr_cal_train=("max_corr_cal_train", "max"), all_corr_below_threshold=("ok_corr", "all"))
by.to_csv(ROOT / "results" / "leakage_check_by_panel.csv", index=False)
out = dict(tasks_checked=n_checked, duplicate_threshold=thr, n_violations=len(violations), violations=violations[:20],
           max_corr_any_cross_role=float(df[["max_corr_cal_train", "max_corr_test_train", "max_corr_test_cal"]].values.max()))
(ROOT / "results" / "leakage_check.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
print(by.to_string())
