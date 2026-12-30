"""CHSH (Bell) channel: Bell-correlation strength of qubit pairs inside the circuit.

For a two-qubit state with correlation matrix T_ab = <sigma_a ⊗ sigma_b>, the
largest CHSH value over all measurement settings is (Horodecki criterion)

    B_max = 2 * sqrt(m1 + m2),   m1 >= m2 the two largest eigenvalues of T^T T.

B_max > 2 means the pair violates the CHSH inequality; the maximum is
2*sqrt(2) (Tsirelson). `violation` maps B_max to the 0-1 scale used by the
Bell-inequality QNN-security paper: 0 = no violation, 1 = maximal.

T can come from the exact state (features.exact_local_features) or from
classical shadows (shadows.estimate_local), so this channel needs no extra
measurements on hardware: the same shadow data, taken after an intermediate
layer, gives it.
"""
from __future__ import annotations

import numpy as np

TSIRELSON = 2 * np.sqrt(2)


def chsh_max(T: np.ndarray) -> np.ndarray:
    """T: (..., 3, 3) correlation matrices -> (...) maximal CHSH values."""
    M = np.swapaxes(T, -1, -2) @ T
    ev = np.linalg.eigvalsh(M)
    return 2 * np.sqrt(np.clip(ev[..., -1] + ev[..., -2], 0, None))


def violation(B: np.ndarray) -> np.ndarray:
    return np.clip((B - 2) / (TSIRELSON - 2), 0, 1)


def chsh_features(pair_feats_by_layer: dict) -> np.ndarray:
    """{layer: pair array (N, P, 3, 3)} -> (N, L*P) matrix of B_max values."""
    return np.concatenate([chsh_max(pair_feats_by_layer[l]) for l in sorted(pair_feats_by_layer)], axis=1)
