"""The trajectory sampler of experiments.noise_realness reproduces each channel's textbook action on one qubit.

Averaged over many sampled copies, the single-qubit Bloch vector (<X>, <Y>, <Z>) of qubit q must follow
  depolarizing      (x, y, z) -> (1-p) (x, y, z)                          (Nielsen & Chuang Eq. 8.102)
  dephasing         (x, y, z) -> (1-2p) x, (1-2p) y, z                     (phase flip with probability p)
  amplitude damp.   (x, y, z) -> sqrt(1-g) x, sqrt(1-g) y, (1-g) z + g     (N&C Eq. 8.111; |0> = +1)
  coherent RZ(e)    (x, y) rotated by e about Z
"""
import numpy as np
import torch

from experiments.noise_realness import N, apply_noise
from models import simulator as sim


def _bloch(st: torch.Tensor, q: int) -> np.ndarray:
    ev = sim.local_expvals(st, N)  # (R, n, 3) = <X>, <Y>, <Z> per qubit
    return ev[:, q].mean(0).numpy()


def test_trajectory_channels_match_their_bloch_maps():
    g = np.random.default_rng(1)
    psi = torch.tensor(g.normal(size=2**N) + 1j * g.normal(size=2**N))
    psi = (psi / psi.norm()).to(sim.CDTYPE)
    R, q = 40000, 3
    x, y, z = _bloch(psi[None], q)
    rows = psi.expand(R, -1).clone()
    for kind, p, want in [
        ("depolarizing", 0.2, (0.8 * x, 0.8 * y, 0.8 * z)),
        ("dephasing", 0.2, (0.6 * x, 0.6 * y, z)),
        ("amplitude damping", 0.3, (0.7 ** 0.5 * x, 0.7 ** 0.5 * y, 0.7 * z + 0.3)),
    ]:
        got = _bloch(apply_noise(rows.clone(), kind, p, torch.Generator().manual_seed(2)), q)
        assert np.allclose(got, want, atol=0.015), (kind, got, want)
    e = 0.3
    got = _bloch(apply_noise(psi[None].clone(), "coherent RZ (rad)", e, torch.Generator()), q)
    assert np.allclose(got[2], z, atol=1e-5)
    assert np.isclose(np.hypot(got[0], got[1]), np.hypot(x, y), atol=1e-5)
    assert np.isclose(abs(np.angle(complex(got[0], got[1]) / complex(x, y))), e, atol=1e-4)


def test_real_channels_keep_real_states_real():
    """Depolarizing, dephasing and amplitude damping trajectories of a real state stay real up to a global phase."""
    g = np.random.default_rng(3)
    psi = torch.tensor(g.normal(size=(500, 2**N)))
    psi = (psi / psi.norm(dim=1, keepdim=True)).to(sim.CDTYPE)
    for kind in ("depolarizing", "dephasing", "amplitude damping"):
        st = apply_noise(psi.clone(), kind, 0.3, torch.Generator().manual_seed(4))
        ph = st[torch.arange(500), st.abs().argmax(1)]
        st = st * (ph.abs() / ph)[:, None]  # remove the global phase of each row
        assert float(st.imag.abs().max()) < 1e-5, kind
