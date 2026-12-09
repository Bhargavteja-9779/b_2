#!/usr/bin/env python3
"""Post hoc check motivated by review round 3: is the share of positives (phenotype > benchmark) different between calibration lines and candidates?

Re-derives, for every task of the main configuration, the same split (same seeds) and benchmark as run_task() and records the positive share of the calibration lines and of the
candidates; no model is fitted. Writes results/prevalence_check.csv (task level) and results/prevalence_check_summary.json (unit level, by panel class and regime, with the association
between the prevalence difference and the excess FDR of conformal selection)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code" / "src"))
from csel.config import load_config, task_seed  # noqa: E402
from csel.preprocessing.splits import make_split  # noqa: E402
from csel.training.runner import get_ctx  # noqa: E402
from csel.training.runner import build_tasks  # noqa: E402

cfg = load_config(str(ROOT / "code" / "config" / "default.yaml"))
q = cfg["selection"]["main_q"]
sp_cfg = cfg["split"]
rows = []
ctxs = {}
for (panel, trait, scheme, group, rep) in build_tasks(cfg):
    ctx = ctxs.get(panel) or ctxs.setdefault(panel, get_ctx(cfg, panel))
    rng = np.random.default_rng(task_seed(cfg["seed"], panel, trait, scheme, group, rep))
    y = ctx.Y[trait].values.astype(float)
    idx = np.where(~np.isnan(y))[0]
    labels = None if scheme == "random" else ctx.groups[scheme][idx]
    sp = make_split(len(idx), ctx.dup[idx], scheme, labels, None if scheme == "random" else group, rng,
                    sp_cfg["test_frac_random"], sp_cfg["cal_frac"], sp_cfg["m_cap"])
    gtr, gcal, gte = idx[sp.train], idx[sp.cal], idx[sp.test]
    if len(gtr) < 30 or len(gcal) < 20 or len(gte) < 10:
        continue
    c = float(np.quantile(y[gtr], q))
    rows.append(dict(panel=panel, trait=trait, scheme=scheme, group=str(sp.group), rep=rep, n_cal=len(gcal), pi_cal=float((y[gcal] > c).mean()), pi_test=float((y[gte] > c).mean()),
                     pi_train_group_gap=float((y[gcal] > c).mean() - (y[gte] > c).mean())))
df = pd.DataFrame(rows)
df.to_csv(ROOT / "results" / "prevalence_check.csv", index=False)

unit = df.groupby(["panel", "trait", "scheme", "group"], as_index=False)[["pi_cal", "pi_test", "pi_train_group_gap", "n_cal"]].mean()
ut = pd.read_csv(ROOT / "results" / "unit_table_gblup.csv", low_memory=False)
ut["group"] = ut["group"].astype(str)
cs = ut[ut.method == "cs_clip_raw"].copy()
cs["excess"] = cs.fdr - cs.bound
m = cs.merge(unit, on=["panel", "trait", "scheme", "group"], how="inner")
m["cls"] = np.where(m.panel.isin(["maize", "soynam"]), "large", "small")
out = {"n_tasks": int(len(df)), "n_units_matched": int(len(m)), "benchmark_quantile": q, "by_class_regime": []}
for (cls, reg), d in m.groupby(["cls", "regime"]):
    d = d.dropna(subset=["fdr", "pi_train_group_gap"])
    # association with the FDR itself: the excess over the bound contains the candidates' prevalence through the bound and would be correlated with the gap mechanically
    rho, p = spearmanr(d.pi_train_group_gap, d.fdr) if len(d) > 5 else (np.nan, np.nan)
    out["by_class_regime"].append(dict(cls=cls, regime=reg, n_units=int(len(d)), pi_cal=float(d.pi_cal.mean()), pi_test=float(d.pi_test.mean()), gap=float(d.pi_train_group_gap.mean()),
                                       share_units_cal_gt_test=float((d.pi_train_group_gap > 0).mean()), rho_gap_fdr=float(rho), p=float(p)))
(ROOT / "results" / "prevalence_check_summary.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
