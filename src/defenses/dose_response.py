"""Dose-response Monte Carlo test: black-box, model-level backdoor detection for QNNs.

Zhang, Yan, Sheng, Zhao & Chang, "Black-box backdoor detection in quantum neural networks via dose-response
Monte Carlo testing", Quantum Sci. Technol. 11, 035026 (2026), Algorithm 1. Implemented from the method as
given in an implementation of that paper provided to us as a notebook (10 Dec 2026; its public status and
licence are unknown, and this module is our own code, not a copy of it). Equation numbers below are as quoted
in that notebook. The paper is paywalled: only its abstract was checked, which
confirms the design but gives none of the numerical settings.

Question it answers: is this trained model backdoored? (Detected / Pass, plus an estimated target class.)
It is not an input-level detector: it never says which inputs carry a trigger.

Defender's resources (as given in the notebook): only the model's predicted labels through a finite-shot interface; a trusted
clean pool Dc; a suspect pool Du (true labels known, so batches can be class-balanced); an independently
trained clean reference model of the same architecture.

Algorithm 1, for every Monte Carlo replication m = 1..M and mixing ratio rho in R = {0, 0.2, ..., 1}:
  * a class-balanced batch of N inputs, a share rho of each class drawn from Du and the rest from Dc (Eq. 6);
  * the model under test and the reference are queried on the SAME batch, each input with S shots;
    label = argmax of the shot counts (Eq. 12); prediction-rate vectors PR (Eq. 8);
  * gap Delta_c(rho) = PR_c(test) - PR_c(ref) (Eq. 9); difference-in-differences
    Delta_adj_c(rho) = Delta_c(rho) - Delta_c(0) (Eq. 10), which removes the static difference between two
    independently trained models.
Then, for every (rho > 0, class c): one-sided sign test of median Delta_adj > 0 over the M replications
(Eq. 13; ties count as non-positive, so the smallest p is 2^-M), Holm-Bonferroni over the K (|R| - 1)
hypotheses (Eq. 14). At rho_max: c* = argmax_c mean Delta_adj_c, gap* = that mean, p* = its adjusted p,
cold* = min over the other classes; Detected iff gap* > tau, p* < alpha and cold* < tau_cold (Eqs. 15-17).
Settings (from the notebook; not checkable against the paper's full text): M = 30, N = 1000, S = 1024,
(tau, alpha, tau_cold) = (0.10, 0.05, -0.05).

Adaptation to our QNNs (stated in the paper we write): our models read <Z> (or <Y>) of each qubit and map
it to class logits with a classical head. One finite-shot query = estimate the readout observables from S
shots of the output state, apply the head, take the argmax (`ShotOracle`). This is the same shot model
RQ1 uses for QSentry.
"""
from __future__ import annotations

import numpy as np
import torch
from scipy.stats import binom

from defenses.shots import _Y_TO_Z
from models import simulator as sim

RHOS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
M_RUNS, BATCH_N, SHOTS = 30, 1000, 1024
TAU, ALPHA, TAU_COLD = 0.10, 0.05, -0.05


class ShotOracle:
    """Finite-shot black-box interface of a trained QNN: one predicted label per input and query.

    pools: {name: input states}. Output-state outcome probabilities in the model's readout basis are
    computed once; every query then draws S shots (multinomial over the 2^n outcomes), estimates the n
    readout expectation values and returns argmax of the model's classical head.
    """

    def __init__(self, model, pools: dict, shots: int = SHOTS, bs: int = 512):
        self.model, self.S, n = model.eval(), shots, model.n
        self.P = {}
        with torch.no_grad():
            for name, X in pools.items():
                rows = []
                for i in range(0, len(X), bs):
                    st, _ = model.states(X[i:i + bs])
                    if model.readout_basis == "Y":
                        for q in range(n):
                            st = sim.apply_1q(st, _Y_TO_Z, q, n)
                    p = (st.abs() ** 2).double().numpy()
                    rows.append(p / p.sum(1, keepdims=True))
                self.P[name] = np.concatenate(rows)
        k = np.arange(2**n)
        self.sign = (1 - 2 * ((k[:, None] >> (n - 1 - np.arange(n))) & 1)).astype(np.float64)  # (2^n, n)

    @torch.no_grad()
    def labels(self, pool: str, idx: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        if len(idx) == 0:
            return np.zeros(0, dtype=np.int64)
        counts = rng.multinomial(self.S, self.P[pool][idx])  # (len(idx), 2^n)
        ev = torch.as_tensor(counts @ self.sign / self.S, dtype=torch.float32)
        return self.model.head(self.model.norm(ev)).argmax(1).numpy()

    @torch.no_grad()
    def exact_labels(self, pool: str) -> np.ndarray:
        ev = torch.as_tensor(self.P[pool] @ self.sign, dtype=torch.float32)
        return self.model.head(self.model.norm(ev)).argmax(1).numpy()


def sign_test_p(D: np.ndarray) -> np.ndarray:
    """One-sided sign test per cell over axis 0: P(Bin(M, 1/2) >= #positive). Ties are non-positive."""
    M = D.shape[0]
    k = (D > 0).sum(0)
    return binom.sf(k - 1, M, 0.5)


def holm(p: np.ndarray) -> np.ndarray:
    """Holm-Bonferroni adjusted p-values (step-down, monotone), any array shape."""
    flat = np.asarray(p, float).ravel()
    H = len(flat)
    adj = np.empty(H)
    run = 0.0
    for j, i in enumerate(np.argsort(flat, kind="stable")):
        run = max(run, min(1.0, (H - j) * flat[i]))
        adj[i] = run
    return adj.reshape(np.shape(p))


def mc_curves(rng, test, ref, yc, yu, K: int, u_mask=None, rhos=RHOS, N: int = BATCH_N, M: int = M_RUNS):
    """Monte Carlo replications of Eqs. 6-10.

    test, ref: oracles with .labels(pool, idx, rng) for pools "c" (trusted clean Dc), "u_trig" and "u_clean"
    (the suspect pool Du with and without the trigger). u_mask[i] = True if Du input i carries the trigger
    (contamination pi; None = all). Returns D (M, |R|, K) = aligned gaps and G = first-order gaps.
    """
    ic = [np.flatnonzero(yc == c) for c in range(K)]
    iu = [np.flatnonzero(yu == c) for c in range(K)]
    u_mask = np.ones(len(yu), bool) if u_mask is None else np.asarray(u_mask, bool)
    nper = N // K
    D = np.zeros((M, len(rhos), K))
    G = np.zeros_like(D)

    def rates(oracle, sel_c, sel_u):
        lab = [oracle.labels("c", sel_c, rng),
               oracle.labels("u_trig", sel_u[u_mask[sel_u]], rng),
               oracle.labels("u_clean", sel_u[~u_mask[sel_u]], rng)]
        return np.bincount(np.concatenate(lab), minlength=K)[:K] / (len(sel_c) + len(sel_u))

    for m in range(M):
        gaps = np.zeros((len(rhos), K))
        for r, rho in enumerate(rhos):
            nu = int(round(rho * nper))
            nc = nper - nu
            sel_c = np.concatenate([rng.choice(ic[c], nc, replace=nc > len(ic[c])) for c in range(K)]) if nc else np.zeros(0, int)
            sel_u = np.concatenate([rng.choice(iu[c], nu, replace=nu > len(iu[c])) for c in range(K)]) if nu else np.zeros(0, int)
            gaps[r] = rates(test, sel_c, sel_u) - rates(ref, sel_c, sel_u)
        G[m] = gaps
        D[m] = gaps - gaps[0]
    return D, G


def decide(D: np.ndarray, rhos=RHOS, tau: float = TAU, alpha: float = ALPHA, tau_cold: float = TAU_COLD,
           use_cold: bool = True) -> dict:
    """Eqs. 13-17 at rho_max."""
    mean = D.mean(0)
    nz = [i for i, r in enumerate(rhos) if r > 0]
    padj = holm(sign_test_p(D[:, nz, :]))
    top = len(rhos) - 1
    c_star = int(mean[top].argmax())
    gap = float(mean[top, c_star])
    p_star = float(padj[len(nz) - 1, c_star])
    cold = float(np.delete(mean[top], c_star).min())
    detected = gap > tau and p_star < alpha and (cold < tau_cold if use_cold else True)
    return {"detected": bool(detected), "c_star": c_star, "gap": gap, "p": p_star, "cold": cold,
            "mean_aligned_gap": mean.round(5).tolist(), "n_hypotheses": int(padj.size)}
