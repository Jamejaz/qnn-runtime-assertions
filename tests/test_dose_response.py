"""Dose-response baseline (defenses.dose_response): statistics with known answers and the shot interface."""
import numpy as np
import torch

from defenses import dose_response as dr
from defenses.shots import readout_shots
from models.qnn import QNN


class FakeOracle:
    """Deterministic labels: the true label, or `target` on triggered suspect inputs if backdoored."""

    def __init__(self, yc, yu, target=None):
        self.lab = {"c": yc, "u_clean": yu, "u_trig": yu if target is None else np.full_like(yu, target)}

    def labels(self, pool, idx, rng):
        return self.lab[pool][idx]


def _pools(K=4, n=200, seed=0):
    r = np.random.default_rng(seed)
    return r.integers(0, K, n), r.integers(0, K, n)


def test_holm_floor_and_known_values():
    D = np.ones((30, 5, 4))
    p = dr.sign_test_p(D)
    assert np.allclose(p, 2.0 ** -30)
    assert np.isclose(dr.holm(p).min(), 20 * 2.0 ** -30)  # 1.86e-8, the paper's floor with M = 30
    assert np.allclose(dr.holm(np.array([0.01, 0.04, 0.03])), [0.03, 0.06, 0.06])
    # ties count as non-positive: all-zero replications give p = 1
    assert np.allclose(dr.sign_test_p(np.zeros((30, 2, 2))), 1.0)


def test_backdoored_model_detected_with_right_target():
    yc, yu = _pools()
    D, _ = dr.mc_curves(np.random.default_rng(1), FakeOracle(yc, yu, target=2), FakeOracle(yc, yu), yc, yu, 4)
    res = dr.decide(D)
    assert res["detected"] and res["c_star"] == 2
    assert abs(res["gap"] - 0.75) < 1e-9  # at rho = 1 every input says 2: rate 1 vs 1/4 for the reference
    assert res["cold"] < dr.TAU_COLD


def test_clean_model_and_no_trigger_pass():
    yc, yu = _pools()
    same = dr.decide(dr.mc_curves(np.random.default_rng(2), FakeOracle(yc, yu), FakeOracle(yc, yu), yc, yu, 4)[0])
    assert not same["detected"] and same["gap"] == 0.0
    # contamination pi = 0: the backdoored model never sees a trigger, so it behaves like the reference
    mask = np.zeros(len(yu), bool)
    pi0 = dr.decide(dr.mc_curves(np.random.default_rng(3), FakeOracle(yc, yu, target=2), FakeOracle(yc, yu),
                                 yc, yu, 4, u_mask=mask)[0])
    assert not pi0["detected"]


def test_shot_oracle_converges_to_exact_labels_and_matches_readout_shots():
    torch.manual_seed(0)
    for arch in ("qnn1", "qnn3"):  # Z readout and Y readout
        m = QNN(8, 2, arch, n_classes=4, readout_norm="none").eval()
        X = torch.rand(40, 256)
        orc = dr.ShotOracle(m, {"c": X}, shots=200_000)
        exact = m(X).argmax(1).numpy()
        assert np.array_equal(orc.exact_labels("c"), exact)
        got = orc.labels("c", np.arange(40), np.random.default_rng(0))
        assert np.mean(got == exact) >= 0.95
        with torch.no_grad():
            st, _ = m.states(X)
            ev = m.readout(st).numpy()
        assert np.allclose(readout_shots(m, st, None), ev, atol=1e-5)
        assert np.abs(readout_shots(m, st, 100_000, seed=1) - ev).max() < 0.02
