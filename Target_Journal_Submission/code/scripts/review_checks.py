#!/usr/bin/env python3
"""Extra checks requested by the adversarial review rounds (REVIEW/review_*.md); writes REVIEW/review_checks.json.

A. Per-list yield: expected true / false advances per advancement list (what a breeder sees), main operating point, GBLUP.
B. Panel-level association between calibration-set size and shift excess FDR (n = 8 panels; exact permutation p).
C. Within-panel group-clustered bootstrap of the shift excess FDR for the two large panels.
D. Leave-one-panel-out pooled shift FDR of conformal selection (is any single panel driving the pooled result?).
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
cfg = json.loads((RES / "statistics.json").read_text())["config"]
A, Q = cfg["main_alpha"], cfg["main_q"]
rng = np.random.default_rng(20261209)
out: dict = {"alpha": A, "q": Q}

# ---------------------------------------------------------------- A. per-list yield
raw = pd.read_csv(RES / "raw_results.csv.gz", low_memory=False)
raw["group"] = raw["group"].astype(str)
raw = raw[(raw.model == "gblup")]
main = raw[(raw.q == Q) & (raw.alpha.isna() | np.isclose(raw.alpha, A))].copy()
main["regime"] = np.where(main.scheme == "random", "random", "shift")
ut = pd.read_csv(RES / "unit_table_gblup.csv", low_memory=False)
ut["group"] = ut["group"].astype(str)
unit = main.groupby(["panel", "trait", "scheme", "group", "regime", "method"], as_index=False).agg(
    n_sel=("n_sel", "mean"), tp=("tp", "mean"), fp=("fp", "mean"), any_tp=("tp", lambda s: float((s > 0).mean())), nonempty=("n_sel", lambda s: float((s > 0).mean())))
yield_rows = []
for meth in ("truncation", "cs_clip_raw", "cs_clip_pev", "cs_clip_raw_gc", "cs_clip_learned"):
    for reg in ("random", "shift"):
        keys = ut[(ut.method == meth) & (ut.regime == reg)][["panel", "trait", "scheme", "group"]]  # same units as the main tables
        u = unit[(unit.method == meth) & (unit.regime == reg)].merge(keys, on=["panel", "trait", "scheme", "group"])
        if not len(u):
            continue
        # unit-pooled means, the convention of the main tables (units = panel x trait x group)
        yield_rows.append(dict(method=meth, regime=reg, n_units=int(len(u)), n_sel=float(u.n_sel.mean()), true_advances=float(u.tp.mean()),
                               false_advances=float(u.fp.mean()), p_at_least_one_true=float(u.any_tp.mean()), p_nonempty=float(u.nonempty.mean())))
out["per_list_yield"] = yield_rows

# ---------------------------------------------------------------- B. panel-level size association
td = pd.read_csv(RES / "task_diagnostics.csv")
ncal = td[td.model == "gblup"].groupby("panel").n_cal.median()
cs = ut[(ut.method == "cs_clip_raw") & (ut.regime == "shift")].copy()
cs["excess"] = cs.fdr - cs.bound
pan = cs.groupby("panel").agg(excess=("excess", "mean"), fdr=("fdr", "mean"), p_none=("p_none", "mean"), power=("power", "mean"))
pan["n_cal"] = ncal.reindex(pan.index)
rho = float(spearmanr(pan.n_cal, pan.excess)[0])
perm = [spearmanr(pan.n_cal.values, np.array(p))[0] for p in itertools.permutations(pan.excess.values)]
p_exact = float(np.mean(np.abs(perm) >= abs(rho) - 1e-12))
out["panel_level_size_association"] = dict(n_panels=int(len(pan)), spearman_rho=rho, p_exact_two_sided=p_exact,
                                           note="eight panels; size is confounded with species and shift type, so this is descriptive",
                                           panels={k: {kk: float(vv) for kk, vv in v.items()} for k, v in pan.round(4).to_dict("index").items()})

# ---------------------------------------------------------------- C. within-panel cluster bootstrap for maize and SoyNAM
cw = []
for panel in ("maize", "soynam"):
    u = cs[cs.panel == panel]
    g = u.groupby(["scheme", "group"]).excess.mean().reset_index()
    vals = g.excess.values
    boots = [rng.choice(vals, size=len(vals), replace=True).mean() for _ in range(5000)]
    cw.append(dict(panel=panel, n_groups=int(len(vals)), mean_excess=float(vals.mean()), lo=float(np.percentile(boots, 2.5)), hi=float(np.percentile(boots, 97.5)),
                   fdr=float(u.fdr.mean()), p_none=float(u.p_none.mean())))
out["large_panels_within_panel"] = cw

# ---------------------------------------------------------------- D. leave-one-panel-out pooled shift FDR (unit-pooled mean, as in the main tables)
loo = {p: float(cs[cs.panel != p].fdr.mean()) for p in cs.panel.unique()}
loo_ex = {p: float((cs[cs.panel != p].fdr - cs[cs.panel != p].bound).mean()) for p in cs.panel.unique()}
out["leave_one_panel_out_shift_fdr"] = dict(all=float(cs.fdr.mean()), without=loo, excess_without=loo_ex, excess_all=float(cs.excess.mean()), bound=float(cs.bound.mean()))

# ---------------------------------------------------------------- E. few-cluster check: t-interval over the eight panel means (7 d.f.) next to the panel-clustered bootstrap
from scipy import stats as sps

def _t_ci(x):
    x = np.asarray(x, float)
    se = x.std(ddof=1) / np.sqrt(len(x))
    h = sps.t.ppf(0.975, len(x) - 1) * se
    return float(x.mean()), float(x.mean() - h), float(x.mean() + h)

ut_cs = ut[ut.method == "cs_clip_raw"].copy()
ut_cs["d_alpha"] = ut_cs.fdr - A
ut_cs["excess"] = ut_cs.fdr - ut_cs.bound
tci = {}
for reg in ("random", "shift"):
    pm = ut_cs[ut_cs.regime == reg].groupby("panel")[["d_alpha", "excess", "fdr", "power"]].mean()
    tci[reg] = {k: dict(zip(("mean", "lo", "hi"), _t_ci(pm[k]))) for k in pm.columns}
    tci[reg]["n_panels"] = int(len(pm))
out["panel_mean_t_intervals"] = dict(note="mean of the eight panel means with a t interval (7 d.f.); the main tables weight units, so means differ slightly", **tci)

# ---------------------------------------------------------------- F. heritability and the performance of conformal selection (units)
td_g = td[td.model == "gblup"].copy()
td_g["group"] = td_g["group"].astype(str)
h2 = td_g.groupby(["panel", "trait", "scheme", "group"], as_index=False).h2_hat.mean()
uh = ut_cs.merge(h2, on=["panel", "trait", "scheme", "group"], how="left")
her = {}
for reg in ("random", "shift"):
    d = uh[(uh.regime == reg)].dropna(subset=["h2_hat", "power", "excess", "p_none"])
    r1, p1 = spearmanr(d.h2_hat, d.power)
    r2, p2 = spearmanr(d.h2_hat, d.excess)
    r3, p3 = spearmanr(d.h2_hat, d.p_none)
    her[reg] = dict(n_units=int(len(d)), rho_power=float(r1), p_power=float(p1), rho_excess=float(r2), p_excess=float(p2), rho_empty=float(r3), p_empty=float(p3))
out["heritability_association"] = her

(ROOT / "REVIEW" / "review_checks.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k in ("panel_mean_t_intervals", "heritability_association")}, indent=1))
