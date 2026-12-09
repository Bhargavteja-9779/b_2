#!/usr/bin/env python3
"""Supplementary experiment S-B: design-robustness of the main findings.

Runs (see config/robust_*.yaml; GBLUP only, 3 traits per panel, fewer replicates):
    python run_all.py --mode full --config config/robust_cal20.yaml --no-viz     # calibration fraction 0.20 (default 0.35)
    python run_all.py --mode full --config config/robust_cal50.yaml --no-viz     # calibration fraction 0.50
    python run_all.py --mode full --config config/robust_mcap30.yaml --no-viz    # candidate cap m = 30 (default 60)
    python run_all.py --mode full --config config/robust_mcap120.yaml --no-viz   # candidate cap m = 120
    python run_all.py --mode full --config config/robust_dup095.yaml --no-viz    # duplicate-genotype threshold 0.95 (default 0.98)
This script then tabulates FDR / power / P(no selection) of the key methods at the primary operating point next to the main run
restricted to the same panels and traits: supplementary/S4_design_robustness.csv (+ .md)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import pandas as pd  # noqa: E402

from csel.config import load_config, resolve  # noqa: E402
from csel.statistics.analysis import UNIT, unit_table  # noqa: E402
from csel.training.collect import collect  # noqa: E402

DESIGNS = {"main (cal 0.35, m 60, dup 0.98)": None, "cal_frac 0.20": "robust_cal20", "cal_frac 0.50": "robust_cal50", "m_cap 30": "robust_mcap30",
           "m_cap 120": "robust_mcap120", "dup threshold 0.95": "robust_dup095"}
METHODS = ["truncation", "bayes_fdr_pev", "ucp_clip_raw", "cs_clip_raw", "cs_clip_pev", "cs_clip_learned"]


def summarise(rows: pd.DataFrame, a0: float, q0: float, restrict: pd.DataFrame | None) -> pd.DataFrame:
    u = unit_table(rows, "gblup", a0, q0)
    if restrict is not None:
        u = u.merge(restrict[["panel", "trait"]].drop_duplicates(), on=["panel", "trait"])
    out = []
    for (reg, meth), s in u[u.method.isin(METHODS)].groupby(["regime", "method"]):
        out.append(dict(regime=reg, method=meth, units=len(s), fdr=s.fdr.mean(), power=s.power.mean(), p_none=s.p_none.mean(), bound=s.bound.mean()))
    return pd.DataFrame(out)


def main() -> None:
    main_cfg = load_config("config/default.yaml")
    a0, q0 = main_cfg["selection"]["main_alpha"], main_cfg["selection"]["main_q"]
    main_rows = pd.read_csv(resolve(main_cfg, "results") / "raw_results.csv")
    allrows = []
    ref_traits = None
    for label, name in DESIGNS.items():
        if name is None:
            continue
        cfg = load_config(f"config/{name}.yaml")
        rdir = resolve(cfg, "results")
        if not (rdir / "raw_tasks").exists():
            print(f"[skip] {label}: no results at {rdir}")
            continue
        rows = collect(cfg)["rows"]
        ref_traits = rows[["panel", "trait"]].drop_duplicates() if ref_traits is None else pd.concat([ref_traits, rows[["panel", "trait"]]]).drop_duplicates()
        allrows.append(summarise(rows, a0, q0, None).assign(design=label))
    if ref_traits is None:
        raise SystemExit("no robustness results found")
    allrows.insert(0, summarise(main_rows, a0, q0, ref_traits).assign(design=list(DESIGNS)[0]))
    res = pd.concat(allrows)[["design", "regime", "method", "units", "fdr", "power", "p_none", "bound"]].round(3)
    sup = resolve(main_cfg, "supplementary")
    sup.mkdir(parents=True, exist_ok=True)
    res.to_csv(sup / "S4_design_robustness.csv", index=False)
    (sup / "S4_design_robustness.md").write_text(res.to_markdown(index=False))
    print(res.to_string(index=False))


if __name__ == "__main__":
    main()
