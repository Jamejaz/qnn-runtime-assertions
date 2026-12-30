import numpy as np
import torch

from attacks.generator import TriggerGenerator, inject
from attacks.qdiba import QDIBAConfig, derangement, ensemble_hs_distance, evaluate, train_qdiba
from models import simulator as sim
from models.qnn import QNN


def _states(n_states, dim, seed):
    g = torch.Generator().manual_seed(seed)
    v = torch.randn(n_states, dim, generator=g) + 1j * torch.randn(n_states, dim, generator=g)
    return (v / v.norm(dim=1, keepdim=True)).to(sim.CDTYPE)


def test_ensemble_hs_distance_matches_explicit():
    a, b = _states(5, 8, 0), _states(7, 8, 1)
    ra = (a[:, :, None] * a.conj()[:, None, :]).mean(0)
    rb = (b[:, :, None] * b.conj()[:, None, :]).mean(0)
    d = torch.sqrt(torch.trace((ra - rb).conj().T @ (ra - rb)).real)
    assert torch.isclose(ensemble_hs_distance(a, b), d, atol=1e-5)


def test_ensemble_hs_distance_is_unitarily_invariant():
    """Documents a reproduction finding: L_ct cannot depend on the QNN weights.

    The same unitary acts on every input, and tr(U r U^+ U s U^+) = tr(r s), so
    the distance between mean post-ansatz density matrices equals the distance
    between mean input states. Only the trigger generator can change L_ct.
    """
    m = QNN(4, 3, "qnn1")
    xa, xb = torch.rand(6, 16), torch.rand(6, 16)
    with torch.no_grad():
        pa, _ = m.states(xa)
        pb, _ = m.states(xb)
    d_post = ensemble_hs_distance(pa, pb)
    d_in = ensemble_hs_distance(sim.amplitude_encode(xa), sim.amplitude_encode(xb))
    assert torch.isclose(d_post, d_in, atol=1e-5)


def test_inject_respects_budget():
    x = torch.rand(10, 256)
    g = torch.rand(10, 256)
    xt = inject(x, g, eps=0.02)
    rng = (x.max(1).values - x.min(1).values)[:, None]
    assert ((xt - x).abs() <= 0.02 * rng + 1e-7).all()


def test_derangement_has_no_fixed_points():
    p = derangement(50, np.random.default_rng(0))
    assert (p != np.arange(50)).all() and sorted(p) == list(range(50))


def test_training_smoke():
    torch.manual_seed(0)
    X = np.random.default_rng(0).random((128, 256)).astype(np.float32)
    y = np.random.default_rng(1).integers(0, 10, 128)
    m, g = QNN(8, 2, "qnn1", readout_norm="batchnorm"), TriggerGenerator(16)
    hist = train_qdiba(m, g, X, y, QDIBAConfig(epochs=1), X[:32], y[:32], log=lambda s: None)
    assert np.isfinite(hist[-1]["loss"])
    res = evaluate(m, g, X[:32], y[:32], QDIBAConfig())
    assert set(res) == {"CA", "ASR", "CTA"}
