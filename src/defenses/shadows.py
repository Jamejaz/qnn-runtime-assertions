"""Classical shadows with random Pauli measurements (Huang, Kueng, Preskill 2020).

Each snapshot measures every qubit in a random basis (X, Y or Z) once. From S
snapshots we get unbiased estimates of all local Pauli expectation values:

    <P_q>          ~ mean over snapshots of 3 * [basis_q == P] * (+1/-1)
    <P_i Q_j>      ~ mean of 9 * [basis_i == P][basis_j == Q] * s_i * s_j

`sample_shadows` simulates the measurement from a statevector. On real hardware,
use `models.pennylane_circuits.make_shadow_qnode`, which returns the same
(bits, recipes) arrays, and pass them to `estimate_local` unchanged.

Convention (same as PennyLane's qml.classical_shadow):
    recipe 0 = X, 1 = Y, 2 = Z;  bit 0 means eigenvalue +1, bit 1 means -1.
"""
from __future__ import annotations

import numpy as np
import torch

from models import simulator as sim

_H = np.array([[1, 1], [1, -1]], dtype=np.complex128) / np.sqrt(2)
_SDG = np.array([[1, 0], [0, -1j]], dtype=np.complex128)
# Unitary applied before a Z measurement so that it measures X, Y or Z.
ROTATIONS = np.stack([_H, _H @ _SDG, np.eye(2)])


@torch.no_grad()
def sample_shadows(states, n: int, n_snapshots: int, seed: int = 0, batch: int = 16):
    """Simulate S random-Pauli snapshots per state.

    Each snapshot picks an independent uniform basis (X, Y or Z) for every qubit,
    i.e. a uniform setting among 3**n, and samples one bitstring from the state
    rotated into that setting. For speed, every state is rotated once into all
    3**n settings (a ternary tree over qubits), and each snapshot then samples
    from the probabilities of its own setting. This is the same distribution as
    rotating per snapshot (checked in tests/test_shadows_chsh.py).

    states: (N, 2**n) complex (torch or numpy). Returns bits, recipes as uint8
    arrays of shape (N, S, n).
    """
    g = torch.Generator().manual_seed(seed)
    st_all = torch.as_tensor(np.asarray(states) if not torch.is_tensor(states) else states).to(sim.CDTYPE)
    N, S, D = st_all.shape[0], n_snapshots, 2**n
    rots = torch.tensor(ROTATIONS, dtype=sim.CDTYPE)  # (3, 2, 2)
    r00, r01, r10, r11 = (rots[:, i, j].reshape(1, 1, 3, 1, 1) for i, j in ((0, 0), (0, 1), (1, 0), (1, 1)))
    shifts = torch.arange(n - 1, -1, -1)
    pow3 = 3 ** torch.arange(n - 1, -1, -1)
    bits = np.empty((N, S, n), dtype=np.uint8)
    recipes = np.empty((N, S, n), dtype=np.uint8)
    for b0 in range(0, N, batch):
        t = st_all[b0:b0 + batch].reshape(-1, 1, D)
        B = t.shape[0]
        for q in range(n):
            K = t.shape[1]
            v = t.reshape(B, K, 1, 2**q, 2, 2 ** (n - q - 1))
            a0, a1 = v[..., 0, :], v[..., 1, :]  # (B, K, 1, 2**q, rest)
            n0 = r00 * a0 + r01 * a1  # (B, K, 3, 2**q, rest)
            n1 = r10 * a0 + r11 * a1
            t = torch.stack([n0, n1], dim=4).reshape(B, K * 3, D)
        probs = (t.abs() ** 2).to(torch.float64)  # (B, 3**n, 2**n); float64 so the chained CDF keeps full resolution
        probs = probs / probs.sum(-1, keepdim=True)
        # Chain the per-setting CDFs into one increasing array: entry (k, j) = k + CDF_k(j).
        # A snapshot with setting k and uniform u is then one binary search for k + u.
        M = 3**n
        G = (torch.cumsum(probs, -1) + torch.arange(M, dtype=probs.dtype).reshape(1, M, 1)).reshape(B, M * D)
        setting = torch.randint(0, M, (B, S), generator=g)
        u = torch.rand(B, S, generator=g, dtype=torch.float64)
        q = setting.to(torch.float64) + u
        flat = torch.searchsorted(G, q)
        idx = (flat - setting * D).clamp(0, D - 1)
        bits[b0:b0 + B] = ((idx[..., None] >> shifts) & 1).numpy()
        recipes[b0:b0 + B] = ((setting[..., None] // pow3) % 3).numpy()
    return bits, recipes


@torch.no_grad()
def sample_shadows_per_snapshot(states, n: int, n_snapshots: int, seed: int = 0, chunk: int = 16384):
    """Reference implementation (rotate per snapshot). Slower; kept to test the fast sampler."""
    g = torch.Generator().manual_seed(seed)
    st_all = torch.as_tensor(np.asarray(states) if not torch.is_tensor(states) else states).to(sim.CDTYPE)
    N, S = st_all.shape[0], n_snapshots
    recipes = torch.randint(0, 3, (N * S, n), generator=g)
    bits = torch.empty((N * S, n), dtype=torch.uint8)
    rots = torch.tensor(ROTATIONS, dtype=sim.CDTYPE)
    shifts = torch.arange(n - 1, -1, -1)
    for start in range(0, N * S, chunk):
        rows = torch.arange(start, min(start + chunk, N * S))
        R = len(rows)
        st = st_all[rows // S]
        rec = recipes[rows]
        for q in range(n):
            U = rots[rec[:, q]]
            st = torch.einsum("rij,rajc->raic", U, st.reshape(R, 2**q, 2, 2 ** (n - q - 1))).reshape(R, 2**n)
        probs = st.abs() ** 2
        idx = torch.multinomial(probs / probs.sum(1, keepdim=True), 1, generator=g).squeeze(1)
        bits[rows] = ((idx[:, None] >> shifts) & 1).to(torch.uint8)
    return bits.reshape(N, S, n).numpy(), recipes.reshape(N, S, n).to(torch.uint8).numpy()


def estimate_local(bits: np.ndarray, recipes: np.ndarray, pairs, chunk: int = 256) -> dict:
    """Shadow estimates in the same layout as features.exact_local_features."""
    N, S, n = bits.shape
    single = np.empty((N, n, 3))
    pair = np.empty((N, len(pairs), 3, 3))
    for s in range(0, N, chunk):
        b = bits[s:s + chunk].astype(np.float32)
        r = recipes[s:s + chunk]
        v = 3.0 * (r[..., None] == np.arange(3)) * (1 - 2 * b)[..., None]  # (c, S, n, 3)
        single[s:s + chunk] = v.mean(axis=1)
        for k, (i, j) in enumerate(pairs):
            pair[s:s + chunk, k] = np.einsum("csa,csb->cab", v[:, :, i], v[:, :, j]) / S
    return {"single": single, "pair": pair}


def shadow_features(states, n: int, n_snapshots: int, pairs, seed: int = 0) -> dict:
    bits, rec = sample_shadows(states, n, n_snapshots, seed=seed)
    return estimate_local(bits, rec, pairs)
