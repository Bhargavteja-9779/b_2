"""Density-ratio (covariate-shift) weights from genomic PCs: w(x) = p_test(x) / p_cal(x), estimated by a probabilistic
classifier that separates calibration from candidate lines. Uses features only (no labels)."""
from __future__ import annotations

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


def density_ratio_weights(pcs_cal: np.ndarray, pcs_test: np.ndarray, clip: tuple[float, float]):
    k = min(10, pcs_cal.shape[1])
    X = np.vstack([pcs_cal[:, :k], pcs_test[:, :k]])
    y = np.r_[np.zeros(len(pcs_cal)), np.ones(len(pcs_test))]
    Xs = StandardScaler().fit_transform(X)
    clf = LogisticRegression(C=1.0, max_iter=500).fit(Xs, y)
    p = np.clip(clf.predict_proba(Xs)[:, 1], 1e-6, 1 - 1e-6)
    ratio = p / (1 - p) * (len(pcs_cal) / len(pcs_test))
    ratio = np.clip(ratio, *clip)
    return ratio[: len(pcs_cal)], ratio[len(pcs_cal):]
