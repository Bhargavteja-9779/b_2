"""Checksum-verified download of the public datasets (EasyGeSe on Zenodo, SoyNAM on CRAN)."""
from __future__ import annotations

import hashlib
import json
import sys
import tarfile
import urllib.request
from pathlib import Path

from ..config import CODE_ROOT

ZENODO_FILE = "https://zenodo.org/records/{rec}/files/{name}?download=1"


def _hash(path: Path, algo: str) -> str:
    h = hashlib.new(algo)
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _fetch(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "csel-reproduction/1.0"})
    with urllib.request.urlopen(req, timeout=600) as r, open(tmp, "wb") as fh:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            fh.write(chunk)
    tmp.rename(dest)


def ensure_easygese(cfg: dict, data_dir: Path, names: list[str]) -> list[Path]:
    """Download EasyGeSe files (CC-BY-4.0, doi:10.5281/zenodo.15348871) and verify the Zenodo MD5."""
    md5 = json.loads((CODE_ROOT / "config" / "easygese_md5.json").read_text())
    out = []
    for name in names:
        dest = data_dir / "easygese" / name
        want = md5[name].split(":", 1)[1]
        if not dest.exists() or _hash(dest, "md5") != want:
            print(f"[download] {name}", file=sys.stderr, flush=True)
            _fetch(ZENODO_FILE.format(rec=cfg["data"]["easygese_zenodo_record"], name=name), dest)
            got = _hash(dest, "md5")
            if got != want:
                raise RuntimeError(f"MD5 mismatch for {name}: {got} != {want}")
        out.append(dest)
    return out


def ensure_soynam(cfg: dict, data_dir: Path) -> Path:
    """Download SoyNAM_1.6.2 (GPL-3, CRAN) and unpack ``soybase.RData``; verify the tarball SHA-256."""
    tgz = data_dir / "soynam" / "SoyNAM_1.6.2.tar.gz"
    want = cfg["data"]["soynam_sha256"]
    if not tgz.exists() or _hash(tgz, "sha256") != want:
        print("[download] SoyNAM_1.6.2.tar.gz", file=sys.stderr, flush=True)
        _fetch(cfg["data"]["soynam_cran_url"], tgz)
        if _hash(tgz, "sha256") != want:
            raise RuntimeError("SHA-256 mismatch for SoyNAM tarball")
    rdata = data_dir / "soynam" / "SoyNAM" / "data" / "soybase.RData"
    if not rdata.exists():
        with tarfile.open(tgz) as tf:
            tf.extractall(data_dir / "soynam", filter="data")
    return rdata
