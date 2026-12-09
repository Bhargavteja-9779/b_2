"""Figures generated exclusively from the result files (never drawn by hand, except the workflow schematic Fig. 1).

Design: print-first (Frontiers: 300 dpi, <= 180 mm wide), colour-blind-safe hues, identity never colour-only (methods are named on the
axis), thin marks, recessive grid, uncertainty shown (panel-clustered bootstrap CIs)."""
from __future__ import annotations

import traceback

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402
from sklearn.metrics import precision_recall_curve, roc_curve  # noqa: E402

from ..config import resolve  # noqa: E402
from ..statistics.analysis import LABEL, regime_of  # noqa: E402

INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA, VIOLET, GRAY, MAGENTA = "#257de0", "#f47230", "#00b894", "#6a4ce2", "#8a8a8a", "#ee7fac"
COL = {"truncation": GRAY, "naive": "#b5b5b5", "bayes_fdr_res": AQUA, "bayes_fdr_pev": "#008a6f", "ucp_res_raw": MAGENTA, "ucp_clip_raw": MAGENTA,
       "ucp_clip_pev": "#c2527f", "cs_clip_raw": BLUE, "cs_clip_pev": ORANGE, "cs_clip_learned": VIOLET, "cs_res_raw": "#7fb3ee",
       "cs_res_pev": "#f9ab80", "cs_res_learned": "#a898ef", "cs_clip_raw_w": "#1b5fa8", "cs_clip_pev_w": "#b4501f",
       "truncation_gc": "#5c5c5c", "cs_clip_raw_gc": "#1b5fa8", "cs_clip_pev_gc": "#b4501f"}
SHORT = {"truncation": "Truncation", "naive": "Threshold on mu", "bayes_fdr_res": "Gaussian plug-in", "bayes_fdr_pev": "Gaussian plug-in (PEV)",
         "ucp_res_raw": "Lower bound, no BH", "ucp_clip_raw": "Clipped p<=alpha, no BH", "ucp_clip_pev": "Clipped p<=alpha, PEV, no BH",
         "cs_clip_raw": "CS raw", "cs_clip_pev": "CS PEV-normalised", "cs_clip_learned": "CS learned scale", "cs_res_raw": "CS residual raw",
         "cs_res_pev": "CS residual PEV", "cs_res_learned": "CS residual learned", "cs_clip_raw_w": "Weighted CS raw",
         "cs_clip_pev_w": "Weighted CS PEV", "truncation_gc": "Truncation (group model)", "cs_clip_raw_gc": "CS raw, group calibration",
         "cs_clip_pev_gc": "CS PEV, group calibration"}
REG = {"random": "Exchangeable (random split)", "shift": "Covariate shift (held-out group)"}


def _style():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "axes.titlesize": 9,
                         "axes.titleweight": "bold", "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "legend.frameon": False,
                         "figure.dpi": 100, "savefig.dpi": 300, "pdf.fonttype": 42})


def _save(fig, cfg, name):
    d = resolve(cfg, "figures")
    d.mkdir(parents=True, exist_ok=True)
    fig.savefig(d / f"{name}.png", dpi=300, bbox_inches="tight", facecolor="white")
    fig.savefig(d / f"{name}.pdf", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _idx(stats, key):
    return {(r["method"], r["regime"]): r for r in stats.get(key, [])}


def _present(stats, key, methods):
    idx = _idx(stats, key)
    return [m for m in methods if any((m, r) in idx for r in ("random", "shift"))]


def _dots(ax, idx, methods, reg, key="fdr", ref=None):
    """One row per method in a FIXED order (rows stay aligned across shared-y panels; a missing method leaves its row empty)."""
    for y, m in enumerate(methods):
        r = idx.get((m, reg))
        if r is None:
            continue
        ax.errorbar(r[key], y, xerr=[[r[key] - r[key + "_lo"]], [r[key + "_hi"] - r[key]]], fmt="o", ms=5, color=COL.get(m, INK), ecolor=COL.get(m, INK),
                    elinewidth=1.4, capsize=2, mec="white", mew=0.8, zorder=3)
        ax.text(r[key + "_hi"] + 0.012, y, f"{r[key]:.2f}", va="center", fontsize=7, color=INK, zorder=4,
                bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
    ax.set_yticks(range(len(methods)))
    ax.set_yticklabels([SHORT.get(m, m) for m in methods])
    ax.set_ylim(len(methods) - 0.5, -0.5)
    ax.grid(axis="y", visible=False)
    if ref is not None:
        ax.axvline(ref, color=INK, lw=1, ls="--", zorder=1)


# ------------------------------------------------------------------------------------------------ individual figures
def fig_workflow(cfg):
    fig, ax = plt.subplots(figsize=(7.2, 3.7))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)
    W, H = 2.25, 1.55
    top = [(0.05, "1  Data\nGenotyped lines with\nphenotypes; duplicate\ngenotypes grouped", "#eef3fb"),
           (2.58, "2  Split\nproper-train | calibration\n| test; whole groups held\nout under shift", "#eef3fb"),
           (5.11, "3  Predictor, benchmark\nGBLUP, XGBoost or MLP\nfitted on train; c = q-th\nquantile of train labels", "#eef3fb"),
           (7.64, "4  Score\ns = (mu - c) / sigma\nsigma = 1 (raw) or\nsqrt(sigma_e^2 + PEV)", "#fdf0e8")]
    bot = [(0.05, "5  Calibrate\nnull-only clipped scores\n-> conformal p-values\n(weights optional)", "#fdf0e8"),
           (2.58, "6  Select\nBenjamini-Hochberg at\nalpha on the m test\np-values", "#fdf0e8"),
           (5.11, "7  Evaluate\nFDP, power per replicate\n-> unit = panel x trait x\ngroup; cluster bootstrap", "#eef3fb"),
           (7.64, "8  Compare\nTruncation, plug-in Bayes,\nablations, XGBoost / MLP,\ntargeted calibration", "#eef3fb")]
    for row, y in ((top, 2.85), (bot, 0.45)):
        for x, t_, c in row:
            ax.add_patch(FancyBboxPatch((x, y), W, H, boxstyle="round,pad=0.02,rounding_size=0.12", fc=c, ec=MUTED, lw=0.9))
            ax.text(x + W / 2, y + H / 2, t_, ha="center", va="center", fontsize=6.4, color=INK, linespacing=1.25)
    for row, y in ((top, 2.85), (bot, 0.45)):
        for i in range(3):
            ax.add_patch(FancyArrowPatch((row[i][0] + W + 0.02, y + H / 2), (row[i + 1][0] - 0.02, y + H / 2), arrowstyle="-|>", mutation_scale=8, color=MUTED, lw=1))
    ax.add_patch(FancyArrowPatch((8.77, 2.85), (1.17, 2.0), arrowstyle="-|>", mutation_scale=8, color=MUTED, lw=1, connectionstyle="arc3,rad=-0.12"))
    ax.text(5, 5.0, "Conformal selection of lines whose true value exceeds a benchmark", ha="center", fontsize=8, fontweight="bold")
    _save(fig, cfg, "fig01_workflow")


def fig_datasets(cfg, tabs):
    cache = resolve(cfg, "cache")
    names = [n for n in cfg["data"]["datasets"] if n in set(tabs["rows"].panel)]
    n = len(names)
    cols = 4
    nr = int(np.ceil(n / cols))
    fig, axes = plt.subplots(nr, cols, figsize=(7.2, 1.85 * nr), squeeze=False)
    pal = [BLUE, ORANGE, AQUA, VIOLET, MAGENTA, "#f2a600", "#008a17", "#ec4647", "#8a8a8a", "#333333"]
    for ax in axes.ravel():
        ax.axis("off")
    for ax, name in zip(axes.ravel(), names):
        ax.axis("on")
        dirs = sorted(cache.glob(f"{name}_*/pcs.npy"), key=lambda p: p.stat().st_mtime)
        if not dirs:
            continue
        d = dirs[-1].parent
        pcs = np.load(d / "pcs.npy")
        grp = np.load(d / "groups.npz")
        scheme = "family" if "family" in grp.files else "cluster"
        lab = grp[scheme]
        for i, g in enumerate(pd.unique(lab)[:10]):
            ax.scatter(pcs[lab == g, 0], pcs[lab == g, 1], s=4, color=pal[i % len(pal)], alpha=0.75, lw=0)
        ax.set_title(f"{name} (n={len(pcs)})", fontsize=7.5)
        ax.set_xlabel("PC1", fontsize=7, labelpad=1)
        ax.set_ylabel("PC2", fontsize=7, labelpad=1)
        ax.tick_params(labelsize=6)
    fig.suptitle("Genomic principal components; colours = held-out groups (natural families or label-free k-means clusters)", fontsize=8, y=1.0)
    fig.tight_layout()
    _save(fig, cfg, "fig02_datasets_pcs")


def fig_fdr_methods(cfg, stats):
    a0 = stats["config"]["main_alpha"]
    idx = _idx(stats, "main_gblup")
    meths = _present(stats, "main_gblup", ["truncation", "naive", "bayes_fdr_res", "bayes_fdr_pev", "ucp_clip_raw", "cs_clip_raw", "cs_clip_pev",
                                           "cs_clip_learned", "cs_res_raw", "cs_res_pev"])
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.3), sharey=True)
    for ax, reg in zip(axes, ("random", "shift")):
        _dots(ax, idx, meths, reg, "fdr", ref=a0)
        ax.set_title(REG[reg], fontsize=8)
        ax.set_xlabel("False discovery rate (95% CI)")
        ax.set_xlim(left=0)
    fig.text(0.5, -0.02, f"Dashed line: nominal alpha = {a0}", ha="center", fontsize=7, color=MUTED)
    fig.tight_layout()
    _save(fig, cfg, "fig03_fdr_by_method")


def fig_tradeoff(cfg, stats):
    idx = _idx(stats, "main_gblup")
    a0 = stats["config"]["main_alpha"]
    meths = ["truncation", "bayes_fdr_res", "bayes_fdr_pev", "cs_clip_raw", "cs_clip_pev", "cs_clip_learned", "cs_res_raw", "cs_res_pev", "cs_clip_raw_w", "cs_clip_pev_w"]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2), sharex=True, sharey=True)
    for ax, reg in zip(axes, ("random", "shift")):
        for m in meths:
            r = idx.get((m, reg))
            if r is None:
                continue
            ax.errorbar(r["fdr"], r["power"], xerr=[[r["fdr"] - r["fdr_lo"]], [r["fdr_hi"] - r["fdr"]]], yerr=[[r["power"] - r["power_lo"]], [r["power_hi"] - r["power"]]],
                        fmt="o", ms=5, color=COL.get(m, INK), elinewidth=0.8, capsize=1.5, mec="white", mew=0.7)
            ax.annotate(SHORT.get(m, m), (r["fdr"], r["power"]), xytext=(4, 3), textcoords="offset points", fontsize=6)
        ax.axvline(a0, color=INK, lw=1, ls="--")
        ax.set_title(REG[reg], fontsize=8)
        ax.set_xlabel("False discovery rate")
    axes[0].set_ylabel("Power (true-positive rate)")
    fig.tight_layout()
    _save(fig, cfg, "fig04_fdr_power_tradeoff")


def fig_alpha_curves(cfg, stats):
    sa = pd.DataFrame(stats.get("sens_alpha", []))
    if not len(sa):
        return
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2), sharex=True)
    for j, reg in enumerate(("random", "shift")):
        for m in ["truncation", "bayes_fdr_pev", "cs_clip_raw", "cs_clip_pev", "cs_clip_learned", "cs_res_pev"]:
            s = sa[(sa.method == m) & (sa.regime == reg)].sort_values("alpha")
            if not len(s):
                continue
            for i, k in enumerate(("fdr", "power")):
                axes[i, j].plot(s.alpha, s[k], marker="o", ms=4, lw=1.4, color=COL.get(m, INK), label=SHORT.get(m, m))
        axes[0, j].plot([0, 0.32], [0, 0.32], color=INK, lw=0.9, ls="--")
        axes[0, j].set_title(REG[reg], fontsize=8)
        axes[1, j].set_xlabel("Nominal FDR level alpha")
    axes[0, 0].set_ylabel("Empirical FDR")
    axes[1, 0].set_ylabel("Power")
    axes[0, 1].legend(fontsize=6.5, loc="upper left")
    fig.tight_layout()
    _save(fig, cfg, "fig05_fdr_power_vs_alpha")


def fig_mechanism(cfg, stats):
    mu = pd.DataFrame(stats.get("mechanism_units", []))
    units = stats.get("_units", {}).get("gblup")
    if not len(mu) or units is None:
        return
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.6))
    for ax, (feat, xl) in zip(axes, (("gap", "Relatedness gap (max-relatedness cal - test)"), ("pev_ratio", "PEV ratio (test / calibration)"), ("acc_drop", "Accuracy drop r_cal - r_test"))):
        for m, col, mk, fill in (("cs_clip_raw", BLUE, "o", True), ("cs_clip_pev", ORANGE, "D", False)):
            s = units[(units.method == m) & (units.regime == "shift")].merge(mu, on=["panel", "trait", "scheme", "group"], suffixes=("", "_t"))
            if not len(s):
                continue
            ax.scatter(s[feat], s.fdr - s.bound, s=16 if fill else 20, marker=mk, facecolor=col if fill else "none", edgecolor=col, alpha=0.8, lw=0.9,
                       label=SHORT[m])
        ax.axhline(0, color=INK, lw=0.9, ls="--")
        ax.set_xlabel(xl, fontsize=7)
    axes[0].set_ylabel("FDR inflation = FDR - alpha(1 - pi1)")
    axes[0].legend(fontsize=6.5, loc="upper right")
    fig.tight_layout()
    _save(fig, cfg, "fig06_mechanism_inflation")


def fig_ablation(cfg, stats):
    idx = _idx(stats, "main_gblup")
    a0 = stats["config"]["main_alpha"]
    meths = _present(stats, "main_gblup", ["truncation", "cs_clip_raw", "cs_clip_pev", "cs_clip_learned", "cs_res_raw", "cs_res_pev", "cs_res_learned",
                                           "cs_clip_raw_w", "cs_clip_pev_w", "cs_clip_raw_gc", "cs_clip_pev_gc", "ucp_clip_raw", "ucp_clip_pev", "ucp_res_raw"])
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 3.8), sharey=True)
    for k, (ax, (reg, key, xl)) in enumerate(zip(axes, (("random", "fdr", "FDR"), ("shift", "fdr", "FDR"), ("random", "power", "Power"), ("shift", "power", "Power")))):
        _dots(ax, idx, meths, reg, key, ref=a0 if key == "fdr" else None)
        ax.set_title(("Random" if reg == "random" else "Shift"), fontsize=8)
        ax.set_xlabel(xl)
        ax.set_xlim(left=0)
    fig.tight_layout()
    _save(fig, cfg, "fig07_ablation")


def fig_panels(cfg, stats):
    bp = pd.DataFrame(stats.get("by_panel", []))
    if not len(bp):
        return
    a0 = stats["config"]["main_alpha"]
    panels = sorted(bp.panel.unique())
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 0.45 * len(panels) + 1.6), sharey=True)
    for ax, reg in zip(axes, ("random", "shift")):
        for j, m in enumerate(("truncation", "cs_clip_raw", "cs_clip_pev")):
            s = bp[(bp.regime == reg) & (bp.method == m)].set_index("panel").reindex(panels)
            ax.scatter(s.fdr, np.arange(len(panels)) + (j - 1) * 0.2, s=22, color=COL[m], label=SHORT[m], zorder=3, lw=0.5, edgecolor="white")
        ax.axvline(a0, color=INK, ls="--", lw=1)
        ax.set_yticks(range(len(panels)))
        ax.set_yticklabels(panels)
        ax.invert_yaxis()
        ax.set_title(REG[reg], fontsize=8)
        ax.set_xlabel("FDR (mean over traits and groups)")
        ax.grid(axis="y", visible=False)
    axes[0].legend(fontsize=6.5, loc="lower right")
    fig.tight_layout()
    _save(fig, cfg, "fig08_per_panel_fdr")


def fig_excess(cfg, stats):
    """Excess FDR over the guarantee bound by panel x scheme (CS raw; group-aware calibration for shifts), ordered by calibration size."""
    st = pd.DataFrame(stats.get("stratified", []))
    if not len(st):
        return
    st = st[st.kind == "panel and scheme"].copy()
    bp = pd.DataFrame(stats.get("by_panel", []))
    ncal = bp.drop_duplicates("panel").set_index("panel").n_cal.to_dict()
    st["panel"] = st.stratum.str.split(" / ").str[0]
    st["scheme"] = st.stratum.str.split(" / ").str[1]
    base = st[st.method == "cs_clip_raw"].copy()
    order = base.assign(n=base.panel.map(ncal), sr=base.scheme.map(lambda x: 0 if x == "random" else 1)).sort_values(["n", "panel", "sr", "scheme"])
    keys = list(zip(order.panel, order.scheme))
    fig, ax = plt.subplots(figsize=(7.2, 0.19 * len(keys) + 1.4))
    gc = st[st.method == "cs_clip_raw_gc"].set_index(["panel", "scheme"])
    for i, (p_, sc) in enumerate(keys):
        r = base[(base.panel == p_) & (base.scheme == sc)].iloc[0]
        c = INK if sc == "random" else BLUE
        ax.plot([r.excess_lo, r.excess_hi], [i, i], color=c, lw=1.1, zorder=2)
        ax.scatter([r.excess], [i], s=24, color=c, zorder=3, lw=0.5, edgecolor="white", label=("Exchangeable split" if (i == 0 and sc == "random") else None))
        if (p_, sc) in gc.index:
            g = gc.loc[(p_, sc)]
            ax.plot([g.excess_lo, g.excess_hi], [i + 0.28, i + 0.28], color=ORANGE, lw=1.0, zorder=2)
            ax.scatter([g.excess], [i + 0.28], s=16, marker="D", color=ORANGE, zorder=3, lw=0.4, edgecolor="white")
    ax.axvline(0, color=INK, lw=1, ls="--")
    ax.set_yticks(range(len(keys)))
    ax.set_yticklabels([f"{p_} (n_cal {ncal[p_]:.0f}) \u00b7 {sc}" for p_, sc in keys], fontsize=6.5)
    ax.invert_yaxis()
    ax.set_xlabel("Excess FDR = FDR \u2212 \u03b1(1 \u2212 \u03c0\u2081), 95% group-clustered bootstrap interval")
    ax.grid(axis="y", visible=False)
    h = [plt.Line2D([], [], marker="o", color=INK, lw=0, ms=4, label="CS raw, random split"), plt.Line2D([], [], marker="o", color=BLUE, lw=0, ms=4, label="CS raw, held-out groups"),
         plt.Line2D([], [], marker="D", color=ORANGE, lw=0, ms=3.5, label="CS raw, group-aware calibration")]
    ax.legend(handles=h, fontsize=6.5, loc="lower right")
    fig.tight_layout()
    _save(fig, cfg, "fig17_excess_fdr_by_panel_scheme")


def fig_targeted(cfg, stats):
    tc = pd.DataFrame(stats.get("targeted_calibration", []))
    idx = _idx(stats, "main_gblup")
    if not len(tc):
        return
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9))
    for sname, col in (("raw", BLUE), ("pev", ORANGE)):
        for kind, ls, mk in (("tc", "-", "o"), ("ctl", ":", "s")):
            xs, fs, ps = [], [], []
            r0 = idx.get((f"cs_clip_{sname}", "shift"))
            if r0:
                xs.append(0), fs.append(r0["fdr"]), ps.append(r0["power"])
            for b in cfg["selection"]["tc_budgets"]:
                s = tc[tc.method == f"cs_clip_{sname}_{kind}{b}"]
                if len(s):
                    xs.append(b), fs.append(float(s.fdr.iloc[0])), ps.append(float(s.power.iloc[0]))
            lab = f"{SHORT['cs_clip_' + sname]}, {'targeted labels' if kind == 'tc' else 'random-control labels'}"
            axes[0].plot(xs, fs, ls=ls, marker=mk, ms=4, color=col, lw=1.4, label=lab)
            axes[1].plot(xs, ps, ls=ls, marker=mk, ms=4, color=col, lw=1.4)
    axes[0].axhline(stats["config"]["main_alpha"], color=INK, ls="--", lw=1)
    axes[0].set_ylabel("FDR (shift regime)")
    axes[1].set_ylabel("Power (shift regime)")
    for ax in axes:
        ax.set_xlabel("Labelled target-population candidates added to calibration")
    axes[0].legend(fontsize=6, loc="upper right")
    fig.tight_layout()
    _save(fig, cfg, "fig09_targeted_calibration")


def fig_models(cfg, stats):
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 4.6), sharex="col")
    models = [m for m in ("gblup", "xgb", "mlp") if stats.get(f"main_{m}")]
    for j, reg in enumerate(("random", "shift")):
        for i, key in enumerate(("fdr", "power")):
            ax = axes[i, j]
            for k, m in enumerate(("truncation", "cs_clip_raw", "cs_clip_pev")):
                v, lo, hi = [], [], []
                for mod in models:
                    r = _idx(stats, f"main_{mod}").get((m, reg))
                    v.append(np.nan if r is None else r[key])
                    lo.append(np.nan if r is None else r[key] - r[key + "_lo"])
                    hi.append(np.nan if r is None else r[key + "_hi"] - r[key])
                ax.errorbar(np.arange(len(models)) + (k - 1) * 0.2, v, yerr=[lo, hi], fmt="o", ms=5, color=COL[m], capsize=2, elinewidth=1.2,
                            mec="white", mew=0.7, label=SHORT[m])
            if key == "fdr":
                ax.axhline(stats["config"]["main_alpha"], color=INK, ls="--", lw=1)
            ax.set_xticks(range(len(models)))
            ax.set_xticklabels([{"gblup": "GBLUP", "xgb": "XGBoost", "mlp": "MLP"}[m] for m in models])
            ax.set_ylabel("FDR" if key == "fdr" else "Power")
            if i == 0:
                ax.set_title(REG[reg], fontsize=8)
    axes[0, 0].legend(fontsize=6.5)
    fig.tight_layout()
    _save(fig, cfg, "fig10_model_comparison")


def fig_efficiency(cfg, stats):
    ef = pd.DataFrame(stats.get("efficiency_by_panel", []))
    if not len(ef):
        return
    comps = [("t_gblup_fit", "GBLUP fit", BLUE), ("t_pev", "PEV", ORANGE), ("t_learned_scale", "Learned scale", VIOLET), ("t_xgb_fit", "XGBoost fit", AQUA),
             ("t_mlp_fit", "MLP fit", MAGENTA), ("t_select", "All selection rules", GRAY)]
    comps = [c for c in comps if c[0] in ef.columns]
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    w = 0.8 / len(comps)
    for k, (c, lab, col) in enumerate(comps):
        ax.bar(np.arange(len(ef)) + (k - len(comps) / 2 + 0.5) * w, ef[c].clip(lower=1e-4), w * 0.9, color=col, label=lab)
    ax.set_yscale("log")
    ax.set_xticks(range(len(ef)))
    ax.set_xticklabels([f"{p}\n(n_train~{int(n)})" for p, n in zip(ef.panel, ef.n_train)], fontsize=7)
    ax.set_ylabel("Median seconds per task (log scale)")
    ax.legend(ncol=3, fontsize=6.5)
    fig.tight_layout()
    _save(fig, cfg, "fig11_computational_cost")


def fig_errors(cfg, tabs, stats):
    rows, cands = tabs["rows"], tabs["candidates"]
    a0, q0 = stats["config"]["main_alpha"], stats["config"]["main_q"]
    d = rows[(rows.model == "gblup") & (rows.q == q0) & (rows.alpha == a0) & rows.method.isin(["cs_clip_raw", "cs_clip_pev"])].copy()
    d["regime"] = d.scheme.map(regime_of)
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7))
    bins = np.linspace(0, 1, 11)
    for ax, reg in zip(axes[:2], ("random", "shift")):
        for m in ("cs_clip_raw", "cs_clip_pev"):
            s = d[(d.regime == reg) & (d.method == m) & (d.n_sel > 0)].fdp
            ax.hist(s, bins=bins, alpha=0.6, color=COL[m], label=f"{SHORT[m]} (n={len(s)})", weights=np.ones(len(s)) / max(len(s), 1))
        ax.axvline(a0, color=INK, ls="--", lw=1)
        ax.set_xlabel("Per-replicate FDP (selections made)")
        ax.set_title(REG[reg], fontsize=7.5)
    axes[0].set_ylabel("Fraction of replicates")
    axes[0].legend(fontsize=6)
    cg = cands[cands.model == "gblup"].copy() if len(cands) else cands
    if len(cg):
        cg["regime"] = cg.scheme.map(regime_of)
        sel = cg[cg.sel_cs_clip_raw & (cg.regime == "shift")]
        data = [sel[~sel.above].rel.dropna(), sel[sel.above].rel.dropna()]
        if all(len(x) for x in data):
            bp = axes[2].boxplot(data, widths=0.5, patch_artist=True, showfliers=False)
            for p, c in zip(bp["boxes"], (ORANGE, BLUE)):
                p.set_facecolor(c)
                p.set_alpha(0.6)
            axes[2].set_xticklabels(["false discoveries", "true discoveries"], fontsize=7)
        axes[2].set_ylabel("Prediction reliability (shift, CS raw)")
    fig.tight_layout()
    _save(fig, cfg, "fig12_error_analysis")


def fig_roc(cfg, tabs):
    cands = tabs["candidates"]
    if not len(cands):
        return
    cg = cands[cands.model == "gblup"].copy()
    cg["regime"] = cg.scheme.map(regime_of)
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2))
    for j, reg in enumerate(("random", "shift")):
        s = cg[cg.regime == reg]
        if s.above.nunique() < 2:
            continue
        for lab, score, col in (("mu (raw prediction)", s.mu, BLUE), ("(mu - c)/sd (PEV-standardised)", (s.mu - s.c) / s.sd, ORANGE)):
            fpr, tpr, _ = roc_curve(s.above, score)
            pr, rc, _ = precision_recall_curve(s.above, score)
            axes[0, j].plot(fpr, tpr, color=col, lw=1.4, label=lab)
            axes[1, j].plot(rc, pr, color=col, lw=1.4)
        axes[0, j].plot([0, 1], [0, 1], color=GRAY, lw=0.8, ls=":")
        axes[0, j].set_title(REG[reg], fontsize=8)
        axes[0, j].set_xlabel("False-positive rate")
        axes[1, j].set_xlabel("Recall")
    axes[0, 0].set_ylabel("True-positive rate")
    axes[1, 0].set_ylabel("Precision")
    axes[0, 0].legend(fontsize=6.5, loc="lower right")
    fig.tight_layout()
    _save(fig, cfg, "fig13_roc_pr_pooled")


def fig_confusion(cfg, stats):
    cf = pd.DataFrame(stats.get("confusion", []))
    if not len(cf):
        return
    meths = [m for m in ("truncation", "cs_clip_raw", "cs_clip_pev") if m in set(cf.method)]
    fig, axes = plt.subplots(2, len(meths), figsize=(2.3 * len(meths), 4.4), squeeze=False)
    for i, reg in enumerate(("random", "shift")):
        for j, m in enumerate(meths):
            r = cf[(cf.regime == reg) & (cf.method == m)]
            if not len(r):
                continue
            r = r.iloc[0]
            M = np.array([[r.TN, r.FP], [r.FN, r.TP]], dtype=float)
            Mn = M / M.sum(axis=1, keepdims=True).clip(min=1)
            ax = axes[i, j]
            ax.imshow(Mn, cmap="Blues", vmin=0, vmax=1)
            for a in range(2):
                for b in range(2):
                    ax.text(b, a, f"{int(M[a, b])}\n({Mn[a, b]:.2f})", ha="center", va="center", fontsize=6.5, color="white" if Mn[a, b] > 0.55 else INK)
            ax.set_xticks([0, 1]), ax.set_xticklabels(["not selected", "selected"], fontsize=6.5)
            ax.set_yticks([0, 1]), ax.set_yticklabels(["y <= c", "y > c"], fontsize=6.5)
            ax.grid(False)
            ax.set_title(f"{SHORT[m]}\n{'random' if reg == 'random' else 'shift'}", fontsize=7)
    fig.tight_layout()
    _save(fig, cfg, "fig14_confusion")


def fig_nosel(cfg, stats):
    idx = _idx(stats, "main_gblup")
    meths = ["bayes_fdr_res", "bayes_fdr_pev", "cs_clip_raw", "cs_clip_pev", "cs_clip_learned", "cs_res_raw", "cs_res_pev", "cs_clip_raw_w", "cs_clip_pev_w"]
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    w = 0.38
    for k, reg in enumerate(("random", "shift")):
        v = [idx.get((m, reg), {}).get("p_no_selection", np.nan) for m in meths]
        ax.bar(np.arange(len(meths)) + (k - 0.5) * w, v, w * 0.92, color=(BLUE, ORANGE)[k], label=REG[reg])
    ax.set_xticks(range(len(meths)))
    ax.set_xticklabels([SHORT[m] for m in meths], rotation=35, ha="right", fontsize=6.5)
    ax.set_ylabel("Fraction of replicates with no selection")
    ax.legend(fontsize=6.5)
    fig.tight_layout()
    _save(fig, cfg, "fig15_no_selection_rate")


def fig_extension(cfg):
    import json
    f = resolve(cfg, "results") / "statistics_extension_crossfit.json"
    if not f.exists():
        return
    ext = json.loads(f.read_text())
    idx = {(r["method"], r["regime"]): r for r in ext["main"]}
    meths = ["xtrunc", "xbayes", "scs_raw", "scs_pev", "xcs_raw", "xcs_pev"]
    col = {"xtrunc": GRAY, "xbayes": AQUA, "scs_raw": "#7fb3ee", "scs_pev": "#f9ab80", "xcs_raw": BLUE, "xcs_pev": ORANGE}
    short = {"xtrunc": "Truncation", "xbayes": "Gaussian plug-in", "scs_raw": "Split CS raw", "scs_pev": "Split CS PEV", "xcs_raw": "Cross-fit CS raw", "xcs_pev": "Cross-fit CS PEV"}
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.9), sharey=True)
    for ax, (reg, key, xl) in zip(axes, (("random", "fdr", "FDR"), ("shift", "fdr", "FDR"), ("random", "power", "Power"), ("shift", "power", "Power"))):
        for y, m in enumerate(meths):
            r = idx.get((m, reg))
            if r is None:
                continue
            ax.errorbar(r[key], y, xerr=[[r[key] - r[key + "_lo"]], [r[key + "_hi"] - r[key]]], fmt="o", ms=5, color=col[m], elinewidth=1.4, capsize=2, mec="white", mew=0.8)
            ax.text(r[key + "_hi"] + 0.012, y, f"{r[key]:.2f}", va="center", fontsize=6.5, bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9))
        if key == "fdr":
            ax.axvline(ext["config"]["alpha"], color=INK, ls="--", lw=1)
        ax.set_title(("Random" if reg == "random" else "Shift"), fontsize=8)
        ax.set_xlabel(xl)
        ax.set_xlim(left=0)
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(range(len(meths)))
    axes[0].set_yticklabels([short[m] for m in meths])
    axes[0].set_ylim(len(meths) - 0.5, -0.5)
    fig.tight_layout()
    _save(fig, cfg, "fig16_extension_crossfit")


def make_figures(cfg: dict, tabs: dict, stats: dict) -> None:
    _style()
    jobs = [("workflow", lambda: fig_workflow(cfg)), ("datasets", lambda: fig_datasets(cfg, tabs)), ("fdr_methods", lambda: fig_fdr_methods(cfg, stats)),
            ("tradeoff", lambda: fig_tradeoff(cfg, stats)), ("alpha_curves", lambda: fig_alpha_curves(cfg, stats)),
            ("mechanism", lambda: fig_mechanism(cfg, stats)), ("ablation", lambda: fig_ablation(cfg, stats)), ("panels", lambda: fig_panels(cfg, stats)),
            ("targeted", lambda: fig_targeted(cfg, stats)), ("models", lambda: fig_models(cfg, stats)), ("efficiency", lambda: fig_efficiency(cfg, stats)),
            ("errors", lambda: fig_errors(cfg, tabs, stats)), ("roc", lambda: fig_roc(cfg, tabs)), ("confusion", lambda: fig_confusion(cfg, stats)),
            ("nosel", lambda: fig_nosel(cfg, stats)), ("extension", lambda: fig_extension(cfg)), ("excess", lambda: fig_excess(cfg, stats))]
    failed = []
    for name, fn in jobs:
        try:
            fn()
        except Exception:  # keep going, but never silently
            failed.append(name)
            print(f"[figure FAILED] {name}\n{traceback.format_exc()}", flush=True)
    if failed:
        raise RuntimeError(f"figures failed: {failed}")
