"""Tests for the Option B code: quantum dataset, QS-UAP generator, shot readout."""
import numpy as np
import pennylane as qml
import torch

from attacks.qsuap import QSUAPGenerator, loss_dkd, loss_freq, loss_target, rot_mats
from defenses.shots import z_readout
from experiments.quantum_data import ground_state, tim_hamiltonian
from models import simulator as sim


def test_tim_hamiltonian_matches_pennylane():
    n, g = 4, 0.7
    coeffs = [-1.0] * (n - 1) + [-g] * n
    ops = [qml.PauliZ(i) @ qml.PauliZ(i + 1) for i in range(n - 1)] + [qml.PauliX(i) for i in range(n)]
    ref = qml.matrix(qml.Hamiltonian(coeffs, ops), wire_order=range(n))
    assert np.allclose(tim_hamiltonian(n, g), ref)
    psi = ground_state(n, g)
    e0 = np.linalg.eigvalsh(ref)[0]
    assert np.isclose(psi @ tim_hamiltonian(n, g) @ psi, e0)


def test_rot_matches_pennylane():
    a, b, c = 0.3, -0.7, 1.1
    U = rot_mats(torch.tensor([a]), torch.tensor([b]), torch.tensor([c]))[0].numpy()
    assert np.allclose(U, qml.matrix(qml.Rot(a, b, c, wires=0)), atol=1e-6)


def test_qsuap_generator_matches_pennylane_and_starts_at_identity():
    n, L = 4, 3
    x = torch.rand(2, 2**n)
    x = (x / x.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    # Zero parameters: an even number of CZ rings multiplies to the identity (CZ^2 = I),
    # so the paper's 50-layer generator starts at the identity map.
    assert torch.allclose(QSUAPGenerator(n, 50)(x), x, atol=1e-6)
    g = QSUAPGenerator(n, L)
    with torch.no_grad():
        g.theta.uniform_(-0.5, 0.5)
    th = g.theta.detach().double().numpy()
    dev = qml.device("default.qubit", wires=n)

    @qml.qnode(dev)
    def circ(v):
        qml.StatePrep(v, wires=range(n))
        for l in range(L):
            for q in range(n):
                qml.Rot(*th[l, q], wires=q)
            for q in range(n):
                qml.CZ(wires=[q, (q + 1) % n])
        return qml.state()

    with torch.no_grad():
        out = g(x)
    for b in range(2):
        assert np.allclose(out[b].numpy(), circ(x[b].numpy().astype(np.complex128)), atol=1e-5)


def test_losses_behave():
    logits = torch.tensor([[5.0, 0.0, 0.0, 0.0], [0.0, 5.0, 0.0, 0.0]])
    assert loss_target(logits[:1], 0).item() == -5.0  # already target-confident: capped at -k? no, -5 > -10
    assert loss_target(logits[1:], 0).item() == 5.0
    assert loss_dkd(logits, logits, 0).abs().item() < 1e-6  # identical student/teacher
    x = torch.rand(3, 256).to(sim.CDTYPE)
    assert loss_freq(x, x).item() == 0.0


def test_shot_readout_converges():
    torch.manual_seed(0)
    v = torch.randn(4, 16) + 1j * torch.randn(4, 16)
    st = (v / v.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    exact = z_readout(st, 4, None)
    est = z_readout(st, 4, 200000, seed=1)
    assert np.abs(est - exact).max() < 0.01


def test_qae_inverse_and_reconstruction():
    from defenses.qae import QAE
    torch.manual_seed(0)
    q = QAE(6, 3, 2)
    v = torch.randn(4, 64) + 1j * torch.randn(4, 64)
    x = (v / v.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    with torch.no_grad():
        assert torch.allclose(q.decode(q.encode(x)), x, atol=1e-5)
        comps = q.reconstruction_components(x)
        assert torch.allclose(sum((c.abs() ** 2).sum(1) for c in comps), torch.ones(4), atol=1e-5)
        chi = q.encode(x) * q.trash_zero  # a state whose trash is already |0...0>
        y = q.decode(chi / chi.norm(dim=1, keepdim=True))
        assert torch.allclose(q.fidelity(y), torch.ones(4), atol=1e-5)


def test_qae_margin_readout_is_shot_limited():
    """Sampled readout of the reconstruction converges to the exact one (Z and Y readout
    bases), and a small budget really adds noise (the margin is no longer free)."""
    from defenses.qae import QAE, reconstruction_probs
    from models.qnn import QNN
    torch.manual_seed(0)
    v = torch.randn(6, 64) + 1j * torch.randn(6, 64)
    x = (v / v.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    q = QAE(6, 4, 2)
    for arch in ("qnn1", "qnn3"):
        m = QNN(6, 2, arch, n_classes=4)
        m.eval()
        exact = reconstruction_probs(q, m, x)
        big = reconstruction_probs(q, m, x, shots=400000, seed=1)
        small = reconstruction_probs(q, m, x, shots=4, seed=1)
        assert np.abs(big - exact).max() < 0.01, arch
        assert np.abs(small - exact).max() > 0.01, arch


def test_real_trigger_keeps_states_real_and_odd_y_zero():
    from attacks.qsuap import QSUAPGenerator
    from defenses.features import exact_local_features
    torch.manual_seed(0)
    g = QSUAPGenerator(4, 6, real=True)
    with torch.no_grad():
        g.theta.uniform_(-0.5, 0.5)
        x = torch.rand(5, 16)
        x = (x / x.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
        y = g(x)
    assert y.imag.abs().max() < 1e-6  # stays real
    f = exact_local_features(y, 4, [(0, 1), (1, 2)])
    assert np.abs(f["single"][..., 1]).max() < 1e-6  # <Y_q> = 0
    assert np.abs(f["pair"][:, :, 1, 0]).max() < 1e-6 and np.abs(f["pair"][:, :, 0, 1]).max() < 1e-6  # <Y X>, <X Y> = 0


def test_fidelity_calibration_and_generator_io(tmp_path):
    from attacks.qsuap import QSUAPGenerator, calibrate_fidelity, load_generator, mean_fidelity, save_generator
    torch.manual_seed(1)
    g = QSUAPGenerator(4, 6)
    with torch.no_grad():
        g.theta.uniform_(-0.5, 0.5)
    x = torch.rand(20, 16)
    x = (x / x.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    for f_star in (0.5, 0.9, 0.99):
        s = calibrate_fidelity(g, x, f_star)
        assert 0.0 <= s <= 1.0 and mean_fidelity(g, x) >= f_star - 1e-6
    save_generator(g, tmp_path / "g.pt")
    g2 = load_generator(tmp_path / "g.pt")
    assert g2.scale == g.scale and torch.allclose(g2(x), g(x), atol=1e-6)
    torch.save(QSUAPGenerator(8, 50).state_dict(), tmp_path / "old.pt")  # first-run format
    assert load_generator(tmp_path / "old.pt").scale == 1.0


def test_projected_training_keeps_the_fidelity_constraint():
    """constraint="project": every batch is pulled back inside F >= F*, so the trigger is
    optimised inside the constraint; the shrink mode only fixes it at the end."""
    from attacks.qsuap import QSUAPGenerator, mean_fidelity, project_batch, train_qsuap
    from models.qnn import QNN
    torch.manual_seed(2)
    x = torch.rand(40, 16)
    x = (x / x.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    g = QSUAPGenerator(4, 6)
    with torch.no_grad():
        g.theta.uniform_(-0.5, 0.5)
        before = g.theta.clone()
        s = project_batch(g, x[:16], 0.95)
    assert 0.0 <= s < 1.0 and torch.allclose(g.theta, before * s)
    assert mean_fidelity(g, x[:16]) >= 0.95 - 1e-6
    with torch.no_grad():
        assert project_batch(g, x[:16], 0.5) == 1.0  # already feasible: unchanged
    m = QNN(4, 2, "qnn1", n_classes=2)
    m.eval()
    for mode in ("project", "shrink"):
        g = QSUAPGenerator(4, 6)
        hist = train_qsuap(g, m, x, t=0, epochs=3, batch_size=8, lr=0.05, seed=0, log=lambda _: None,
                           f_star=0.9, constraint=mode)
        assert mean_fidelity(g, x) >= 0.9 - 1e-6, mode
        if mode == "project":  # feasible after every epoch (batch projection; small slack for batch vs full set)
            assert all(h["mean_fidelity"] >= 0.88 for h in hist if "epoch" in h)


def test_realness_score_unbiased_and_zero_on_real_states():
    """The realness U-statistic estimates sum <P>^2 over odd-Y Paulis without bias: ~0 on real states,
    ~ the exact value on complex states (8 qubits, many snapshots)."""
    from defenses import features, shadows
    from experiments.rq2_controls import PAIRS, realness_exact, realness_shadow
    torch.manual_seed(3)
    v = torch.randn(12, 256) + 1j * torch.randn(12, 256)
    cplx = (v / v.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    w = torch.randn(12, 256)
    real = (w / w.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    S = 20000
    for X, is_real in ((real, True), (cplx, False)):
        bits, rec = shadows.sample_shadows(X, 8, S, seed=1)
        est = realness_shadow(bits, rec, S)
        ex = realness_exact(features.exact_local_features(X, 8, PAIRS))
        if is_real:
            assert np.abs(ex).max() < 1e-10
            assert abs(est.mean()) < 0.01
        else:
            assert ex.mean() > 0.01
            assert abs(est.mean() - ex.mean()) < 0.15 * ex.mean() + 0.01


def test_independent_model_is_fixed_by_its_seed():
    """The shared independent clean model must depend only on its seed, whatever RNG calls came before
    (7 Dec fix: it used to be built before seeding)."""
    from experiments.rq1_control import independent_model
    args = {"depth": 2, "arch": "qnn1", "readout_norm": "batchnorm", "epochs": 1}
    torch.manual_seed(0)
    X = torch.randn(16, 256) + 0j
    X = (X / X.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    y = np.arange(16) % 4
    a = independent_model(args, X, y, 1001)
    torch.rand(37)  # disturb the global RNG between the two calls
    b = independent_model(args, X, y, 1001)
    c = independent_model(args, X, y, 1002)
    sa, sb, sc = a.state_dict(), b.state_dict(), c.state_dict()
    assert all(torch.equal(sa[k], sb[k]) for k in sa)
    assert not all(torch.equal(sa[k], sc[k]) for k in sa)


def test_realness_null_is_calibrated_on_real_states():
    """The per-input realness test (no trusted set) must hold its nominal false-positive rate on real states,
    and its standardized statistic must have mean ~0 and sd ~1 (exact null variance of a degenerate U-statistic)."""
    from defenses import shadows
    from experiments.realness_null import realness_test
    torch.manual_seed(5)
    w = torch.randn(400, 256)
    real = (w / w.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    v = torch.randn(100, 256) + 1j * torch.randn(100, 256)
    cplx = (v / v.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    S = 512
    bits, rec = shadows.sample_shadows(real, 8, S, seed=2)
    _, z, p = realness_test(bits, rec, S)
    assert abs(z.mean()) < 0.2 and 0.8 < z.std() < 1.2
    assert 0.02 <= np.mean(p < 0.05) <= 0.09
    bits, rec = shadows.sample_shadows(cplx, 8, 4096, seed=3)
    U, _, p = realness_test(bits, rec, 4096)
    assert U.mean() > 0 and np.mean(p < 0.05) > 0.5
