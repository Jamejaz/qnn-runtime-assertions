"""QAE++ baseline (Andrews, Sanjaya, Mishra, IEEE QCE 2026; arXiv:2604.28176).

A quantum autoencoder (QAE) [Romero et al. 2017] is trained on clean data so
that its n - k "trash" qubits end in |0...0>. For a new input:
  * encoding fidelity F = overlap of the trash state with |0...0>
    (measured on hardware with a SWAP test; each test uses one copy of the input),
  * reconstruction x_hat = U^dagger (latent ⊗ |0><0|_trash) U,
  * logit margin l = difference between the classifier's top two outputs on x_hat,
  * confidence C = F + l / 2; inputs with C below a threshold set on clean
    validation data are rejected.

Settings from the paper: strongly entangling
layer structure (rotations + CNOT entanglers), 120 parameters on 10 qubits, learning
rate 0.1, batch 64, 10 epochs, trained on clean training data. The paper does not
state the number of layers, the optimizer of the QAE (it names Adam for its
classifiers and classical autoencoders) or the latent size k.

Our adaptations and choices (stated):
  * 8 qubits, 4 layers (96 parameters; 4 layers is the depth that 120 parameters on
    10 qubits imply); Adam.
  * latent size k: our rule, the smallest k in {5, 6, 7} whose reconstructions keep
    the classifier's accuracy within 0.01 of the original accuracy (the paper reports
    this comparison only to evaluate a trained QAE).
  * Our classifier's logits are unbounded (linear head), so the margin term uses
    the softmax probability margin p1 - p2 in [0, 1] in place of l / 2.
  * With S copies, the SWAP test gives ancilla 0 with probability (1 + F) / 2;
    we sample that and estimate F = 2 * (zeros / S) - 1.
  * The margin term is also measured: S further copies are reconstructed, passed
    through the classifier and read out (S shots in the classifier's readout basis),
    and the margin is computed from those estimated expectation values. The full
    score therefore uses 2S copies per input in total, the fidelity-only score S.
    (Before 4 Dec 2026 the margin was computed exactly at every budget, which gave
    the full score free, noiseless output information at low copy counts.)
"""
from __future__ import annotations

import numpy as np
import torch
import torch.nn.functional as Fn
from torch import nn

from attacks.qsuap import rot_mats
from models import simulator as sim


class QAE(nn.Module):
    def __init__(self, n: int = 8, k: int = 5, layers: int = 4):
        super().__init__()
        self.n, self.k, self.layers = n, k, layers
        self.theta = nn.Parameter(torch.rand(layers, n, 3) * 2 * np.pi)
        self.register_buffer("ring", sim.cnot_chain_permutation(sim.ring_pairs(n), n))
        self.register_buffer("inv_ring", torch.argsort(self.ring))
        idx = torch.arange(2**n)
        self.register_buffer("trash_zero", (idx % (2 ** (n - k))) == 0)  # trash = last n-k qubits

    def encode(self, psi: torch.Tensor) -> torch.Tensor:
        psi = psi.to(sim.CDTYPE)
        for l in range(self.layers):
            U = rot_mats(self.theta[l, :, 0], self.theta[l, :, 1], self.theta[l, :, 2])
            for q in range(self.n):
                psi = sim.apply_1q(psi, U[q], q, self.n)
            psi = psi[:, self.ring]
        return psi

    def decode(self, chi: torch.Tensor) -> torch.Tensor:
        """Inverse of encode."""
        for l in reversed(range(self.layers)):
            chi = chi[:, self.inv_ring]
            U = rot_mats(self.theta[l, :, 0], self.theta[l, :, 1], self.theta[l, :, 2])
            for q in reversed(range(self.n)):
                chi = sim.apply_1q(chi, U[q].conj().T, q, self.n)
        return chi

    def fidelity(self, psi: torch.Tensor) -> torch.Tensor:
        chi = self.encode(psi)
        return (chi.abs() ** 2 * self.trash_zero).sum(1)

    def reconstruction_components(self, psi: torch.Tensor):
        """Pure components |psi_b> (unnormalised) with rho_out = sum_b |psi_b><psi_b|."""
        chi = self.encode(psi)
        B, m = chi.shape[0], 2 ** (self.n - self.k)
        blocks = chi.reshape(B, 2**self.k, m)  # latent index x trash index
        comps = []
        for b in range(m):
            c = torch.zeros_like(blocks)
            c[:, :, 0] = blocks[:, :, b]  # move trash value b to |0...0>
            comps.append(self.decode(c.reshape(B, -1)))
        return comps


def train_qae(qae: QAE, X: torch.Tensor, epochs: int = 10, lr: float = 0.1, batch_size: int = 64, seed: int = 0, log=None):
    torch.manual_seed(seed)
    opt = torch.optim.Adam(qae.parameters(), lr=lr)
    for ep in range(epochs):
        perm = torch.randperm(len(X))
        tot, nb = 0.0, 0
        for s in range(0, len(X), batch_size):
            loss = (1 - qae.fidelity(X[perm[s:s + batch_size]])).mean()
            opt.zero_grad()
            loss.backward()
            opt.step()
            tot += loss.item()
            nb += 1
        if log:
            log(f"  QAE k={qae.k} epoch {ep + 1}: 1 - F = {tot / nb:.4f}")
    return qae


_H = torch.tensor([[1, 1], [1, -1]], dtype=sim.CDTYPE) / np.sqrt(2)
_SDG = torch.tensor([[1, 0], [0, -1j]], dtype=sim.CDTYPE)


def _basis_probs(model, states: torch.Tensor) -> torch.Tensor:
    """Computational-basis probabilities after rotating every qubit into the model's readout basis."""
    if model.readout_basis == "Y":  # H S^dagger maps Y to Z
        U = _H @ _SDG
        for q in range(model.n):
            states = sim.apply_1q(states, U, q, model.n)
    return states.abs() ** 2


@torch.no_grad()
def reconstruction_probs(qae: QAE, model, X: torch.Tensor, bs: int = 256, shots: int | None = None,
                         seed: int = 0) -> np.ndarray:
    """Classifier class probabilities on the QAE reconstruction (a mixed state).

    shots=None: exact readout expectation values. shots=S: the readout is estimated from
    S measurements of the classifier's output state (one shot per reconstructed copy).
    """
    model.eval()
    g = torch.Generator().manual_seed(seed)
    shifts = torch.arange(model.n - 1, -1, -1)
    out = []
    for i in range(0, len(X), bs):
        comps = qae.reconstruction_components(X[i:i + bs])
        readout, p = 0, 0
        for c in comps:
            w = (c.abs() ** 2).sum(1, keepdim=True).real
            st, _ = model.states(c / w.clamp_min(1e-12).sqrt())
            if shots is None:
                readout = readout + w * model.readout(st)
            else:
                p = p + w * _basis_probs(model, st)
        if shots is not None:
            idx = torch.multinomial(p / p.sum(1, keepdim=True), shots, replacement=True, generator=g)
            bits = (idx[..., None] >> shifts) & 1
            readout = (1 - 2 * bits.float()).mean(1)
        out.append(Fn.softmax(model.head(model.norm(readout)), 1))
    return torch.cat(out).numpy()


@torch.no_grad()
def qae_scores(qae: QAE, model, X: torch.Tensor, shots: int | None, seed: int = 0, bs: int = 512):
    """Anomaly scores (higher = more suspicious): fidelity-only (S copies) and full QAE++ (2S copies)."""
    F = torch.cat([qae.fidelity(X[i:i + bs]) for i in range(0, len(X), bs)]).numpy().astype(np.float64)
    F = np.clip(F, 0, 1)
    if shots is not None:
        rng = np.random.default_rng(seed)
        F = 2 * rng.binomial(shots, (1 + F) / 2) / shots - 1
    p = np.sort(reconstruction_probs(qae, model, X, shots=shots, seed=seed + 1), axis=1)
    margin = p[:, -1] - p[:, -2]
    return {"fidelity": -F, "full": -(F + margin)}
