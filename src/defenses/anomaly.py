"""One-class anomaly detectors (plan week 10) and score fusion (week 19).

The defender fits a detector on fingerprints of a small clean reference set,
then scores new inputs. Higher score = more anomalous.

Fusion: each detector's score is turned into a percentile against a held-out
clean calibration set (empirical CDF), so scores on different scales can be
averaged. A calibration set also gives a threshold at a chosen false-positive
rate.
"""
from __future__ import annotations

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM


class OneClassDetector:
    def __init__(self, method: str = "iforest", seed: int = 0, **kw):
        if method == "iforest":
            # Defaults of Liu, Ting & Zhou (ICDM 2008): t = 100 trees, sub-sample size 256
            # (scikit-learn's max_samples="auto" = min(256, n)).
            model = IsolationForest(n_estimators=kw.pop("n_estimators", 100), max_samples=kw.pop("max_samples", "auto"),
                                    random_state=seed, **kw)
        elif method == "ocsvm":
            model = OneClassSVM(nu=kw.pop("nu", 0.05), gamma=kw.pop("gamma", "scale"), **kw)
        else:
            raise ValueError("method must be 'iforest' or 'ocsvm'")
        self.method = method
        self.pipe = make_pipeline(StandardScaler(), model)

    def fit(self, X_ref: np.ndarray) -> "OneClassDetector":
        self.pipe.fit(X_ref)
        return self

    def score(self, X: np.ndarray) -> np.ndarray:
        return -self.pipe.score_samples(X) if self.method == "iforest" else -self.pipe.decision_function(X)


def ecdf_transform(cal_scores: np.ndarray, scores: np.ndarray) -> np.ndarray:
    """Fraction of clean calibration scores below each score (0..1)."""
    cal = np.sort(cal_scores)
    return np.searchsorted(cal, scores, side="right") / len(cal)


def fuse(score_list, cal_list, how: str = "mean") -> np.ndarray:
    P = np.stack([ecdf_transform(c, s) for s, c in zip(score_list, cal_list)])
    return P.mean(0) if how == "mean" else P.max(0)


def threshold_at_fpr(cal_scores: np.ndarray, fpr: float = 0.05) -> float:
    return float(np.quantile(cal_scores, 1 - fpr))
