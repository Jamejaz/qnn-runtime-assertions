"""Exact (infinite-shot) local Pauli features of a QNN state.

For each qubit q:            <X_q>, <Y_q>, <Z_q>
For each neighbouring pair:  T_ab = <sigma_a ⊗ sigma_b>, a, b in {X, Y, Z}

These are what classical shadows estimate from finite shots (see shadows.py).
Exact values give an upper bound on what a shot-based detector can achieve.

Feature layout used everywhere in this package:
    single: (N, n, 3)       last axis = X, Y, Z
    pair:   (N, P, 3, 3)    pairs as in `pairs` (default: ring (0,1), ..., (n-1,0))
"""
from __future__ import annotations

import numpy as np
import torch

from models import simulator as sim

BASIS_INDEX = {"X": 0, "Y": 1, "Z": 2}


def default_pairs(n: int) -> list[tuple[int, int]]:
    return sim.ring_pairs(n)


@torch.no_grad()
def exact_local_features(states: torch.Tensor, n: int, pairs=None) -> dict:
    pairs = pairs or default_pairs(n)
    single = sim.local_expvals(states, n).numpy().astype(np.float64)
    paulis = torch.tensor(np.stack([np.kron(a, b) for a in sim.PAULIS for b in sim.PAULIS]),
                          dtype=sim.CDTYPE).reshape(3, 3, 4, 4)
    pair = []
    for i, j in pairs:
        rho = sim.pair_rdm(states, i, j, n)  # (N, 4, 4)
        T = torch.einsum("abyx,nxy->nab", paulis, rho).real  # tr(rho P_ab)
        pair.append(T.numpy())
    return {"single": single, "pair": np.stack(pair, axis=1).astype(np.float64)}


def flatten(feats: dict, bases: str = "XYZ", pairs: bool = True) -> np.ndarray:
    """Turn the feature dict into a matrix, keeping only the requested bases.

    bases="Z" keeps <Z_q> and <Z_i Z_j> only (what a Z-basis detector can see);
    bases="XYZ" keeps all 3n + 9P values.
    """
    idx = [BASIS_INDEX[b] for b in bases]
    parts = [feats["single"][:, :, idx].reshape(len(feats["single"]), -1)]
    if pairs:
        p = feats["pair"][:, :, idx][:, :, :, idx]
        parts.append(p.reshape(len(p), -1))
    return np.concatenate(parts, axis=1)


@torch.no_grad()
def model_states(model, X, layers=None, bs: int = 512):
    """Post-ansatz states and (optionally) intermediate states for inputs X."""
    X = torch.as_tensor(X)
    finals, inter = [], {l: [] for l in (layers or [])}
    for i in range(0, len(X), bs):
        st, rec = model.states(X[i:i + bs], layers=layers)
        finals.append(st)
        for l in inter:
            inter[l].append(rec[l])
    return torch.cat(finals), {l: torch.cat(v) for l, v in inter.items()}
