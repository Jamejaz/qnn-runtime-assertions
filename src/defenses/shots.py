"""Finite-shot readout: what a defender (or QSentry) actually gets from hardware.

<Z_q> is estimated from `shots` computational-basis measurements of the output
state. shots=None returns the exact expectation values (infinite-shot limit).
"""
from __future__ import annotations

import numpy as np
import torch

from models import simulator as sim


@torch.no_grad()
def z_readout(states: torch.Tensor, n: int, shots: int | None, seed: int = 0, chunk: int = 512) -> np.ndarray:
    if shots is None:
        return sim.local_expvals(states, n)[..., 2].numpy()
    g = torch.Generator().manual_seed(seed)
    shifts = torch.arange(n - 1, -1, -1)
    out = []
    for i in range(0, len(states), chunk):
        p = states[i:i + chunk].abs() ** 2
        idx = torch.multinomial(p / p.sum(1, keepdim=True), shots, replacement=True, generator=g)
        bits = (idx[..., None] >> shifts) & 1  # (c, shots, n)
        out.append((1 - 2 * bits.float()).mean(1))
    return torch.cat(out).numpy()


# H S^dagger maps the Y eigenbasis onto the Z eigenbasis: (H S^dag) Y (H S^dag)^dag = Z.
_Y_TO_Z = torch.tensor(np.array([[1, -1j], [1, 1j]]) / np.sqrt(2), dtype=sim.CDTYPE)


@torch.no_grad()
def readout_shots(model, out_states: torch.Tensor, shots: int | None, seed: int = 0) -> np.ndarray:
    """S-shot estimates of the observables the model itself reads (its readout basis), one row per state.

    Z-readout models (qnn1, qnn2, sel) give exactly z_readout(out_states, n, shots, seed). Y-readout models
    (qnn3, Q-DIBA's QNN3) are rotated by H S^dagger on every qubit first, then measured in Z.
    """
    n = model.n
    if model.readout_basis == "Z":
        return z_readout(out_states, n, shots, seed=seed)
    if model.readout_basis != "Y":
        raise ValueError(model.readout_basis)
    if shots is None:
        return sim.local_expvals(out_states, n)[..., 1].numpy()
    st = out_states.to(sim.CDTYPE)
    for q in range(n):
        st = sim.apply_1q(st, _Y_TO_Z, q, n)
    return z_readout(st, n, shots, seed=seed)
