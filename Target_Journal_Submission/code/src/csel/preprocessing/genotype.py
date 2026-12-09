"""Genotype preprocessing. NOTHING in this module touches phenotypes (no label leakage)."""
from __future__ import annotations

import numpy as np
from scipy.sparse.linalg import eigsh
from sklearn.cluster import KMeans


def harmonize_dosage(M: np.ndarray) -> np.ndarray:
    """Linearly map every marker column to the [0, 2] dosage scale (handles {0,2}, {0,1,2}, {-2,0,2})."""
    M = M.astype(np.float32, copy=True)
    lo = np.nanmin(M, axis=0)
    hi = np.nanmax(M, axis=0)
    span = np.where(hi > lo, hi - lo, 1.0)
    return 2.0 * (M - lo) / span


def impute(M: np.ndarray, groups: np.ndarray | None = None) -> np.ndarray:
    """Mean-impute missing dosages; within-group mean first (e.g. RIL family), global mean as fallback."""
    M = M.copy()
    gmean = np.nanmean(M, axis=0)
    gmean = np.where(np.isnan(gmean), 0.0, gmean)
    if groups is not None:
        for g in np.unique(groups):
            idx = np.where(groups == g)[0]
            sub = M[idx]
            with np.errstate(all="ignore"):
                m = np.nanmean(sub, axis=0)
            m = np.where(np.isnan(m), gmean, m)
            bad = np.isnan(sub)
            sub[bad] = np.broadcast_to(m, sub.shape)[bad]
            M[idx] = sub
    bad = np.isnan(M)
    if bad.any():
        M[bad] = np.broadcast_to(gmean, M.shape)[bad]
    return M


def filter_markers(M: np.ndarray, min_maf: float = 0.01) -> tuple[np.ndarray, np.ndarray]:
    """Drop (near-)monomorphic markers; return filtered matrix and kept column indices."""
    p = M.mean(axis=0) / 2.0
    maf = np.minimum(p, 1 - p)
    keep = np.where(maf >= min_maf)[0]
    return M[:, keep], keep


def stride_subsample(n_cols: int, max_cols: int) -> np.ndarray:
    """Deterministic strided column subset (documented in the paper; no randomness)."""
    if n_cols <= max_cols:
        return np.arange(n_cols)
    step = int(np.ceil(n_cols / max_cols))
    return np.arange(0, n_cols, step)


def grm(M: np.ndarray) -> np.ndarray:
    """Genomic relationship matrix G = ZZ'/mean(diag(ZZ')), Z = column-centred dosages (VanRaden-type scaling)."""
    Z = M - M.mean(axis=0, keepdims=True)
    G = (Z @ Z.T).astype(np.float64)
    G /= np.mean(np.diag(G))
    return G


def top_pcs(G: np.ndarray, k: int = 10) -> np.ndarray:
    """Top-k principal-component scores of the genomic relationship matrix."""
    k = min(k, G.shape[0] - 2)
    w, V = eigsh(G, k=k, which="LA")
    order = np.argsort(w)[::-1]
    w, V = w[order], V[:, order]
    return V * np.sqrt(np.maximum(w, 0.0))


def duplicate_groups(G: np.ndarray, threshold: float) -> np.ndarray:
    """Union-find groups of lines whose genomic correlation exceeds ``threshold`` (identical / clonal genotypes)."""
    n = G.shape[0]
    d = np.sqrt(np.clip(np.diag(G), 1e-12, None))
    R = G / d[:, None] / d[None, :]
    parent = np.arange(n)

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    ii, jj = np.where(np.triu(R, 1) >= threshold)
    for a, b in zip(ii, jj):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    roots = np.array([find(i) for i in range(n)])
    _, lab = np.unique(roots, return_inverse=True)
    return lab


def cluster_groups(pcs: np.ndarray, k: int, seed: int) -> np.ndarray:
    """Label-free population-structure clusters (k-means on genomic PCs; fixed seed)."""
    km = KMeans(n_clusters=k, n_init=10, random_state=seed)
    return km.fit_predict(pcs[:, : min(10, pcs.shape[1])])
