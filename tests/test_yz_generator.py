"""The parity-preserving generator ("yz" gates): exact gates, the two kept properties, old files unchanged."""
import glob
import os
import tempfile

import numpy as np
import pytest
import torch

from attacks.qsuap import QSUAPGenerator, load_generator, save_generator
from experiments.parity_preserving_construction import N, Y, Z, op
from experiments.quantum_data import ground_state

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _even_states(n_states=20, seed=0):
    g = np.random.default_rng(seed).uniform(0.1, 1.0, n_states)
    psi = np.stack([ground_state(N, x) for x in g]).astype(np.complex128)
    p_odd = (1 - np.einsum("ij,ij->i", psi.conj(), psi[:, ::-1]).real) / 2
    keep = p_odd < 1e-9                     # sources of definite parity only (the data have rare defects at small g)
    return torch.tensor(psi[keep], dtype=torch.complex64)


def test_yz_matches_explicit_matrix():
    torch.manual_seed(1)
    gen = QSUAPGenerator(N, 3, gates="yz")
    with torch.no_grad():
        gen.theta.normal_(0, 0.4)
    U = np.eye(2 ** N, dtype=complex)
    th = gen.theta.detach().double().numpy()[:, :, 0]
    for l in range(3):
        for j in range(N):
            G = op({j: Y, (j + 1) % N: Z})
            U = (np.cos(th[l, j] / 2) * np.eye(2 ** N) - 1j * np.sin(th[l, j] / 2) * G) @ U
    psi = _even_states()
    with torch.no_grad():
        out = gen(psi).numpy()
    ref = psi.numpy().astype(complex) @ U.T
    assert np.abs(out - ref).max() < 1e-5


def test_yz_keeps_parity_realness_and_norm():
    torch.manual_seed(2)
    gen = QSUAPGenerator(N, 50, gates="yz")
    with torch.no_grad():
        gen.theta.uniform_(-0.5, 0.5)
    psi = _even_states(40, seed=3)
    with torch.no_grad():
        out = gen(psi)
    o = out.numpy().astype(complex)
    p_odd = (1 - np.einsum("ij,ij->i", o.conj(), o[:, ::-1]).real) / 2
    assert np.abs(o.imag).max() < 1e-6
    assert p_odd.max() < 1e-5
    assert np.abs(np.linalg.norm(o, axis=1) - 1).max() < 1e-5
    fid = np.abs(np.einsum("ij,ij->i", psi.numpy().conj(), o)) ** 2
    assert fid.mean() < 0.999                 # the angles do move the states


def test_identity_at_zero_and_save_load_roundtrip():
    psi = _even_states()
    gen = QSUAPGenerator(N, 50, gates="yz")
    with torch.no_grad():
        assert torch.allclose(gen(psi), psi, atol=1e-6)
        gen.theta.normal_(0, 0.1)
        gen.scale = 0.7
    path = os.path.join(tempfile.mkdtemp(), "g.pt")
    save_generator(gen, path)
    g2 = load_generator(path)
    assert g2.gates == "yz" and g2.scale == 0.7 and set(g2.state_dict()) == {"theta", "cz"}
    with torch.no_grad():
        assert torch.equal(gen(psi), g2(psi))


def _old_forward(gen, psi):
    """The forward pass of the generator before the "yz" variant was added (rot / ry layers, then the CZ ring)."""
    from attacks.qsuap import rot_mats
    from models import simulator as sim
    psi = psi.to(sim.CDTYPE)
    th = gen.theta * gen.scale
    for l in range(gen.layers):
        if gen.real:
            for q in range(gen.n):
                psi = sim.apply_1q(psi, sim.ry(th[l, q, 0]), q, gen.n)
        else:
            U = rot_mats(th[l, :, 0], th[l, :, 1], th[l, :, 2])
            for q in range(gen.n):
                psi = sim.apply_1q(psi, U[q], q, gen.n)
        psi = psi * gen.cz
    return psi


def test_rot_and_ry_paths_unchanged():
    """The published (rot) and real (ry) generators give bit-identical triggers to the code before the change."""
    psi = _even_states()
    for real in (False, True):
        torch.manual_seed(5)
        gen = QSUAPGenerator(N, 50, real=real)
        with torch.no_grad():
            gen.theta.uniform_(-0.5, 0.5)
            assert torch.equal(gen(psi), _old_forward(gen, psi))
        assert gen.gates == ("ry" if real else "rot") and set(gen.state_dict()) == {"theta", "cz"}


def test_archived_generators_load():
    """Archived generator files (where the weights are present) load with their gate set and the old forward pass."""
    files = sorted(glob.glob(os.path.join(HERE, "runs", "rq3", "tim_*_real_F0.99", "generator.pt")))[:1] + \
        sorted(glob.glob(os.path.join(HERE, "runs", "rq3", "qnn1_*_full_F0.9", "generator.pt")))[:1]
    if not files:  # replication-package layout: weights restored into results/
        files = sorted(glob.glob(os.path.join(HERE, "results", "runs", "rq3", "tim_*_real_F0.99", "generator.pt")))[:1] + \
            sorted(glob.glob(os.path.join(HERE, "results", "runs", "rq3", "qnn1_*_full_F0.9", "generator.pt")))[:1]
    if not files:
        pytest.skip("model weights not present (restore models_and_triggers.tar.gz into results/)")
    psi = _even_states()
    for f in files:
        gen = load_generator(f)
        assert gen.gates == ("ry" if gen.real else "rot")
        with torch.no_grad():
            assert torch.equal(gen(psi), _old_forward(gen, psi)), f
