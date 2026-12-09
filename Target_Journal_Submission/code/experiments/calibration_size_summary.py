#!/usr/bin/env python3
"""Supplementary experiment S-C (post hoc): does the calibration-set size explain why the FDR exceeds the nominal level under shift in the large panels?

Runs (GBLUP only; maize and SoyNAM; calibration fraction 0.03 / 0.08 of the labelled pool instead of 0.35; everything else as in the main run):
    python run_all.py --mode full --config config/robust_ncal100.yaml --no-viz
    python run_all.py --mode full --config config/robust_ncal300.yaml --no-viz
Writes tables/T28_calibration_size.csv and figures/fig18_calibration_size.png/pdf (FDR, excess FDR and power versus calibration size)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import NullFormatter, ScalarFormatter  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from csel.config import load_config, resolve  # noqa: E402
from csel.statistics.analysis import UNIT, boot_cluster, unit_table  # noqa: E402
from csel.training.collect import collect  # noqa: E402
from csel.visualization.figures import BLUE, GRAY, INK, ORANGE, _save, _style  # noqa: E402

METHODS = ["truncation", "cs_clip_raw", "cs_clip_pev", "cs_clip_raw_gc"]
RUNS = [("ncal100", "robust_ncal100"), ("ncal300", "robust_ncal300"), ("main", None)]


def main() -> None:
    cfg0 = load_config("config/default.yaml")
    a0, q0 = cfg0["selection"]["main_alpha"], cfg0["selection"]["main_q"]
    out, units = [], {}
    for label, name in RUNS:
        cfg = cfg0 if name is None else load_config(f"config/{name}.yaml")
        if name is not None and not (resolve(cfg, "results") / "raw_tasks").exists():
            print("[skip]", label)
            continue
        d = collect(cfg)
        task, rows = d["task"], d["rows"]
        rows = rows[rows.panel.isin(["maize", "soynam"])]
        ncal = task[(task.model == "gblup") & task.panel.isin(["maize", "soynam"])].groupby("panel").n_cal.median()
        u = unit_table(rows, "gblup", a0, q0)
        u["excess"] = u.fdr - u.bound
        units[label] = u[u.method == "cs_clip_raw"].copy()
        for (panel, reg, meth), s in u[u.method.isin(METHODS)].groupby(["panel", "regime", "method"]):
            cl = ["panel", "trait"] if reg == "random" else ["panel", "scheme", "group"]
            e = boot_cluster(s, "excess", 1000, cl)
            f = boot_cluster(s, "fdr", 1000, cl)
            out.append(dict(design=label, panel=panel, regime=reg, method=meth, n_cal=float(ncal[panel]), units=len(s), fdr=f[0], fdr_lo=f[1], fdr_hi=f[2],
                            excess=e[0], excess_lo=e[1], excess_hi=e[2], bound=float(s.bound.mean()), power=float(s.power.mean()),
                            p_none=float(s.p_none.mean()), fdr_cond=float(s.fdr_cond.mean())))
    t = pd.DataFrame(out)
    tdir = resolve(cfg0, "tables")
    t.round(4).to_csv(tdir / "T28_calibration_size.csv", index=False)
    print(t[t.method.isin(["cs_clip_raw"])].round(3).to_string())

    # paired differences between designs (same panel, trait, scheme and held-out group; units matched on UNIT), clustered on held-out groups
    pairs = []
    for (la, lb) in (("ncal100", "main"), ("ncal300", "main"), ("ncal100", "ncal300")):
        if la not in units or lb not in units:
            continue
        for panel in ("maize", "soynam"):
            for reg in ("shift", "random"):
                A = units[la][(units[la].panel == panel) & (units[la].regime == reg)]
                B = units[lb][(units[lb].panel == panel) & (units[lb].regime == reg)]
                m = A.merge(B, on=UNIT, suffixes=("_a", "_b"))
                if not len(m):
                    continue
                cl = ["panel", "trait"] if reg == "random" else ["panel", "scheme", "group"]
                row = dict(panel=panel, regime=reg, smaller=la, larger=lb, units=len(m))
                for col in ("fdr", "power", "p_none"):
                    m["d"] = m[f"{col}_b"] - m[f"{col}_a"]
                    d = boot_cluster(m, "d", 1000, cl)
                    row.update({f"d_{col}": d[0], f"d_{col}_lo": d[1], f"d_{col}_hi": d[2]})
                pairs.append(row)
    pd.DataFrame(pairs).round(4).to_csv(resolve(cfg0, "tables") / "T29_calibration_size_paired.csv", index=False)
    print(pd.DataFrame(pairs).round(3).to_string())

    _style()
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7))
    pan_style = {"maize": ("o", BLUE), "soynam": ("s", ORANGE)}
    for ax, (col, lab) in zip(axes, (("fdr", "FDR"), ("excess", "Excess FDR over bound"), ("power", "Power"))):
        for panel, (mk, c) in pan_style.items():
            for reg, ls in (("random", ":"), ("shift", "-")):
                s = t[(t.method == "cs_clip_raw") & (t.panel == panel) & (t.regime == reg)].sort_values("n_cal")
                if not len(s):
                    continue
                ax.plot(s.n_cal, s[col], ls=ls, color=c, marker=mk, ms=4, lw=1.1, label=f"{panel}, {'held-out groups' if reg == 'shift' else 'random split'}")
                if col in ("fdr", "excess") and reg == "shift":
                    ax.fill_between(s.n_cal, s[f"{col}_lo"], s[f"{col}_hi"], color=c, alpha=0.12, lw=0)
        ax.set_xscale("log")
        ax.set_xlim(85, 2600)
        ax.set_xticks([100, 200, 500, 1000, 2000])
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.set_xlabel("Calibration lines (median)")
        ax.set_title(lab, fontsize=8)
        if col == "fdr":
            ax.axhline(a0, color=INK, ls="--", lw=0.9)
        if col == "excess":
            ax.axhline(0, color=INK, ls="--", lw=0.9)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, fontsize=6, loc="lower center", ncol=4, frameon=False)
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    _save(fig, cfg0, "fig18_calibration_size")


if __name__ == "__main__":
    main()
