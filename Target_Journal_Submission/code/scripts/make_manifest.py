#!/usr/bin/env python3
"""Writes SUBMISSION_MANIFEST.md (top level of the package): required-file checklist with sizes and SHA-256 of the deliverables.

Run last, after all builds:  python code/scripts/make_manifest.py
The script only reports; it never edits a deliverable. A missing required item is listed as MISSING and the script exits with status 1."""
from __future__ import annotations

import hashlib
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REQUIRED = {
    "journal_selection": ["selected_journal.md", "journal_comparison.md", "journal_verification.md"],
    "manuscript": ["Final_Manuscript.docx", "Final_Manuscript.pdf", "cover_letter.docx"],
    "code": ["src", "experiments", "tests", "run_all.py", "requirements.txt", "README.md"],
    "results": ["raw_results.csv", "metrics.json", "statistics.json", "experiment_logs"],
    "figures": [],
    "tables": [],
    "supplementary": ["Supplementary_Material.docx"],
    "REVIEW": [f"review_{i:02d}.md" for i in range(1, 11)] + ["final_audit.md", "rejection_risk_report.md"],
}


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def size(p: Path) -> str:
    n = sum(f.stat().st_size for f in p.rglob("*") if f.is_file()) if p.is_dir() else p.stat().st_size
    return f"{n / 1024:,.0f} KiB" if n < 1 << 20 else f"{n / (1 << 20):,.1f} MiB"


def main() -> int:
    lines = ["# Submission package manifest", "", f"Generated {date.today().isoformat()} by `code/scripts/make_manifest.py`. "
             "Hashes identify the exact deliverables that were audited; regenerate after any rebuild.", ""]
    missing = []
    for folder, items in REQUIRED.items():
        d = ROOT / folder
        lines += [f"## {folder}/", ""]
        if not d.exists():
            lines += ["- **MISSING folder**", ""]
            missing.append(folder)
            continue
        lines += ["| Item | Present | Size | SHA-256 (files) |", "|---|---|---|---|"]
        for it in items:
            p = d / it
            if p.exists():
                lines.append(f"| `{it}` | yes | {size(p)} | {'`' + sha(p)[:16] + '…`' if p.is_file() else '(directory)'} |")
            else:
                lines.append(f"| `{it}` | **MISSING** | | |")
                missing.append(f"{folder}/{it}")
        extra = sorted(x.name for x in d.iterdir() if x.name not in items and not x.name.startswith((".", "__")))
        if folder in ("figures", "tables"):
            lines.append(f"| ({len(extra)} files) | yes | {size(d)} | |")
        elif extra:
            lines.append(f"| other: {', '.join('`' + e + '`' for e in extra[:25])}{' …' if len(extra) > 25 else ''} | yes | | |")
        lines.append("")
    lines += ["## Status", "", "All required items present." if not missing else "Missing: " + ", ".join(missing), ""]
    (ROOT / "SUBMISSION_MANIFEST.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines[-3:]))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
