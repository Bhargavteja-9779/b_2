"""Learned per-line error-scale ("difficulty") model, the standard normalised-conformal competitor to PEV.

Target  : |leave-one-out residual| of the GBLUP model, available in closed form for the proper-training set.
Features: leave-self-out mean and max genomic relationship to the proper-training set, top genomic PCs.
The model is fitted on proper-training lines only; calibration and candidate lines are never used."""
from __future__ import annotations

import numpy as np
from sklearn.ensemble import GradientBoostingRegressor


def relatedness_features(G_rows_train: np.ndarray, self_cols: np.ndarray | None, pcs: np.ndarray) -> np.ndarray:
    """G_rows_train: (m, n_train) relationships of m lines to the proper-training lines.
    ``self_cols[i]`` is the column of line i itself (or -1) so that self-relatedness is excluded."""
    G = G_rows_train.copy()
    if self_cols is not None:
        for i, c in enumerate(self_cols):
            if c >= 0:
                G[i, c] = np.nan
    mean_rel = np.nanmean(G, axis=1)
    max_rel = np.nanmax(G, axis=1)
    return np.column_stack([mean_rel, max_rel, pcs[:, :5]])


class LearnedScale:
    def __init__(self, seed: int):
        self.reg = GradientBoostingRegressor(n_estimators=100, max_depth=3, learning_rate=0.05, subsample=0.8,
                                             random_state=seed)
        self.floor = 1e-6

    def fit(self, feats: np.ndarray, abs_resid: np.ndarray) -> "LearnedScale":
        self.reg.fit(feats, abs_resid)
        self.floor = 0.1 * float(np.median(abs_resid)) + 1e-9
        return self

    def scale(self, feats: np.ndarray) -> np.ndarray:
        return np.maximum(self.reg.predict(feats), self.floor)
