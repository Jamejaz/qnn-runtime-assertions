"""Quantum dataset: ground states of the transverse-field Ising model (TIM).

Follows QuGAP (Anil, Vinod, Narayan, AAAI 2024, Sec. 6), the benchmark used for
unitary adversarial perturbations on quantum data:

    H(g) = -J ( sum_i Z_i Z_{i+1}  +  g sum_i X_i ),   g ~ Uniform[0, 2]
    label 1 = ferromagnetic (ordered, g < 1), label 0 = paramagnetic (g > 1)
    5000 training and 1000 test states, evenly split between the classes.

QuGAP does not state the number of spins. We use n = 8, an open chain, J = 1
(our choice: same width as the Q-DIBA circuits, small enough for exact
diagonalization). The states are computed exactly, so they play the role of
inputs that a quantum simulator or sensor would hand to the QNN.
"""
from __future__ import annotations

import os

import numpy as np


def tim_hamiltonian(n: int, g: float, J: float = 1.0, periodic: bool = False) -> np.ndarray:
    dim = 2**n
    k = np.arange(dim)
    bits = (k[:, None] >> (n - 1 - np.arange(n))) & 1  # qubit 0 = most significant bit
    z = 1 - 2 * bits  # Z eigenvalues
    pairs = [(i, i + 1) for i in range(n - 1)] + ([(n - 1, 0)] if periodic else [])
    diag = -J * sum(z[:, i] * z[:, j] for i, j in pairs)
    H = np.diag(diag.astype(np.float64))
    for q in range(n):
        flipped = k ^ (1 << (n - 1 - q))
        H[flipped, k] += -J * g
    return H


def ground_state(n: int, g: float, **kw) -> np.ndarray:
    _, vecs = np.linalg.eigh(tim_hamiltonian(n, g, **kw))
    v = vecs[:, 0]
    return v * np.sign(v[np.argmax(np.abs(v))])  # fix the arbitrary global sign


def make_tim_dataset(n: int = 8, n_train: int = 5000, n_test: int = 1000, seed: int = 0,
                     cache_dir: str | None = "data"):
    """Returns (psi_tr, y_tr, g_tr, psi_te, y_te, g_te); psi real float64 (N, 2**n)."""
    path = None
    if cache_dir:
        os.makedirs(cache_dir, exist_ok=True)
        path = os.path.join(cache_dir, f"tim_n{n}_{n_train}_{n_test}_s{seed}.npz")
        if os.path.exists(path):
            d = np.load(path)
            return tuple(d[k] for k in ("psi_tr", "y_tr", "g_tr", "psi_te", "y_te", "g_te"))
    rng = np.random.default_rng(seed)

    def split(m):
        g = np.r_[rng.uniform(0, 1, m // 2), rng.uniform(1, 2, m - m // 2)]
        y = (g < 1).astype(np.int64)  # 1 = ferromagnetic
        p = rng.permutation(m)
        return g[p], y[p]

    g_tr, y_tr = split(n_train)
    g_te, y_te = split(n_test)
    psi_tr = np.stack([ground_state(n, g) for g in g_tr])
    psi_te = np.stack([ground_state(n, g) for g in g_te])
    if path:
        np.savez_compressed(path, psi_tr=psi_tr, y_tr=y_tr, g_tr=g_tr, psi_te=psi_te, y_te=y_te, g_te=g_te)
    return psi_tr, y_tr, g_tr, psi_te, y_te, g_te
