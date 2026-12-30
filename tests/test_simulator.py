import numpy as np
import pennylane as qml
import pytest
import torch

from models import simulator as sim
from models.pennylane_circuits import make_state_qnode
from models.qnn import QNN


@pytest.mark.parametrize("arch", ["qnn1", "qnn2", "qnn3"])
def test_matches_pennylane(arch):
    torch.manual_seed(0)
    n, d = 4, 3
    m = QNN(n, d, arch, n_classes=3)
    x = torch.rand(3, 2**n)
    with torch.no_grad():
        st, rec = m.states(x, layers=[1, 2])
    qn = make_state_qnode(arch, n, d)
    th = m.theta.detach().double().numpy()
    for b in range(3):
        xb = x[b].double().numpy()
        assert np.allclose(st[b].numpy(), qn(xb, th), atol=1e-5)
        assert np.allclose(rec[1][b].numpy(), qn(xb, th, n_layers=1), atol=1e-5)


def test_local_expvals_and_rdm_match_pennylane():
    n = 3
    dev = qml.device("default.qubit", wires=n)

    @qml.qnode(dev)
    def c(obs):
        qml.RY(0.7, wires=0)
        qml.CNOT(wires=[0, 1])
        qml.RX(0.3, wires=2)
        qml.RY(1.1, wires=1)
        qml.CZ(wires=[1, 2])
        return [qml.expval(o) for o in obs]

    @qml.qnode(dev)
    def state():
        qml.RY(0.7, wires=0)
        qml.CNOT(wires=[0, 1])
        qml.RX(0.3, wires=2)
        qml.RY(1.1, wires=1)
        qml.CZ(wires=[1, 2])
        return qml.state()

    st = torch.tensor(np.asarray(state()), dtype=sim.CDTYPE)[None]
    ev = sim.local_expvals(st, n)[0].numpy()
    ref = c([P(q) for q in range(n) for P in (qml.PauliX, qml.PauliY, qml.PauliZ)])
    assert np.allclose(ev.reshape(-1), np.array(ref), atol=1e-5)
    from defenses.features import exact_local_features
    T = exact_local_features(st, n, pairs=[(0, 2)])["pair"][0, 0]
    Ps = (qml.PauliX, qml.PauliY, qml.PauliZ)
    ref = np.array(c([Ps[a](0) @ Ps[b](2) for a in range(3) for b in range(3)])).reshape(3, 3)
    assert np.allclose(T, ref, atol=1e-5)


def test_cnot_ring_is_permutation_of_basis():
    perm = sim.cnot_chain_permutation(sim.ring_pairs(5), 5).numpy()
    assert sorted(perm.tolist()) == list(range(32))


def test_states_are_normalised_and_gradients_flow():
    m = QNN(8, 2, "qnn1")
    x = torch.rand(4, 256)
    logits, st = m(x, return_state=True)
    assert torch.allclose(st.abs().pow(2).sum(1), torch.ones(4), atol=1e-5)
    logits.sum().backward()
    assert m.theta.grad is not None and torch.isfinite(m.theta.grad).all()
