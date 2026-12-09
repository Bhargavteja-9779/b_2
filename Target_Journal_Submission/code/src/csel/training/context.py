"""Per-panel cached context: GRM, PCs, duplicate groups, label-free clusters, ML marker matrix, trait table."""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from ..config import per_dataset, resolve, task_seed
from ..data.loaders import load_panel
from ..preprocessing import genotype as gt


@dataclass
class Context:
    name: str
    species: str
    ids: np.ndarray
    G: np.ndarray            # memory-mapped float32 (n, n)
    pcs: np.ndarray
    dup: np.ndarray
    Xml: np.ndarray          # (n, <=max_markers_ml) float32
    Y: pd.DataFrame
    groups: dict[str, np.ndarray]
    meta: dict


def _key(cfg: dict, name: str) -> str:
    d = cfg["data"]
    blob = json.dumps([name, per_dataset(d["max_markers_grm"], name), d["max_markers_ml"], d["dup_corr_threshold"],
                       cfg["split"]["n_clusters"], per_dataset(d["max_traits"], name), d["min_complete"], d["min_unique"],
                       cfg["seed"]], sort_keys=True)
    return hashlib.sha1(blob.encode()).hexdigest()[:10]


def build_context(cfg: dict, name: str) -> Context:
    cdir = resolve(cfg, "cache") / f"{name}_{_key(cfg, name)}"
    done = cdir / "DONE"
    if not done.exists():
        cdir.mkdir(parents=True, exist_ok=True)
        panel = load_panel(cfg, name)
        G = gt.grm(panel.M)
        pcs = gt.top_pcs(G, 10)
        dup = gt.duplicate_groups(G, cfg["data"]["dup_corr_threshold"])
        clusters = gt.cluster_groups(pcs, cfg["split"]["n_clusters"], task_seed(cfg["seed"], name, "kmeans"))
        cols = gt.stride_subsample(panel.M.shape[1], cfg["data"]["max_markers_ml"])
        np.save(cdir / "G.npy", G.astype(np.float32))
        np.save(cdir / "pcs.npy", pcs)
        np.save(cdir / "dup.npy", dup)
        np.save(cdir / "Xml.npy", panel.M[:, cols].astype(np.float32))
        np.save(cdir / "ids.npy", panel.ids.astype(str))
        groups = dict(panel.groups)
        groups["cluster"] = clusters.astype(str)
        np.savez(cdir / "groups.npz", **{k: v.astype(str) for k, v in groups.items()})
        panel.traits.to_csv(cdir / "traits.csv")
        meta = dict(panel.meta, species=panel.species, n=int(panel.n), n_markers_grm=int(panel.M.shape[1]),
                    n_markers_ml=int(len(cols)), n_dup_groups=int(dup.max() + 1),
                    n_lines_in_dup_groups=int(np.sum(np.bincount(dup)[dup] > 1)))
        (cdir / "meta.json").write_text(json.dumps(meta, indent=1))
        done.write_text("ok")
    groups = {k: v for k, v in np.load(cdir / "groups.npz").items()}
    meta = json.loads((cdir / "meta.json").read_text())
    return Context(name, meta["species"], np.load(cdir / "ids.npy"), np.load(cdir / "G.npy", mmap_mode="r"),
                   np.load(cdir / "pcs.npy"), np.load(cdir / "dup.npy"), np.load(cdir / "Xml.npy"),
                   pd.read_csv(cdir / "traits.csv", index_col=0), groups, meta)
