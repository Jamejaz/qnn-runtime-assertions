"""A trigger family that the realness and parity checks cannot see. No training.

Claim. Let G_j = Y_j Z_{j+1} (ring, j = 0..7) and U = prod exp(-i theta G_j / 2). Then
  (i)  U is real: Y is imaginary and Z real, so G_j is imaginary and i G_j is real; exp(-i theta G/2) = cos(theta/2) I
       - sin(theta/2) i G_j is a product of real matrices.
  (ii) U commutes with P = X^(x8): X anticommutes with Y and with Z, so P commutes with Y_j Z_{j+1}.
Hence for a clean Ising ground state psi (real, <P> = +1): U psi is real (realness score 0, Im = 0) and has <P> = +1
(p_odd = 0), whatever the angles: both checks have AUC 1/2 against such a trigger, at every number of copies.
The check below builds U with 4 layers of random angles (sd 0.05 rad) and applies it to the 500 fresh P2 sources.
Whether a generator restricted to this family can also reach a high attack success rate was NOT tested.

    python -m experiments.parity_preserving_construction OUT.json
"""
from __future__ import annotations

import json
import sys

import numpy as np

from experiments.quantum_data import ground_state

N = 8
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0, -1.0]).astype(complex)


def op(ops):
    M = np.array([[1.0]], complex)
    for q in range(N):
        M = np.kron(M, ops.get(q, np.eye(2)))
    return M


def main(out):
    P = op({q: X for q in range(N)})
    rng = np.random.default_rng(0)
    U = np.eye(2 ** N, dtype=complex)
    for _ in range(4):
        for j in range(N):
            G = op({j: Y, (j + 1) % N: Z})
            th = rng.normal(0, 0.05)
            U = (np.cos(th / 2) * np.eye(2 ** N) - 1j * np.sin(th / 2) * G) @ U
    g = np.random.default_rng(2027).uniform(0, 1, 500)
    psi = np.stack([ground_state(N, x) for x in g]).astype(complex)
    ok = (1 - np.einsum("ij,ij->i", psi.conj(), psi[:, ::-1]).real) / 2 < 1e-9
    T = psi[ok] @ U.T
    p_odd = (1 - np.einsum("ij,ij->i", T.conj(), T[:, ::-1]).real) / 2
    F = np.abs(np.einsum("ij,ij->i", psi[ok].conj(), T)) ** 2
    rec = {"max_abs_imag_U": float(np.abs(U.imag).max()), "norm_UP_minus_PU": float(np.linalg.norm(U @ P - P @ U)),
           "n_sources_with_definite_parity": int(ok.sum()), "max_p_odd_triggered": float(p_odd.max()),
           "max_abs_imag_triggered": float(np.abs(T.imag).max()), "mean_fidelity": float(F.mean()),
           "min_fidelity": float(F.min())}
    json.dump(rec, open(out, "w"), indent=1)
    print(rec)


if __name__ == "__main__":
    main(sys.argv[1])
