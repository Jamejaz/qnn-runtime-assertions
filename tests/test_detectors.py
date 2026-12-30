import numpy as np

from defenses.anomaly import OneClassDetector, ecdf_transform, fuse, threshold_at_fpr
from defenses.baselines import QSentry, spectral_signature
from experiments.metrics import auc, mean_ci, tpr_at_fpr


def _planted(seed=0, n_clean=400, n_bad=40, d=10, shift=6.0):
    rng = np.random.default_rng(seed)
    clean = rng.normal(size=(n_clean, d))
    bad = rng.normal(size=(n_bad, d)) + shift * np.r_[np.ones(3), np.zeros(d - 3)]
    return np.r_[clean, bad], np.r_[np.zeros(n_clean), np.ones(n_bad)], rng.normal(size=(300, d))


def test_qsentry_and_spectral_find_planted_cluster():
    X, y, _ = _planted()
    s, flags = QSentry("pca", 2).fit_score(X)
    assert auc(y, s) > 0.9
    assert flags.sum() < len(X) / 2
    assert auc(y, spectral_signature(X)) > 0.9


def test_one_class_detectors_and_fusion():
    X, y, ref = _planted(1)
    for m in ("iforest", "ocsvm"):
        det = OneClassDetector(m).fit(ref[:150])
        s = det.score(X)
        assert auc(y, s) > 0.9
        cal = det.score(ref[150:])
        p = ecdf_transform(cal, s)
        assert p.min() >= 0 and p.max() <= 1
        assert 0.0 <= np.mean(cal > threshold_at_fpr(cal, 0.05)) <= 0.1
    f = fuse([s, s], [cal, cal])
    assert auc(y, f) > 0.9


def test_metrics():
    y = np.r_[np.zeros(50), np.ones(50)]
    s = np.r_[np.zeros(50), np.ones(50)]
    assert auc(y, s) == 1.0 and tpr_at_fpr(y, s, 0.05) == 1.0
    m, h = mean_ci([0.8, 0.82, 0.78])
    assert abs(m - 0.8) < 1e-9 and h > 0
