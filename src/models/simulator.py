"""Small batched statevector simulator in PyTorch (differentiable).

Why not PennyLane for training? Training Q-DIBA needs thousands of forward and
backward passes over batches of 8-qubit states. A hand-written simulator does
this much faster. `models/pennylane_circuits.py` builds the same circuits in
PennyLane, and `tests/test_simulator.py` checks that the two agree, so results
here carry over to PennyLane devices and IBM hardware.

Conventions
-----------
* Qubit 0 is the most significant bit of the basis index (PennyLane's order).
* States are complex64 tensors of shape (batch, 2**n).
"""
from __future__ import annotations

import numpy as np
import torch

CDTYPE = torch.complex64

# Pauli matrices (numpy, complex128) used by feature extraction and tests.
I2 = np.eye(2, dtype=np.complex128)
PX = np.array([[0, 1], [1, 0]], dtype=np.complex128)
PY = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
PZ = np.array([[1, 0], [0, -1]], dtype=np.complex128)
PAULIS = (PX, PY, PZ)  # index 0=X, 1=Y, 2=Z (same as PennyLane shadow recipes)


def amplitude_encode(x: torch.Tensor) -> torch.Tensor:
    """Amplitude encoding |psi(x)> = x / ||x||, x real of shape (B, 2**n)."""
    x = x.to(torch.float32)
    norm = x.norm(dim=1, keepdim=True).clamp_min(1e-12)
    return torch.complex(x / norm, torch.zeros_like(x))


# ---------------------------------------------------------------- gate matrices
def _c(re: torch.Tensor, im: torch.Tensor | None = None) -> torch.Tensor:
    return torch.complex(re, torch.zeros_like(re) if im is None else im)


def rx(t: torch.Tensor) -> torch.Tensor:
    c, s = torch.cos(t / 2), torch.sin(t / 2)
    z = torch.zeros_like(c)
    return torch.stack([torch.stack([_c(c), _c(z, -s)]), torch.stack([_c(z, -s), _c(c)])])


def ry(t: torch.Tensor) -> torch.Tensor:
    c, s = torch.cos(t / 2), torch.sin(t / 2)
    return torch.stack([torch.stack([_c(c), _c(-s)]), torch.stack([_c(s), _c(c)])])


def rz(t: torch.Tensor) -> torch.Tensor:
    c, s = torch.cos(t / 2), torch.sin(t / 2)
    z = _c(torch.zeros_like(c))
    return torch.stack([torch.stack([_c(c, -s), z]), torch.stack([z, _c(c, s)])])


_XX = torch.tensor(np.kron(PX, PX), dtype=CDTYPE)
_ZX = torch.tensor(np.kron(PZ, PX), dtype=CDTYPE)
_I4 = torch.eye(4, dtype=CDTYPE)


def rxx(t: torch.Tensor) -> torch.Tensor:
    """exp(-i t/2 X⊗X), equal to qml.IsingXX(t)."""
    return _c(torch.cos(t / 2)) * _I4 - 1j * _c(torch.sin(t / 2)) * _XX


def rzx(t: torch.Tensor) -> torch.Tensor:
    """exp(-i t/2 Z⊗X), equal to qml.PauliRot(t, 'ZX', wires=[q, q+1])."""
    return _c(torch.cos(t / 2)) * _I4 - 1j * _c(torch.sin(t / 2)) * _ZX


# ---------------------------------------------------------------- applying gates
def apply_1q(state: torch.Tensor, U: torch.Tensor, q: int, n: int) -> torch.Tensor:
    B = state.shape[0]
    s = state.reshape(B, 2**q, 2, 2 ** (n - q - 1))
    s = torch.einsum("ij,bajc->baic", U, s)
    return s.reshape(B, 2**n)


def apply_2q_adjacent(state: torch.Tensor, U4: torch.Tensor, q: int, n: int) -> torch.Tensor:
    """Apply a 4x4 unitary to qubits (q, q+1)."""
    B = state.shape[0]
    s = state.reshape(B, 2**q, 4, 2 ** (n - q - 2))
    s = torch.einsum("ij,bajc->baic", U4, s)
    return s.reshape(B, 2**n)


def _bit(k: np.ndarray, q: int, n: int) -> np.ndarray:
    return (k >> (n - 1 - q)) & 1


def cnot_chain_permutation(pairs: list[tuple[int, int]], n: int) -> torch.Tensor:
    """Index permutation equal to applying CNOT(c, t) for (c, t) in `pairs`, in order.

    new_state = state[:, perm]
    """
    perm = np.arange(2**n)
    for c, t in pairs:
        k = np.arange(2**n)
        p_gate = np.where(_bit(k, c, n) == 1, k ^ (1 << (n - 1 - t)), k)
        perm = perm[p_gate]
    return torch.as_tensor(perm, dtype=torch.long)


def ring_pairs(n: int) -> list[tuple[int, int]]:
    return [(q, (q + 1) % n) for q in range(n)]


# ---------------------------------------------------------------- measurements
def local_expvals(state: torch.Tensor, n: int) -> torch.Tensor:
    """<X_q>, <Y_q>, <Z_q> for every qubit. Returns (B, n, 3) real."""
    B = state.shape[0]
    out = []
    for q in range(n):
        s = state.reshape(B, 2**q, 2, 2 ** (n - q - 1))
        a0, a1 = s[:, :, 0, :], s[:, :, 1, :]
        z = (a0.conj() * a1).sum(dim=(1, 2))
        ex = 2 * z.real
        ey = 2 * z.imag
        ez = (a0.abs() ** 2 - a1.abs() ** 2).sum(dim=(1, 2))
        out.append(torch.stack([ex, ey, ez], dim=-1))
    return torch.stack(out, dim=1)


def pair_rdm(state: torch.Tensor, i: int, j: int, n: int) -> torch.Tensor:
    """Reduced density matrix of qubits (i, j), shape (B, 4, 4), basis |q_i q_j>."""
    B = state.shape[0]
    psi = state.reshape((B,) + (2,) * n)
    psi = torch.movedim(psi, (1 + i, 1 + j), (1, 2)).reshape(B, 4, -1)
    return torch.einsum("bxr,byr->bxy", psi, psi.conj())
