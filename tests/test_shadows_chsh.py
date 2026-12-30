import numpy as np
import pennylane as qml
import torch

from defenses import chsh, shadows
from defenses.features import exact_local_features
from models import simulator as sim


def _random_state(n, seed=0):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=2**n) + 1j * rng.normal(size=2**n)
    return torch.tensor(v / np.linalg.norm(v), dtype=sim.CDTYPE)[None]


def test_shadow_estimates_converge_to_exact():
    n = 3
    pairs = [(0, 1), (1, 2), (2, 0)]
    st = _random_state(n)
    exact = exact_local_features(st, n, pairs)
    est = shadows.shadow_features(st, n, 30000, pairs, seed=0)
    assert np.abs(est["single"] - exact["single"]).max() < 0.05
    assert np.abs(est["pair"] - exact["pair"]).max() < 0.1


def test_pennylane_shadow_convention_matches_ours():
    """Snapshots from qml.classical_shadow go through our estimator unchanged."""
    n = 2
    dev = qml.device("default.qubit", wires=n)

    @qml.set_shots(20000)
    @qml.qnode(dev)
    def snap():
        qml.RY(0.9, wires=0)
        qml.RX(0.4, wires=1)
        qml.CNOT(wires=[0, 1])
        qml.S(wires=1)
        return qml.classical_shadow(wires=range(n))

    @qml.qnode(dev)
    def state():
        qml.RY(0.9, wires=0)
        qml.RX(0.4, wires=1)
        qml.CNOT(wires=[0, 1])
        qml.S(wires=1)
        return qml.state()

    bits, rec = snap()
    est = shadows.estimate_local(np.asarray(bits)[None], np.asarray(rec)[None], [(0, 1)])
    exact = exact_local_features(torch.tensor(np.asarray(state()), dtype=sim.CDTYPE)[None], n, [(0, 1)])
    assert np.abs(est["single"] - exact["single"]).max() < 0.06
    assert np.abs(est["pair"] - exact["pair"]).max() < 0.12


def test_chsh_bell_product_and_mixed():
    bell = torch.tensor([1, 0, 0, 1], dtype=sim.CDTYPE)[None] / np.sqrt(2)
    T = exact_local_features(bell, 2, [(0, 1)])["pair"][:, 0]
    assert np.isclose(chsh.chsh_max(T)[0], chsh.TSIRELSON, atol=1e-5)
    assert np.isclose(chsh.violation(chsh.chsh_max(T))[0], 1.0, atol=1e-5)
    prod = torch.tensor([1, 0, 0, 0], dtype=sim.CDTYPE)[None]
    T = exact_local_features(prod, 2, [(0, 1)])["pair"][:, 0]
    assert np.isclose(chsh.chsh_max(T)[0], 2.0, atol=1e-5)
    assert chsh.violation(chsh.chsh_max(T))[0] == 0.0
    assert np.isclose(chsh.chsh_max(np.zeros((1, 3, 3)))[0], 0.0)


def test_fast_sampler_matches_reference_distribution():
    """Fast (all-settings) and reference (per-snapshot) samplers give the same statistics."""
    n = 4
    pairs = [(0, 1), (1, 2), (2, 3), (3, 0)]
    st = torch.cat([_random_state(n, s) for s in range(3)])
    exact = exact_local_features(st, n, pairs)
    fast = shadows.estimate_local(*shadows.sample_shadows(st, n, 40000, seed=1), pairs)
    ref = shadows.estimate_local(*shadows.sample_shadows_per_snapshot(st, n, 40000, seed=2), pairs)
    for est in (fast, ref):
        assert np.abs(est["single"] - exact["single"]).max() < 0.05
        assert np.abs(est["pair"] - exact["pair"]).max() < 0.1
    # same spread of single-snapshot estimates: compare variance of mean over 200 repeats of 64 snapshots
    b1, r1 = shadows.sample_shadows(st[:1], n, 64 * 200, seed=3)
    b2, r2 = shadows.sample_shadows_per_snapshot(st[:1], n, 64 * 200, seed=4)
    def spread(b, r):
        e = shadows.estimate_local(b.reshape(200, 64, n), r.reshape(200, 64, n), pairs)["single"]
        return e.std(axis=0)
    s1, s2 = spread(b1, r1), spread(b2, r2)
    assert np.allclose(s1, s2, rtol=0.25, atol=0.02)
    # recipes are uniform over X, Y, Z
    assert np.abs(np.bincount(r1.ravel(), minlength=3) / r1.size - 1 / 3).max() < 0.01
