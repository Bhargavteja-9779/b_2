"""Typed accessor for every number quoted in the manuscript (reads the machine-generated result files only)."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


class Numbers:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.stats = json.loads((self.root / "results" / "statistics.json").read_text())
        self.cfg_a, self.cfg_q = self.stats["config"]["main_alpha"], self.stats["config"]["main_q"]
        self.tab = lambda n: pd.read_csv(self.root / "tables" / f"{n}.csv")
        self.sup = self.root / "supplementary"
        self._main = {}
        for k in ("main_gblup", "main_xgb", "main_mlp"):
            for r in self.stats.get(k) or []:
                self._main[(r["model"], r["method"], r["regime"])] = r
        import yaml
        self.cfg = yaml.safe_load((self.root / "code" / "config" / "default.yaml").read_text())
        self.m_cap = self.cfg["split"]["m_cap"]
        td = pd.read_csv(self.root / "results" / "task_diagnostics.csv", usecols=["panel", "model"])
        self.n_tasks = int((td.model == "gblup").sum())
        sk = self.root / "results" / "skipped_diagnostics.csv"
        self.n_skipped = max(0, sum(1 for _ in open(sk)) - 1) if sk.exists() else 0
        rc = self.root / "REVIEW" / "review_checks.json"
        self.rc = json.loads(rc.read_text()) if rc.exists() else None
        lk = self.root / "results" / "leakage_check.json"
        self.leak = json.loads(lk.read_text()) if lk.exists() else None
        pv = self.root / "results" / "prevalence_check_summary.json"
        self.prev = json.loads(pv.read_text()) if pv.exists() else None
        self.prim = {r["name"].split(" ")[0]: r for r in self.stats["primary_comparisons"]}
        self.sec = {r["name"]: r for r in self.stats["secondary_comparisons"]}

    # ---- main table cells
    def m(self, method: str, regime: str, model: str = "gblup") -> dict:
        return self._main[(model, method, regime)]

    def fdr(self, method, regime, model="gblup", nd=2):
        return f"{self.m(method, regime, model)['fdr']:.{nd}f}"

    def ci(self, method, regime, key="fdr", model="gblup", nd=2):
        r = self.m(method, regime, model)
        return f"{r[key]:.{nd}f} (95% CI {r[key + '_lo']:.{nd}f}–{r[key + '_hi']:.{nd}f})"

    def val(self, method, regime, key, model="gblup", nd=2):
        v = self.m(method, regime, model)[key]
        return "n/a" if v is None else f"{v:.{nd}f}"

    def pct(self, method, regime, key, model="gblup", nd=0):
        return f"{100 * self.m(method, regime, model)[key]:.{nd}f}%"

    # ---- tests
    def test(self, cid: str, nd=3) -> str:
        t = self.prim[cid]
        return f"{t['mean_diff']:+.{nd}f} (95% CI {t['diff_ci_lo']:+.{nd}f} to {t['diff_ci_hi']:+.{nd}f}; Holm-adjusted p = {self._p(t['p_holm'])}; n = {t['n_units']} units)"

    @staticmethod
    def _p(p):
        return "<0.001" if p < 0.001 else f"{p:.3f}"

    def sectest(self, name: str, nd=3) -> str:
        t = self.sec[name]
        return f"{t['mean_diff']:+.{nd}f} (95% CI {t['diff_ci_lo']:+.{nd}f} to {t['diff_ci_hi']:+.{nd}f}; uncorrected p = {self._p(t['p_wilcoxon'])}; n = {t['n_units']} units)"
