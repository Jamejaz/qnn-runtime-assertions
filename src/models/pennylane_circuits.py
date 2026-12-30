"""The same QNN circuits written in PennyLane.

Use these to (a) check the fast simulator (tests/test_simulator.py) and (b) run
the detectors on a real device, e.g. IBM Quantum through the
pennylane-qiskit plugin. Parameters come straight from a trained `QNN`:

    theta = model.theta.detach().numpy()
    circuit = make_state_qnode("qnn1", 8, 10)
    state = circuit(x_256, theta)
"""
from __future__ import annotations

import numpy as np
import pennylane as qml


def _ansatz(arch: str, n: int, theta: np.ndarray, n_layers: int):
    for l in range(n_layers):
        th = theta[l]
        if arch in ("qnn1", "qnn2"):
            a, b, c = th[:n], th[n : 2 * n], th[2 * n :]
            for q in range(n):
                if arch == "qnn1":
                    qml.RX(a[q], wires=q)
                    qml.RY(b[q], wires=q)
                    qml.RZ(c[q], wires=q)
                else:
                    qml.RZ(a[q], wires=q)
                    qml.RY(b[q], wires=q)
                    qml.RZ(c[q], wires=q)
            for q in range(n):
                qml.CNOT(wires=[q, (q + 1) % n])
        else:
            m = n - 1
            for q in range(m):
                qml.PauliRot(th[q], "ZX", wires=[q, q + 1])
            for q in range(m):
                qml.IsingXX(th[m + q], wires=[q, q + 1])


def make_state_qnode(arch: str, n: int, depth: int, device=None):
    """QNode returning the state after `n_layers` layers (default: all)."""
    dev = device or qml.device("default.qubit", wires=n)

    @qml.qnode(dev)
    def circuit(x, theta, n_layers=depth):
        qml.AmplitudeEmbedding(x, wires=range(n), normalize=True)
        _ansatz(arch, n, theta, n_layers)
        return qml.state()

    return circuit


def make_shadow_qnode(arch: str, n: int, depth: int, shots: int, device=None):
    """QNode returning classical-shadow snapshots (bits, recipes) after `n_layers`.

    recipes: 0 = X, 1 = Y, 2 = Z, same convention as defenses/shadows.py, so the
    output goes straight into `shadows.estimate_local`. Pass a hardware device
    (e.g. qml.device("qiskit.remote", wires=n, backend=...)) to run on a QPU.
    """
    dev = device or qml.device("default.qubit", wires=n)

    @qml.set_shots(shots)
    @qml.qnode(dev)
    def circuit(x, theta, n_layers=depth):
        qml.AmplitudeEmbedding(x, wires=range(n), normalize=True)
        _ansatz(arch, n, theta, n_layers)
        return qml.classical_shadow(wires=range(n))

    return circuit
