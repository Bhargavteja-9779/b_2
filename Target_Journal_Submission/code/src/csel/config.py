"""Configuration loading, deterministic seeding and hardware detection."""
from __future__ import annotations

import copy
import hashlib
import os
import random
from pathlib import Path
from typing import Any

import numpy as np
import yaml

CODE_ROOT = Path(__file__).resolve().parents[2]


def _deep_update(base: dict, upd: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in upd.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_update(out[k], v)
        else:
            out[k] = v
    return out


def load_config(path: str | os.PathLike) -> dict[str, Any]:
    """Load a YAML configuration; a ``base:`` key inherits another file in the same folder."""
    path = Path(path)
    if not path.is_absolute():
        path = CODE_ROOT / path
    cfg = yaml.safe_load(path.read_text())
    if "base" in cfg:
        base = load_config(path.parent / cfg.pop("base"))
        cfg = _deep_update(base, cfg)
    cfg["_config_path"] = str(path)
    return cfg


def per_dataset(spec: dict, name: str):
    """Look up a per-dataset value with a ``default`` fallback."""
    return spec.get(name, spec["default"])


def resolve(cfg: dict, key: str) -> Path:
    p = Path(cfg["paths"][key])
    return p if p.is_absolute() else (CODE_ROOT / p).resolve()


def task_seed(base_seed: int, *key) -> int:
    """Deterministic 31-bit seed derived from the task key (never from results)."""
    h = hashlib.sha1((str(base_seed) + "|" + "|".join(map(str, key))).encode()).hexdigest()
    return int(h[:8], 16) % (2**31 - 1)


def set_global_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed % (2**32 - 1))
    try:
        import torch

        torch.manual_seed(seed)
    except Exception:  # pragma: no cover
        pass


def get_device() -> str:
    """Return 'cuda', 'mps' or 'cpu' (auto-detected; nothing assumes an NVIDIA GPU)."""
    try:
        import torch

        if torch.cuda.is_available():
            return "cuda"
        if getattr(torch.backends, "mps", None) is not None and torch.backends.mps.is_available():
            return "mps"
    except Exception:  # pragma: no cover
        pass
    return "cpu"
