"""Baseline detectors that only see the model's Z-basis (readout) statistics.

QSentry (Wang et al., arXiv:2511.15376, 2025), checked against the paper on 3 Dec 2026:
  * features: Pauli-Z expectation value of each qubit (their Eq. 4 / 14);
  * reduction: ICA (their Eq. 15). PCA appears only in their visualisation, so
    ICA is the main variant here and PCA a secondary one;
  * clustering: k-means (Lloyd); the minority cluster is flagged (their Algorithm 1).
  * NOT specified by the paper: number of ICA components d, and K (their text
    uses K = 2 in Eq. 16 but three clusters in Sec. V-E), shots, thresholds.
    `qsentry_best` therefore sweeps d in 2..Q and K in {2, 3} and keeps the
    configuration with the best F1 against the ground truth. This is an
    oracle-tuned upper bound: generous to the baseline, and labelled as such.

Spectral signature (Tran et al., NeurIPS 2018): project centred
representations on the top singular vector; large projections are flagged.
Q-DIBA reports evading it.
"""
from __future__ import annotations

import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA, FastICA
from sklearn.preprocessing import StandardScaler


class QSentry:
    def __init__(self, reducer: str = "ica", n_components: int = 2, seed: int = 0, n_clusters: int = 2,
                 max_iter: int = 1000):
        self.reducer, self.k, self.seed, self.K, self.max_iter = reducer, n_components, seed, n_clusters, max_iter

    def fit_score(self, Z: np.ndarray):
        """Unsupervised: returns (scores, flags). Higher score = more suspicious."""
        Zs = StandardScaler().fit_transform(Z)
        k = min(self.k, Zs.shape[1])
        red = PCA(k, random_state=self.seed) if self.reducer == "pca" else FastICA(k, random_state=self.seed, max_iter=self.max_iter)
        E = red.fit_transform(Zs)
        km = KMeans(self.K, n_init=10, random_state=self.seed).fit(E)
        sizes = np.bincount(km.labels_, minlength=self.K)
        minor = int(np.argmin(sizes))
        d = np.linalg.norm(E[:, None, :] - km.cluster_centers_[None], axis=2)
        others = np.delete(d, minor, axis=1).min(axis=1)
        scores = others - d[:, minor]  # closer to the minority cluster = more suspicious
        return scores, (km.labels_ == minor)


def _f1(flags, truth):
    tp = np.sum(flags & truth)
    if tp == 0:
        return 0.0
    p, r = tp / flags.sum(), tp / truth.sum()
    return float(2 * p * r / (p + r))


def qsentry_best(R: np.ndarray, truth: np.ndarray, reducer: str = "ica", seed: int = 0, max_iter: int = 1000):
    """Best F1 over the settings QSentry leaves open (d = 2..Q, K = 2, 3). Oracle-tuned.
    max_iter: FastICA iterations (1000 in every run; A19 checks 10,000)."""
    best = None
    for d in range(2, R.shape[1] + 1):
        for K in (2, 3):
            s, flags = QSentry(reducer, d, seed, K, max_iter).fit_score(R)
            f = _f1(flags, truth)
            if best is None or f > best[0]:
                best = (f, s, flags, {"d": d, "K": K})
    return best[1], best[2], best[3]


def spectral_signature(R: np.ndarray) -> np.ndarray:
    Rc = R - R.mean(axis=0)
    _, _, vt = np.linalg.svd(Rc, full_matrices=False)
    return (Rc @ vt[0]) ** 2
