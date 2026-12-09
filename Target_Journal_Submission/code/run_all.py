#!/usr/bin/env python3
"""Reproduce the whole study.

    python run_all.py --mode quick     # pipeline verification on 2 small panels (minutes; NOT a scientific result)
    python run_all.py --mode full      # complete experiment described in the manuscript

Steps: (1) download + verify data, build cached panel contexts  (2) run all tasks (resumable)  (3) collect tidy tables
       (4) statistics  (5) tables  (6) figures  (7) environment / provenance log.
Every number in the manuscript is read from files produced here (results/*.json|csv, tables/*.csv)."""
from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from csel.config import get_device, load_config, resolve, set_global_seed  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["quick", "full"], default="quick")
    ap.add_argument("--config", default=None, help="override config path")
    ap.add_argument("--only", nargs="*", default=None, help="restrict to some panels")
    ap.add_argument("--skip-run", action="store_true", help="reuse existing raw task files (re-analyse only)")
    ap.add_argument("--from-tables", action="store_true", help="re-analyse from the committed tidy tables (raw_results.csv.gz etc.) instead of the per-task files; implies --skip-run")
    ap.add_argument("--jobs", type=int, default=None)
    ap.add_argument("--no-viz", action="store_true", help="skip tables and figures (robustness runs)")
    ap.add_argument("--ext", action="store_true", help="also run the exploratory cross-fit extension (config extensions.crossfit)")
    ap.add_argument("--ext-only", action="store_true", help="run only the extension (main results must exist)")
    a = ap.parse_args()
    cfg = load_config(a.config or ("config/quick.yaml" if a.mode == "quick" else "config/default.yaml"))
    if a.from_tables:
        a.skip_run = True
    if a.jobs:
        cfg["runtime"]["n_jobs"] = a.jobs
    set_global_seed(cfg["seed"])
    for k in ("results", "figures", "tables", "supplementary"):
        resolve(cfg, k).mkdir(parents=True, exist_ok=True)
    res_dir = resolve(cfg, "results")
    (res_dir / "experiment_logs").mkdir(exist_ok=True)
    t0 = time.time()
    prov = dict(mode=a.mode, device=get_device(), python=platform.python_version(), platform=platform.platform(),
                started=time.strftime("%Y-%m-%d %H:%M:%S"), config=cfg.get("_config_path"))
    try:
        prov["git_commit"] = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        prov["git_commit"] = None
    import numpy, pandas, scipy, sklearn, torch, xgboost
    prov["versions"] = dict(numpy=numpy.__version__, pandas=pandas.__version__, scipy=scipy.__version__,
                            sklearn=sklearn.__version__, torch=torch.__version__, xgboost=xgboost.__version__)

    from csel.training.runner import run_all_tasks
    from csel.training.collect import collect, load_collected
    from csel.statistics.analysis import run_statistics, save_statistics

    if not a.skip_run and not a.ext_only:
        print("== running tasks", flush=True)
        prov["run"] = run_all_tasks(cfg, only=a.only)
    if (a.ext or a.ext_only) and cfg.get("extensions", {}).get("crossfit", {}).get("enabled"):
        from csel.training.extensions import collect_ext, run_ext_tasks
        from csel.statistics.analysis import run_ext_statistics
        if not a.skip_run:
            print("== running extension tasks", flush=True)
            prov["run_ext"] = run_ext_tasks(cfg, only=a.only)
        rows_ext, _ = collect_ext(cfg)
        ext = run_ext_statistics(rows_ext, cfg)
        ext.pop("_unit").to_csv(res_dir / "unit_table_extension_crossfit.csv", index=False)
        (res_dir / "statistics_extension_crossfit.json").write_text(json.dumps(ext, indent=1, default=float))
        print("== extension statistics saved", flush=True)
        if a.ext_only:
            return
    print("== collecting", flush=True)
    tabs = load_collected(cfg) if a.from_tables else collect(cfg)
    print({k: v.shape for k, v in tabs.items()}, flush=True)
    print("== statistics", flush=True)
    stats = run_statistics(tabs["rows"], tabs["task"], tabs["ranking"], tabs["candidates"], cfg)
    save_statistics(stats, res_dir)
    (res_dir / "metrics.json").write_text(json.dumps(
        {"main_gblup": stats["main_gblup"], "main_xgb": stats.get("main_xgb"), "main_mlp": stats.get("main_mlp")}, indent=1, default=float))
    try:
        if a.no_viz:
            raise ModuleNotFoundError("visualization skipped (--no-viz)")
        from csel.visualization.tables import make_tables
        from csel.visualization.figures import make_figures
        print("== tables", flush=True)
        make_tables(cfg, tabs, stats)
        print("== figures", flush=True)
        make_figures(cfg, tabs, stats)
    except ModuleNotFoundError as e:
        print("[warn] visualization modules not available:", e)
    prov["seconds_total"] = time.time() - t0
    (res_dir / "experiment_logs" / f"provenance_{a.mode}.json").write_text(json.dumps(prov, indent=1))
    print(f"done in {prov['seconds_total']:.0f}s")


if __name__ == "__main__":
    main()
