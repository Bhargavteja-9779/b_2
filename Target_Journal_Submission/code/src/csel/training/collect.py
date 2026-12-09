"""Collect per-task JSON files into tidy tables (machine-readable inputs for statistics, figures and manuscript numbers)."""
from __future__ import annotations

import gzip
import json
from pathlib import Path

import pandas as pd

from ..config import resolve


def collect(cfg: dict) -> dict[str, pd.DataFrame]:
    raw = resolve(cfg, "results") / "raw_tasks"
    rows, diag, skipped = [], [], []
    for f in sorted(raw.rglob("*.json.gz")):
        with gzip.open(f, "rt") as fh:
            r = json.load(fh)
        if r.get("skipped"):
            skipped.append({k: v for k, v in r.items() if k not in ("rows", "diag")})
            continue
        rows += r["rows"]
        diag += r["diag"]
    df = pd.DataFrame(rows)
    dg = pd.DataFrame(diag)
    out = {
        "rows": df,
        "task": dg[dg.kind == "task"].dropna(axis=1, how="all").reset_index(drop=True),
        "ranking": dg[dg.kind == "ranking"].dropna(axis=1, how="all").reset_index(drop=True),
        "candidates": dg[dg.kind == "candidate"].dropna(axis=1, how="all").reset_index(drop=True),
        "skipped": pd.DataFrame(skipped),
    }
    cand = out["candidates"]
    for c in [c for c in cand.columns if c == "above" or c.startswith("sel_")]:
        cand[c] = cand[c].astype(bool)
    res = resolve(cfg, "results")
    res.mkdir(parents=True, exist_ok=True)
    out["rows"].to_csv(res / "raw_results.csv", index=False)           # manifest name: results/raw_results.csv (plain text, git-ignored: > 100 MB)
    out["rows"].to_csv(res / "raw_results.csv.gz", index=False, compression="gzip")   # committed copy of the same table
    for k in ("task", "ranking", "skipped"):
        out[k].to_csv(res / f"{k}_diagnostics.csv", index=False)
    out["candidates"].to_csv(res / "candidates.csv.gz", index=False)
    return out


def load_collected(cfg: dict) -> dict[str, pd.DataFrame]:
    """Re-load the committed tidy tables (raw_results.csv.gz, *_diagnostics.csv, candidates.csv.gz) instead of the git-ignored per-task files, so that the statistics,
    tables and figures can be regenerated from a fresh clone (``run_all.py --from-tables``)."""
    res = resolve(cfg, "results")
    rd = lambda name, **kw: pd.read_csv(res / name, low_memory=False, **kw)
    out = {"rows": rd("raw_results.csv.gz"), "task": rd("task_diagnostics.csv"), "ranking": rd("ranking_diagnostics.csv"), "candidates": rd("candidates.csv.gz")}
    try:
        out["skipped"] = rd("skipped_diagnostics.csv")
    except Exception:           # an empty file (nothing skipped)
        out["skipped"] = pd.DataFrame()
    for k in ("rows", "task", "ranking", "candidates"):
        if "group" in out[k].columns:
            out[k]["group"] = out[k]["group"].astype(str)
    cand = out["candidates"]
    for c in [c for c in cand.columns if c == "above" or c.startswith("sel_")]:
        cand[c] = cand[c].astype(bool)
    return out
