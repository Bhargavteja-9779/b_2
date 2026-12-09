"""Panel loaders: harmonised genotype matrices, trait tables and (natural or label-free) group structure."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

from ..config import per_dataset, resolve
from ..preprocessing import genotype as gt
from .download import ensure_easygese, ensure_soynam

EASYGESE = {  # name -> (X file, Y file, species, description)
    "bean": ("beanX.csv", "beanY.csv", "Phaseolus vulgaris (common bean)", "diversity panel"),
    "lentil": ("lentilX.csv", "lentilY.csv", "Lens culinaris (lentil)", "diversity panel"),
    "rice": ("riceX.csv", "riceY.csv", "Oryza sativa (rice)", "Rice Diversity Panel"),
    "soybean": ("soybeanX.csv", "soybeanY.csv", "Glycine max (soybean)", "germplasm accessions"),
    "wheat": ("wheatGX.csv", "wheatGY.csv", "Triticum aestivum (wheat)", "breeding / diversity lines"),
    "pine": ("pineX.csv", "pineY.csv", "Pinus taeda (loblolly pine)", "clonal trees"),
    "maize": ("maizeX.csv", "maizeY.csv", "Zea mays (maize)", "testcross hybrids (G2F-type)"),
}


@dataclass
class Panel:
    name: str
    species: str
    ids: np.ndarray
    M: np.ndarray                      # (n, p) dosage matrix in [0,2], imputed, filtered (used for the GRM)
    traits: pd.DataFrame               # (n, T) selected traits (NaN allowed)
    groups: dict[str, np.ndarray] = field(default_factory=dict)   # label vectors keyed by structure type
    meta: dict = field(default_factory=dict)

    @property
    def n(self) -> int:
        return self.M.shape[0]


def select_traits(Y: pd.DataFrame, k: int, min_complete: float, min_unique: int) -> list[str]:
    """First ``k`` columns (file order) with >= min_complete non-missing values and >= min_unique distinct values."""
    chosen = []
    for c in Y.columns:
        col = Y[c]
        if col.notna().mean() >= min_complete and col.nunique() >= min_unique:
            chosen.append(c)
        if len(chosen) == k:
            break
    return chosen


def _read_x_strided(path: Path, max_cols: int, chunk_rows: int = 400) -> pd.DataFrame:
    """Read a (possibly huge) genotype CSV keeping a strided subset of marker columns."""
    head = pd.read_csv(path, nrows=0, index_col=0)
    n_cols = head.shape[1]
    keep = gt.stride_subsample(n_cols, max_cols)
    cols = [head.columns[i] for i in keep]
    parts = []
    for chunk in pd.read_csv(path, index_col=0, usecols=[0] + [int(i) + 1 for i in keep], chunksize=chunk_rows,
                             dtype={c: "float32" for c in cols}):
        parts.append(chunk)
    return pd.concat(parts)


def load_panel(cfg: dict, name: str) -> Panel:
    data_dir = resolve(cfg, "data")
    dcfg = cfg["data"]
    k = per_dataset(dcfg["max_traits"], name)
    max_grm = per_dataset(dcfg["max_markers_grm"], name)
    if name == "soynam":
        return _load_soynam(cfg, data_dir, k, max_grm)
    xf, yf, species, desc = EASYGESE[name]
    px, py = ensure_easygese(cfg, data_dir, [xf, yf])
    X = _read_x_strided(px, max_grm) if name == "maize" else pd.read_csv(px, index_col=0)
    Y = pd.read_csv(py, index_col=0)
    common = X.index.intersection(Y.index)
    X, Y = X.loc[common], Y.loc[common]
    M = gt.harmonize_dosage(X.values.astype(np.float32))
    if name != "maize" and M.shape[1] > max_grm:
        M = M[:, gt.stride_subsample(M.shape[1], max_grm)]
    M = gt.impute(M)
    M, _ = gt.filter_markers(M)
    traits = select_traits(Y, k, dcfg["min_complete"], dcfg["min_unique"])
    groups: dict[str, np.ndarray] = {}
    if name == "maize":  # natural half-sib structure: second token of the hybrid id is the tester parent
        groups["tester"] = np.array([i.split("/")[1] if "/" in i else "NA" for i in Y.index])
    return Panel(name, species, np.array(Y.index), M, Y[traits].copy(), groups,
                 dict(description=desc, source="EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0)",
                      n_markers_raw=int(X.shape[1])))


def _load_soynam(cfg: dict, data_dir: Path, k: int, max_grm: int) -> Panel:
    import pyreadr

    rdata = ensure_soynam(cfg, data_dir)
    r = pyreadr.read_r(str(rdata))
    gen, dl = r["gen.qa"], r["data.line.qa"].copy()
    dl["strain"] = dl["strain"].astype(str)
    dl["environ"] = dl["environ"].astype(str)
    gen.index = gen.index.astype(str)
    lines = sorted(set(dl["strain"]) & set(gen.index))
    fam = dl.drop_duplicates("strain").set_index("strain").loc[lines, "family"].astype(int).values
    traits = {}
    for t in ["yield", "protein", "oil", "size"][:k]:
        d = dl[["strain", "environ", t]].dropna()
        d = d[d["strain"].isin(lines)]
        d[t] = d[t] - d.groupby("environ")[t].transform("mean")        # environment-mean centring
        traits[t] = d.groupby("strain")[t].mean()                       # line mean across environments
    Y = pd.DataFrame(traits).reindex(lines)
    Y.insert(0, "family", fam)
    G = gen.loc[lines]
    M = gt.harmonize_dosage(G.values.astype(np.float32))
    M = M[:, gt.stride_subsample(M.shape[1], max_grm)]
    M = gt.impute(M, groups=fam)                                        # within-family mean imputation
    M, _ = gt.filter_markers(M)
    return Panel("soynam", "Glycine max (soybean NAM)", np.array(lines), M, Y.drop(columns="family"),
                 {"family": fam},
                 dict(description="SoyNAM RIL families (quality-assured release)", source="CRAN SoyNAM 1.6.2 (GPL-3)",
                      n_markers_raw=int(G.shape[1])))
