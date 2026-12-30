"""Quantum-state backdoor (Option B, RQ1).

Trigger: a unitary V(phi) applied to the input state, as in QuGAP-U (Anil et al.,
AAAI 2024): a parameterized circuit with no ancillas whose all-zero parameters
give the identity, trained against a classifier under a fidelity constraint.
Zhao et al. (Adv. Quantum Technol. 2026) use such quantum-state universal
adversarial perturbations as backdoor triggers on quantum datasets.

Circuit: `layers` x [RZ RY RZ on every qubit, then ZZ rotations exp(-i t/2 Z_i Z_j)
on a ring]. QuGAP-U uses 30 layers for the Ising data. It replaces CNOTs so that
zero parameters give the identity; we use ZZ rotations for the same reason.

Attack pipeline (three stages, after Zhao et al. 2025, "black-box backdoor"):
  1. train a clean surrogate classifier on attacker-held clean data;
  2. train a TARGETED trigger against the surrogate with a minimum mean fidelity F*;
  3. poison p% of the training set (non-target states -> V|psi>, label -> target)
     and train the victim from scratch.

Deviation from QuGAP-U, stated: QuGAP-U uses L_fool + alpha (1 - F)^2 and reports
results at minimum-fidelity thresholds without giving alpha. To hit each threshold
exactly we use L_fool + alpha * max(0, F* - mean F)^2, then shrink all parameters
by a common factor (bisection) if the mean fidelity is still below F*.
"""
from __future__ import annotations

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

from models import simulator as sim


class UnitaryTrigger(nn.Module):
    def __init__(self, n: int = 8, layers: int = 30):
        super().__init__()
        self.n, self.layers = n, layers
        self.rot = nn.Parameter(torch.zeros(layers, 3 * n))
        self.zz = nn.Parameter(torch.zeros(layers, n))
        k = np.arange(2**n)
        z = 1 - 2 * ((k[:, None] >> (n - 1 - np.arange(n))) & 1)
        signs = np.stack([z[:, i] * z[:, (i + 1) % n] for i in range(n)])  # (n, 2**n)
        self.register_buffer("zz_signs", torch.tensor(signs, dtype=torch.float32))
        self.scale = 1.0  # set by calibrate_fidelity

    def forward(self, psi: torch.Tensor) -> torch.Tensor:
        n, s = self.n, self.scale
        psi = psi.to(sim.CDTYPE)
        for l in range(self.layers):
            r = self.rot[l] * s
            for q in range(n):
                U = sim.rz(r[2 * n + q]) @ sim.ry(r[n + q]) @ sim.rz(r[q])
                psi = sim.apply_1q(psi, U, q, n)
            phase = -0.5 * (self.zz[l] * s) @ self.zz_signs  # (2**n,)
            psi = psi * torch.polar(torch.ones_like(phase), phase)
        return psi


def fidelity(psi: torch.Tensor, phi: torch.Tensor) -> torch.Tensor:
    """|<psi|phi>|^2 per row."""
    return (psi.conj() * phi).sum(1).abs() ** 2


def as_state(x) -> torch.Tensor:
    return torch.as_tensor(x).to(sim.CDTYPE)


@torch.no_grad()
def apply_trigger(trigger, psi, bs: int = 500) -> torch.Tensor:
    psi = as_state(psi)
    return torch.cat([trigger(psi[i:i + bs]) for i in range(0, len(psi), bs)])


@torch.no_grad()
def mean_fidelity(trigger, psi) -> float:
    psi = as_state(psi)
    return fidelity(psi, apply_trigger(trigger, psi)).mean().item()


def calibrate_fidelity(trigger, psi, f_star: float, iters: int = 30) -> float:
    """Shrink parameters by a common factor until mean fidelity >= f_star."""
    trigger.scale = 1.0
    if mean_fidelity(trigger, psi) >= f_star:
        return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(iters):
        mid = (lo + hi) / 2
        trigger.scale = mid
        if mean_fidelity(trigger, psi) >= f_star:
            lo = mid
        else:
            hi = mid
    trigger.scale = lo
    return lo


def train_trigger(trigger, model, psi_src, target: int, f_star: float, epochs: int = 10,
                  batch_size: int = 50, lr: float = 1e-3, alpha: float = 100.0, seed: int = 0, log=print):
    """Targeted, fidelity-constrained trigger (QuGAP-U settings: Adam lr 1e-3, beta1 0.5, batch 50, 10 epochs)."""
    torch.manual_seed(seed)
    model.eval()
    for p in model.parameters():
        p.requires_grad_(False)
    opt = torch.optim.Adam(trigger.parameters(), lr=lr, betas=(0.5, 0.999))
    psi_src = as_state(psi_src)
    tgt = torch.full((batch_size,), target)
    for ep in range(epochs):
        perm = torch.randperm(len(psi_src))
        tot = np.zeros(3)
        nb = 0
        for s in range(0, len(psi_src) - batch_size + 1, batch_size):
            x = psi_src[perm[s:s + batch_size]]
            out = trigger(x)
            l_fool = F.cross_entropy(model(out), tgt)
            fid = fidelity(x, out).mean()
            loss = l_fool + alpha * F.relu(f_star - fid) ** 2
            opt.zero_grad()
            loss.backward()
            opt.step()
            tot += [loss.item(), l_fool.item(), fid.item()]
            nb += 1
        log(f"  trigger ep{ep + 1}: loss={tot[0] / nb:.4f} fool={tot[1] / nb:.4f} fid={tot[2] / nb:.4f}")
    for p in model.parameters():
        p.requires_grad_(True)
    scale = calibrate_fidelity(trigger, psi_src, f_star)
    return {"scale": scale, "mean_fidelity": mean_fidelity(trigger, psi_src)}


def train_classifier(model, psi, y, epochs: int = 15, batch_size: int = 64, lr: float = 0.01, seed: int = 0):
    torch.manual_seed(seed)
    X = as_state(psi)
    Y = torch.as_tensor(y)
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    model.train()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for s in range(0, len(X), batch_size):
            i = perm[s:s + batch_size]
            if len(i) < 2:
                continue
            loss = F.cross_entropy(model(X[i]), Y[i])
            opt.zero_grad()
            loss.backward()
            opt.step()
    model.eval()
    return model


@torch.no_grad()
def predict_states(model, psi, bs: int = 500) -> np.ndarray:
    X = as_state(psi)
    return torch.cat([model(X[i:i + bs]).argmax(1) for i in range(0, len(X), bs)]).numpy()


def poison(psi, y, trigger, target: int, rate: float, rng: np.random.Generator):
    """BadNets-style poisoning: rate * N non-target states -> V|psi>, label -> target."""
    psi = as_state(psi).clone()
    y = np.array(y).copy()
    n_p = int(round(rate * len(y)))
    cand = np.where(y != target)[0]
    idx = rng.choice(cand, n_p, replace=False)
    psi[idx] = apply_trigger(trigger, psi[idx])
    y[idx] = target
    is_poison = np.zeros(len(y), dtype=bool)
    is_poison[idx] = True
    return psi, y, is_poison
