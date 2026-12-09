"""Evaluation metrics for selection decisions and for ranking quality."""
from __future__ import annotations

import numpy as np
from scipy.stats import pearsonr
from sklearn.metrics import average_precision_score, roc_auc_score


def selection_metrics(sel: np.ndarray, truth_pos: np.ndarray) -> dict:
    """sel: advanced candidates; truth_pos: realised phenotype > c.  FDP = false advances / max(1, advances)."""
    n_sel = int(sel.sum())
    tp = int((sel & truth_pos).sum())
    fp = n_sel - tp
    n_pos = int(truth_pos.sum())
    return dict(n_sel=n_sel, tp=tp, fp=fp, fdp=(fp / n_sel) if n_sel else 0.0,
                power=(tp / n_pos) if n_pos else np.nan, n_pos=n_pos)


def ranking_metrics(score_higher_is_better: np.ndarray, truth_pos: np.ndarray) -> dict:
    if truth_pos.sum() in (0, len(truth_pos)):
        return dict(auc=np.nan, ap=np.nan)
    return dict(auc=float(roc_auc_score(truth_pos, score_higher_is_better)),
                ap=float(average_precision_score(truth_pos, score_higher_is_better)))


def predictive_ability(pred: np.ndarray, y: np.ndarray) -> float:
    if len(y) < 3 or np.std(pred) < 1e-12 or np.std(y) < 1e-12:
        return float("nan")
    return float(pearsonr(pred, y)[0])
