"""The Ising subspace checks (defenses.subspace), their scoring, and the attackers built against them."""
import numpy as np
import torch
from scipy.stats import binom

from attacks.qsuap import QSUAPGenerator, outside_weight, train_qsuap
from defenses.subspace import (bell_pair_distribution, learned_support, odd_mirror_weight, odd_parity_weight,
                               odd_singlet_probability, outside_support_weight, reversal)
from experiments import ising_subspace_checks as sc
from experiments.parity_preserving_construction import N, Y, Z, op
from experiments.quantum_data import ground_state


def _random_states(k=6, seed=0):
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(k, 2 ** N)) + 1j * rng.normal(size=(k, 2 ** N))
    return A / np.linalg.norm(A, axis=1, keepdims=True)


def _ground_states(k=20, seed=0):
    g = np.random.default_rng(seed).uniform(0.1, 1.9, k)
    return np.stack([ground_state(N, x) for x in g]).astype(np.complex128)


def test_ground_states_are_even_and_mirror_symmetric():
    psi = _ground_states()
    assert odd_parity_weight(psi).max() < 1e-9 and odd_mirror_weight(psi).max() < 1e-9


def test_bell_circuit_measures_mirror_and_parity():
    """An odd number of pairs that read 11 has probability (1 - <R>)/2; the first bits of the pairs give the parity."""
    A = _random_states()
    D = bell_pair_distribution(A)
    assert np.abs(D.sum(1) - 1).max() < 1e-12
    assert np.abs(odd_singlet_probability(A) - odd_mirror_weight(A)).max() < 1e-12
    first = (np.arange(2 ** N)[:, None] >> (N - 1 - np.arange(N // 2))) & 1
    assert np.abs(D @ (first.sum(1) % 2) - odd_parity_weight(A)).max() < 1e-12


def test_mirror_check_under_readout_error():
    A, e = _random_states(), 0.03
    K = np.array([[1.0]])
    for _ in range(N):
        K = np.kron(K, np.array([[1 - e, e], [e, 1 - e]]))
    b = (np.arange(2 ** N)[:, None] >> (N - 1 - np.arange(N))) & 1
    odd = sum(b[:, q] & b[:, N - 1 - q] for q in range(N // 2)) % 2 == 1
    assert np.abs((bell_pair_distribution(A) @ K)[:, odd].sum(1) - odd_singlet_probability(A, e)).max() < 1e-12


def test_learned_support():
    psi = _ground_states(200, seed=1)
    V = learned_support(psi)
    assert np.abs(V.conj().T @ V - np.eye(V.shape[1])).max() < 1e-10
    assert outside_support_weight(psi, V).mean() <= 1e-4 + 1e-12            # 99.99% of the average weight is inside
    A = _random_states()
    t = outside_weight(torch.tensor(A, dtype=torch.complex64), torch.tensor(V, dtype=torch.complex64)).numpy()
    assert np.abs(t - outside_support_weight(A, V)).max() < 1e-5            # the attacker's loss uses the same quantity


def test_mirror_symmetric_generator():
    """Gates "yzm": equal to the explicit matrices, real, and commuting with the reversal and the parity."""
    torch.manual_seed(1)
    gen = QSUAPGenerator(N, 2, gates="yzm")
    with torch.no_grad():
        gen.theta.normal_(0, 0.7)
    U, th = np.eye(2 ** N, dtype=complex), gen.theta.detach().double().numpy()[:, :, 0]
    for l in range(2):
        for j in range(N):
            for a, c in ((j, (j + 1) % N), (N - 1 - j, (N - 2 - j) % N)):
                U = (np.cos(th[l, j] / 2) * np.eye(2 ** N) - 1j * np.sin(th[l, j] / 2) * op({a: Y, c: Z})) @ U
    x = _random_states(5, seed=2)
    for z in (x, x.real / np.linalg.norm(x.real, axis=1, keepdims=True)):
        with torch.no_grad():
            out = gen(torch.tensor(z, dtype=torch.complex64)).numpy()
        assert np.abs(out - z @ U.T).max() < 1e-5
    R, P = np.eye(2 ** N)[reversal(N)], np.eye(2 ** N)[::-1]
    assert np.abs(U @ R - R @ U).max() < 1e-12 and np.abs(U @ P - P @ U).max() < 1e-12 and np.abs(U.imag).max() < 1e-12


def test_support_term_lowers_the_outside_share():
    """A few epochs with the support term leave a smaller share of the deviation outside the support than without it."""
    class Reads(torch.nn.Module):                       # a stand-in for the model: a fixed linear readout of <X_1> and <Z_1 Z_2>
        def forward(self, psi):
            p = psi.reshape(len(psi), 2, 2, -1)
            x = 2 * (p[:, 0].conj() * p[:, 1]).sum((1, 2)).real
            w = (p.abs() ** 2).sum(-1)
            zz = w[:, 0, 0] + w[:, 1, 1] - w[:, 0, 1] - w[:, 1, 0]
            return torch.stack([4 * x, 4 * zz], 1)

    g = np.random.default_rng(3).uniform(0.2, 0.9, 128)
    X = torch.tensor(np.stack([ground_state(N, v) for v in g]), dtype=torch.complex64)
    V = torch.tensor(learned_support(_ground_states(200, seed=1)).real, dtype=torch.float64)
    share = {}
    for lam in (0.0, 100.0):
        torch.manual_seed(0)
        gen = QSUAPGenerator(N, 6, gates="yzm")
        kw = {"support": V, "lam_s": lam} if lam else {}
        train_qsuap(gen, Reads(), X, t=0, epochs=6, seed=0, lam2=0.0, lr=5e-3, T_fool=1.1, log=lambda m: None, f_star=0.95, **kw)
        with torch.no_grad():
            G = gen(X)
        F = ((X.conj() * G).sum(1).abs() ** 2).numpy()
        share[lam] = float(outside_weight(G, V.to(torch.complex64)).numpy().sum() / (1 - F).sum())
    assert share[100.0] < share[0.0]


def test_count_distribution_matches_scipy():
    rng = np.random.default_rng(0)
    p = np.r_[rng.random(40) * 1e-3, rng.random(40), 0.0, 1.0]
    for m in (16, 1024):
        ref = binom.pmf(np.arange(m + 1)[None], m, p[:, None]).mean(0)
        assert np.abs(sc.pmf_mix(p, m) - ref).max() < 1e-12
    clean, trig = np.zeros(10), np.full(10, 1e-3)
    assert abs(sc.auc(clean, trig, 1024) - (1 - 0.5 * (1 - 1e-3) ** 1024)) < 1e-12        # closed form for clean p = 0
