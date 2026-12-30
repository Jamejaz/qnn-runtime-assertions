"""The three QNN architectures used by Q-DIBA (arXiv:2607.11843, Sec. IV).

* qnn1: RX-RY-RZ on every qubit, then a ring of CNOTs. Readout: Pauli-Z.
* qnn2: RZ-RY-RZ on every qubit, then a ring of CNOTs. Readout: Pauli-Z.
* qnn3: RZX then RXX on every adjacent pair (a chain). Readout: Pauli-Y.
* sel: the strongly entangling / circuit-centric family of Schuld, Bocharov,
  Svore & Wiebe (Phys. Rev. A 101, 032308, 2020), as PennyLane's StronglyEntanglingLayers with its default
  ranges: in layer l, Rot(phi, theta, omega) = RZ(omega) RY(theta) RZ(phi) on every qubit, then
  CNOT(i, (i + r) mod n) for i = 0..n-1 with r = (l mod (n - 1)) + 1. Readout: Pauli-Z. This is the family
  Zhao et al. 2026 cite for their QNN1; with r = 1 in every layer it reduces to qnn2.

Inputs are 16x16 images (256 values) amplitude-encoded into 8 qubits.

Assumptions where the paper is silent (check against the paper's code if it is
released):
* The n expectation values go through a trainable linear layer to give the
  class logits. The paper only says they are "converted to classical
  information".
* qnn3 applies RZX on all adjacent pairs, then RXX on all adjacent pairs, in a
  linear chain (no wrap-around).
* Parameters start uniformly in [0, 2*pi).
"""
from __future__ import annotations

import math

import torch
from torch import nn

from . import simulator as sim

ARCHS = ("qnn1", "qnn2", "qnn3", "sel")
READOUT = {"qnn1": "Z", "qnn2": "Z", "qnn3": "Y", "sel": "Z"}


def n_params_per_layer(arch: str, n: int) -> int:
    return 3 * n if arch in ("qnn1", "qnn2", "sel") else 2 * (n - 1)


class QNN(nn.Module):
    def __init__(self, n_qubits: int = 8, depth: int = 10, arch: str = "qnn1", n_classes: int = 10,
                 readout_norm: str = "none"):
        super().__init__()
        if arch not in ARCHS:
            raise ValueError(f"arch must be one of {ARCHS}")
        self.n, self.depth, self.arch, self.n_classes = n_qubits, depth, arch, n_classes
        k = n_params_per_layer(arch, n_qubits)
        self.theta = nn.Parameter(torch.rand(depth, k) * 2 * math.pi)
        self.readout_norm = readout_norm
        # Optional classical normalization of the n expectation values before the
        # linear head. Deep random circuits give small expectation values, which
        # slows training; BatchNorm rescales them. It does not touch the quantum
        # state, so the detectors see exactly the same circuit either way.
        self.norm = nn.BatchNorm1d(n_qubits) if readout_norm == "batchnorm" else nn.Identity()
        self.head = nn.Linear(n_qubits, n_classes)
        self.register_buffer("ring_perm", sim.cnot_chain_permutation(sim.ring_pairs(n_qubits), n_qubits))
        if arch == "sel":  # one CNOT pattern per range r = 1 .. n-1 (PennyLane's default ranges cycle through them)
            self.register_buffer("sel_perms", torch.stack([
                sim.cnot_chain_permutation([(i, (i + r) % n_qubits) for i in range(n_qubits)], n_qubits)
                for r in range(1, n_qubits)]))

    # ------------------------------------------------------------------ circuit
    def _layer(self, state: torch.Tensor, l: int) -> torch.Tensor:
        n, th = self.n, self.theta[l]
        if self.arch in ("qnn1", "qnn2", "sel"):
            a, b, c = th[:n], th[n : 2 * n], th[2 * n :]
            for q in range(n):
                if self.arch == "qnn1":
                    U = sim.rz(c[q]) @ sim.ry(b[q]) @ sim.rx(a[q])  # RX applied first
                else:  # qnn2 and sel: Rot(phi=a, theta=b, omega=c) = RZ(c) RY(b) RZ(a)
                    U = sim.rz(c[q]) @ sim.ry(b[q]) @ sim.rz(a[q])
                state = sim.apply_1q(state, U, q, n)
            state = state[:, self.ring_perm] if self.arch != "sel" else state[:, self.sel_perms[l % (n - 1)]]
        else:
            m = n - 1
            for q in range(m):
                state = sim.apply_2q_adjacent(state, sim.rzx(th[q]), q, n)
            for q in range(m):
                state = sim.apply_2q_adjacent(state, sim.rxx(th[m + q]), q, n)
        return state

    def states(self, x: torch.Tensor, layers: list[int] | None = None):
        """Run the circuit.

        Returns the post-ansatz state (B, 2**n) and, if `layers` is given, a dict
        {l: state after layer l} (l counts from 1; 0 is the encoded input).
        """
        # Classical vectors are amplitude-encoded; complex tensors are taken to be
        # quantum states already (quantum-data setting, e.g. triggered states).
        state = x.to(sim.CDTYPE) if torch.is_complex(x) else sim.amplitude_encode(x)
        record = {}
        if layers is not None and 0 in layers:
            record[0] = state
        for l in range(self.depth):
            state = self._layer(state, l)
            if layers is not None and (l + 1) in layers:
                record[l + 1] = state
        return state, record

    @property
    def readout_basis(self) -> str:
        return READOUT[self.arch]

    def readout(self, state: torch.Tensor) -> torch.Tensor:
        """Expectation values the model measures: (B, n)."""
        ev = sim.local_expvals(state, self.n)
        return ev[..., 2] if READOUT[self.arch] == "Z" else ev[..., 1]

    def forward(self, x: torch.Tensor, return_state: bool = False):
        state, _ = self.states(x)
        logits = self.head(self.norm(self.readout(state)))
        return (logits, state) if return_state else logits
