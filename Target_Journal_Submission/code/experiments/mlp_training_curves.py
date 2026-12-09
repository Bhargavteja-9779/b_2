#!/usr/bin/env python3
"""Supplementary experiment S-A: MLP training / validation loss curves (convergence and early-stopping evidence).

For every panel: first eligible trait, one exchangeable split, MLP exactly as configured in config/default.yaml; the inner validation split
is carved from the proper-training rows only. Output: supplementary/figS1_mlp_training_curves.png/pdf and
supplementary/S_mlp_training_summary.csv (epochs run, best validation loss, test correlation)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from csel.config import load_config, resolve, task_seed  # noqa: E402
from csel.evaluation.metrics import predictive_ability  # noqa: E402
from csel.models.ml import fit_predict_mlp  # noqa: E402
from csel.preprocessing.splits import make_split  # noqa: E402
from csel.training.context import build_context  # noqa: E402


def main(config: str = "config/default.yaml") -> None:
    cfg = load_config(config)
    sup = resolve(cfg, "supplementary")
    sup.mkdir(parents=True, exist_ok=True)
    names = cfg["data"]["datasets"]
    fig, axes = plt.subplots(2, (len(names) + 1) // 2, figsize=(7.2, 3.8), squeeze=False, sharey=False)
    rows = []
    for ax, name in zip(axes.ravel(), names):
        ctx = build_context(cfg, name)
        trait = ctx.Y.columns[0]
        y = ctx.Y[trait].to_numpy(float)
        ok = np.where(~np.isnan(y))[0]
        rng = np.random.default_rng(task_seed(cfg["seed"], name, trait, "mlp_curve"))
        sp = cfg["split"]
        s = make_split(len(ok), ctx.dup[ok], "random", None, "random", rng, sp["test_frac_random"], sp["cal_frac"], sp["m_cap"])
        tr, te = ok[np.r_[s.train, s.cal]], ok[s.test]          # MLP is trained on train+cal rows in this convergence check only
        (pte,), info = fit_predict_mlp(ctx.Xml[tr], y[tr], [ctx.Xml[te]], cfg["models"]["mlp"], cfg["models"]["inner_val_frac"],
                                       task_seed(cfg["seed"], name, "mlp_curve_fit"), "cpu", return_history=True)
        h = np.array(info["history"])
        ax.plot(h[:, 0], h[:, 1], color="#257de0", lw=1.2, label="train")
        ax.plot(h[:, 0], h[:, 2], color="#f47230", lw=1.2, label="validation")
        ax.set_title(f"{name} / {trait}"[:28], fontsize=7)
        ax.tick_params(labelsize=6)
        ax.set_xlabel("epoch", fontsize=6.5)
        rows.append(dict(panel=name, trait=trait, epochs=info["epochs"], best_val_loss=info["best_val"], r_test=predictive_ability(pte, y[te])))
    for ax in axes.ravel()[len(names):]:
        ax.axis("off")
    axes[0, 0].legend(fontsize=6)
    axes[0, 0].set_ylabel("MSE (standardised y)", fontsize=6.5)
    fig.tight_layout()
    fig.savefig(sup / "figS1_mlp_training_curves.png", dpi=300)
    fig.savefig(sup / "figS1_mlp_training_curves.pdf")
    pd.DataFrame(rows).to_csv(sup / "S_mlp_training_summary.csv", index=False)
    print(pd.DataFrame(rows))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
