"""Subspace checks for the Ising inputs: parity, mirror symmetry and a support learned from trusted states.

Each check measures whether one copy of the input lies in a subspace V that contains the clean states. A state with
weight p outside V leaves V with probability p on every copy, so m copies give a binomial count.

parity          V = even sector of P = X^(x n).       p = (1 - <P>) / 2.
mirror          V = even sector of the reversal R of the qubit order. The chain is open and uniform, so H R = R H; for
                g > 0 its ground state is unique with positive amplitudes, so R psi = psi. R is the product of the
                SWAPs of the mirrored pairs (1, n), (2, n - 1), ... SWAP = 1 - 2 |singlet><singlet|, so
                p = (1 - <R>) / 2 is the probability of an odd number of singlets when each pair is measured in the
                Bell basis: CNOT from the first to the second qubit of the pair, H on the first, readout; "11" is the
                singlet. The first bits of the pairs also give the parity, because X(x)X = (-1)^(first bit).
learned support V = span of the leading eigenvectors of the average of the trusted fit states that carry 99.99% of its
                weight. Needs a joint measurement of all n qubits.

Rows of the arrays are states; qubit 0 is the most significant bit (as in models.simulator).
"""
from __future__ import annotations

import numpy as np

SHARE = 0.9999


def _norm(A) -> np.ndarray:
    A = np.asarray(A).astype(np.complex128)
    return A / np.linalg.norm(A, axis=1, keepdims=True)


def reversal(n: int = 8) -> np.ndarray:
    """Index permutation of the qubit reversal: (R psi)[x] = psi[rev[x]]."""
    return np.array([int(f"{x:0{n}b}"[::-1], 2) for x in range(2**n)])


def odd_parity_weight(A) -> np.ndarray:
    A = _norm(A)
    return (1.0 - np.einsum("ij,ij->i", A.conj(), A[:, ::-1]).real) / 2.0      # X on every qubit flips every bit


def odd_mirror_weight(A) -> np.ndarray:
    A = _norm(A)
    return (1.0 - np.einsum("ij,ij->i", A.conj(), A[:, reversal(int(np.log2(A.shape[1])))]).real) / 2.0


def learned_support(C, share: float = SHARE) -> np.ndarray:
    """Orthonormal columns: the leading eigenvectors of the average of the states in the rows of C."""
    C = _norm(C)
    w, V = np.linalg.eigh(C.T @ C.conj() / len(C))
    w, V = w[::-1], V[:, ::-1]
    return V[:, :int(np.searchsorted(np.cumsum(w) / w.sum(), share)) + 1].copy()


def outside_support_weight(A, V) -> np.ndarray:
    A = _norm(A)
    return np.clip(1.0 - (np.abs(A @ V.conj()) ** 2).sum(1), 0.0, 1.0)


def bell_pair_distribution(A) -> np.ndarray:
    """Outcome distribution (rows: states, columns: 2^n bit strings) after CNOT and H on each mirrored pair."""
    A = _norm(A)
    n = int(np.log2(A.shape[1]))
    T = A.reshape((-1,) + (2,) * n)
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    for q in range(n // 2):
        a, b = 1 + q, n - q                                     # axes of the pair (q, n - 1 - q)
        T = np.moveaxis(T, (a, b), (0, 1)).copy()
        T[1] = T[1][::-1].copy()                                # CNOT: control a, target b
        T = np.tensordot(H, T, axes=(1, 0))                     # H on a
        T = np.moveaxis(T, (0, 1), (a, b))
    return np.abs(T.reshape(len(A), -1)) ** 2


def odd_singlet_probability(A, e: float = 0.0) -> np.ndarray:
    """P(odd number of pairs that read 11) when every bit is flipped with probability e (symmetric readout error)."""
    D = bell_pair_distribution(A)
    n = int(np.log2(D.shape[1]))
    bits = (np.arange(2**n)[:, None] >> (n - 1 - np.arange(n))) & 1
    p1 = np.where(bits == 1, 1 - e, e)                          # probability that a bit reads 1
    sign = np.ones(2**n)
    for q in range(n // 2):
        sign *= 1 - 2 * p1[:, q] * p1[:, n - 1 - q]
    return (1.0 - D @ sign) / 2.0
