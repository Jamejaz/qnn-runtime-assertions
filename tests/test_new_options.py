"""Options added on 10 Dec 2026: strongly entangling architecture (A1), clean-label poisoning (A11), Ising data
(A17), run-folder names, independent-model cache names, Y-basis shot readout."""
import json
import os

import numpy as np
import pennylane as qml
import torch

from attacks.qsuap import QSUAPGenerator, poison_dataset
from defenses.shots import _Y_TO_Z
from experiments import rq1_qsuap
from experiments.rq1_control import cache_name
from experiments.task import load_task, n_classes
from models import simulator as sim
from models.qnn import QNN


def test_sel_matches_pennylane_strongly_entangling_layers():
    torch.manual_seed(0)
    n, d = 4, 5  # 5 layers cycle through ranges 1, 2, 3, 1, 2
    m = QNN(n, d, "sel", n_classes=2)
    x = torch.rand(3, 2**n)
    with torch.no_grad():
        st, _ = m.states(x)
    th = m.theta.detach().double().numpy()
    W = np.stack([np.stack([th[l, :n], th[l, n:2 * n], th[l, 2 * n:]], 1) for l in range(d)])  # (L, n, 3)
    dev = qml.device("default.qubit", wires=n)

    @qml.qnode(dev)
    def circ(xb):
        qml.AmplitudeEmbedding(xb, wires=range(n), normalize=True)
        qml.StronglyEntanglingLayers(W, wires=range(n))  # default ranges
        return qml.state()

    for b in range(3):
        assert np.allclose(st[b].numpy(), circ(x[b].double().numpy()), atol=1e-5)


def test_y_to_z_rotation():
    U = _Y_TO_Z.numpy()
    Y = np.array([[0, -1j], [1j, 0]])
    assert np.allclose(U @ Y @ U.conj().T, np.diag([1, -1]), atol=1e-6)


def test_clean_label_poisons_only_target_samples_and_keeps_labels():
    torch.manual_seed(0)
    X = sim.amplitude_encode(torch.rand(200, 256))
    y = np.repeat(np.arange(4), 50)
    gen = QSUAPGenerator(8, 2)
    Xd, yd, fd = poison_dataset(X, y, gen, 0, 0.1, np.random.default_rng(1))
    Xc, yc, fc = poison_dataset(X, y, gen, 0, 0.1, np.random.default_rng(1), mode="clean")
    assert fd.sum() == fc.sum() == 20
    assert np.all(y[fd] != 0) and np.all(yd[fd] == 0)           # dirty: other classes relabelled
    assert np.all(y[fc] == 0) and np.array_equal(yc, y)           # clean: target samples, labels kept
    # the dirty-label default draws exactly what it drew before the mode existed
    idx_old = np.random.default_rng(1).choice(np.where(y != 0)[0], 20, replace=False)
    assert np.array_equal(np.sort(np.flatnonzero(fd)), np.sort(idx_old))


def test_run_folder_names(tmp_path):
    name = lambda *a: rq1_qsuap.main(["--print-out", *a])  # noqa: E731
    # existing names must not change
    assert name("--seed", "3") == os.path.join("runs", "rq1", "qnn1_d10_p10_s3")
    assert name("--seed", "2", "--fidelity", "0.9", "--trigger", "real") == os.path.join("runs", "rq3", "qnn1_d10_p10_s2_real_F0.9")
    # new options get their own folders
    assert name("--readout-norm", "none") == os.path.join("runs", "rq1", "qnn1_d10_p10_s0_nobn")
    assert name("--poison", "clean") == os.path.join("runs", "rq1", "qnn1_d10_p10_s0_cl")
    assert name("--rate", "0.01") == os.path.join("runs", "rq1", "qnn1_d10_p1_s0")
    assert name("--rate", "0.05") == os.path.join("runs", "rq1", "qnn1_d10_p5_s0")
    assert name("--data", "tim", "--arch", "qnn2", "--fidelity", "0.5") == os.path.join("runs", "rq3", "tim_qnn2_d10_p10_s0_full_F0.5")
    assert name("--arch", "sel", "--fidelity", "0.9", "--trigger", "real", "--poison", "clean") == \
        os.path.join("runs", "rq3", "sel_d10_p10_s0_real_F0.9_cl")


def test_independent_model_cache_names():
    base = {"arch": "qnn1", "depth": 10, "readout_norm": "batchnorm"}
    assert cache_name(base, 1) == "independent_clean_s1.pt"  # the main runs keep their file
    assert cache_name({**base, "data": "mnist", "poison": "clean"}, 2) == "independent_clean_s2.pt"
    assert cache_name({**base, "data": "tim", "arch": "qnn2"}, 1) == "independent_clean_tim_qnn2_d10_batchnorm_s1.pt"
    assert cache_name({**base, "readout_norm": "none"}, 3) == "independent_clean_mnist_qnn1_d10_none_s3.pt"


def test_ising_task(tmp_path):
    from experiments import quantum_data
    # tiny data set through the same code path (the real one is 5,000 / 1,000 states)
    psi_tr, y_tr, g_tr, psi_te, y_te, g_te = quantum_data.make_tim_dataset(8, 20, 10, seed=0, cache_dir=None)
    assert psi_tr.shape == (20, 256) and set(np.unique(y_tr)) <= {0, 1}
    assert np.allclose(np.linalg.norm(psi_tr, axis=1), 1) and np.isrealobj(psi_tr)
    assert np.all((g_tr > 1) == (y_tr == 0))  # class 0 = paramagnetic, the target class of the Ising runs
    assert n_classes({"data": "tim"}) == 2 and n_classes({}) == 4


def test_loss_ablation_runs_get_their_own_folders():
    """A4: a non-default loss weight must never reuse or overwrite the main run's folder (and its trigger)."""
    from experiments.rq1_qsuap import main
    assert main(["--seed", "0", "--print-out"]) == "runs/rq1/qnn1_d10_p10_s0"
    assert main(["--seed", "0", "--lam2", "0", "--print-out"]) == "runs/rq1/qnn1_d10_p10_s0_lamfreq0"
    assert main(["--seed", "3", "--lam1", "0", "--print-out"]) == "runs/rq1/qnn1_d10_p10_s3_lamkd0"
    assert main(["--data", "tim", "--arch", "qnn2", "--seed", "0", "--print-out"]) == "runs/rq1/tim_qnn2_d10_p10_s0"


def test_all_pairs_realness_is_zero_on_real_states_only():
    """A5: with all 28 pairs there are 8 + 28*4 = 120 odd-Y Paulis; the exact realness score is 0 on real states."""
    import numpy as np
    import torch
    from defenses import features
    from experiments.rq2_controls import N, odd_y_paulis, realness_exact
    pairs = [(i, j) for i in range(N) for j in range(i + 1, N)]
    assert len(pairs) == 28 and len(odd_y_paulis(pairs)) == 120
    g = np.random.default_rng(0)
    real = torch.tensor(g.normal(size=(3, 2**N)))
    real = (real / real.norm(dim=1, keepdim=True)).to(torch.complex64)
    cplx = torch.tensor(g.normal(size=(3, 2**N)) + 1j * g.normal(size=(3, 2**N)))
    cplx = (cplx / cplx.norm(dim=1, keepdim=True)).to(torch.complex64)
    fr, fc = features.exact_local_features(real, N, pairs), features.exact_local_features(cplx, N, pairs)
    assert fr["pair"].shape[1] == 28
    assert np.allclose(realness_exact(fr), 0, atol=1e-10) and (realness_exact(fc) > 1e-4).all()
