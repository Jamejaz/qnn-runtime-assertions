"""QS-UAP quantum-state backdoor: reproduction of Zhao et al.,
"A Quantum State Backdoor Attack Against Quantum Neural Networks",
Adv. Quantum Technol. 9(3) e00791 (2026). Section numbers refer to that paper.

Taken from the paper
--------------------
* Data (5.1.1): MNIST digits 0-3, 16x16, amplitude encoding (8 qubits);
  24,754 train / 4,157 test; target class 0; ASR measured on classes 1-3.
* Generator (5.1.2, Fig. 2): 50-layer circuit of ROT gates on every qubit and a
  ring of CZ gates.
* Loss (Eq. 6-10): L_all = L_t + lambda1 * L_KD + lambda2 * L_freq
    L_t   = max(max_{i != t} Z_i - Z_t, -k),  k = 10       (Carlini-Wagner)
    L_KD  = alpha * TCKD + beta * NCKD, alpha = beta = 0.5  (decoupled KD)
    L_freq = (1/N) sum |F(p)_ij| (1 - M_ij), low-pass mask radius min(H,W)/4
    lambda1 = 0.2, lambda2 = 0.8
* Algorithm 1: update only on inputs not yet sent to the target; after an
  update that fools an input, clip parameters to |theta| <= eps; stop when the
  fooling rate on non-target training data exceeds T = 0.98 or after I epochs.
* Training (5.1.3): Adam lr 1e-3, batch 64; generator 20 epochs, eps = 0.5;
  victim 30 epochs; poisoning rate 0.1. The victim QNN is frozen while the
  generator trains (4.2.1).

Our interpretations where the paper is not explicit (stated in the README)
------------------------------------------------------------------------
* The generator is trained against a clean model of the victim architecture
  (the adversary knows architecture and parameters, Sec. 3.1).
* L_KD: student = victim logits on the perturbed state, teacher = victim logits
  on the clean state, "target class" = attack target t, temperature 4 (DKD default).
* L_freq: perturbation image p = |x''| - x' reshaped to 16x16.
* Algorithm 1 is run in batches of 64 instead of one sample at a time.
* Generator parameters start at zero; 50 CZ rings then multiply to the identity,
  so training starts from the identity map.
* Poisoned samples are drawn from the non-target classes.
"""
from __future__ import annotations

import time

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

from models import simulator as sim


def rot_mats(phi: torch.Tensor, theta: torch.Tensor, omega: torch.Tensor) -> torch.Tensor:
    """PennyLane Rot(phi, theta, omega) = RZ(omega) RY(theta) RZ(phi), batched over qubits -> (n, 2, 2)."""
    c, s = torch.cos(theta / 2), torch.sin(theta / 2)
    one = torch.ones_like(c)
    e = lambda a: torch.polar(one, a)  # noqa: E731
    u00 = e(-(phi + omega) / 2) * c
    u01 = -e((phi - omega) / 2) * s
    u10 = e(-(phi - omega) / 2) * s
    u11 = e((phi + omega) / 2) * c
    return torch.stack([torch.stack([u00, u01], -1), torch.stack([u10, u11], -1)], -2)


class QSUAPGenerator(nn.Module):
    """QS-UAP generator. `gates` selects the gate set of each of the `layers` layers:
      "rot" (published QS-UAP): Rot(phi, theta, omega) on every qubit, then a CZ ring (3 angles per qubit and layer);
      "ry"  (RQ3 adaptive variant, real=True): RY on every qubit, then a CZ ring, so a real input state stays real
            (every Pauli string with an odd number of Y's keeps expectation 0, removing the signal found in RQ2);
      "yz"  (parity-preserving variant): exp(-i theta_j Y_j Z_{j+1} / 2) for
            j = 0..n-1 on the ring, one angle per qubit and layer and no CZ ring. Each factor is real and commutes with
            the parity P = X^(x n) (X anticommutes with Y and with Z), so a real state of definite parity keeps both
            properties: the realness and parity checks have no signal against it, whatever the angles. It is the
            construction of experiments.parity_preserving_construction, trained here with the same Algorithm 1,
            depth (50 layers) and number of angles (8 per layer) as "ry"; only the gate set differs.
      "yzm" (mirror-symmetric variant): as "yz", but each angle also turns the mirror image of its gate, Y_{n-1-j}
            Z_{n-2-j}, right after it. The two gates commute (they act on disjoint qubits, or share both qubits and
            then anticommute on each), so each pair, and the whole circuit, commutes with the reversal R of the qubit
            order. A state with R psi = psi therefore keeps parity, realness and mirror symmetry for every choice of
            angles. Same depth and number of angles as "yz". The map is real, so real and imaginary parts are
            propagated in real arithmetic.
    `scale` shrinks all angles by a common factor (used to meet a fidelity constraint exactly). At theta = 0 every
    variant is the identity map."""

    GATES = ("rot", "ry", "yz", "yzm")

    def __init__(self, n: int = 8, layers: int = 50, real: bool = False, gates: str | None = None):
        super().__init__()
        gates = gates or ("ry" if real else "rot")
        assert gates in self.GATES, gates
        self.n, self.layers, self.gates = n, layers, gates
        self.real = gates in ("ry", "yz", "yzm")     # these keep real input states real
        self.theta = nn.Parameter(torch.zeros(layers, n, 3 if gates == "rot" else 1))
        self.scale = 1.0
        k = np.arange(2**n)
        b = (k[:, None] >> (n - 1 - np.arange(n))) & 1     # bit of qubit i (qubit 0 = most significant, as sim)
        sign = np.ones(2**n)
        for i in range(n):
            sign *= np.where((b[:, i] & b[:, (i + 1) % n]) == 1, -1.0, 1.0)  # CZ ring
        self.register_buffer("cz", torch.tensor(sign, dtype=torch.float32).to(sim.CDTYPE))
        # constants of the "yz" gates, not saved (persistent=False), so every generator file keeps its former keys
        self.register_buffer("zsign", torch.tensor(1.0 - 2.0 * b.T, dtype=torch.float32).to(sim.CDTYPE), persistent=False)
        self.register_buffer("ymat", torch.tensor([[0, -1j], [1j, 0]], dtype=sim.CDTYPE), persistent=False)
        if gates == "yzm":      # K = -i Y_a Z_c is a real signed permutation: (K psi)[k] = ksign[k] psi[k ^ bit_a]
            pairs = [(a_, c_) for j in range(n) for a_, c_ in ((j, (j + 1) % n), (n - 1 - j, (n - 2 - j) % n))]
            perm = np.stack([k ^ (1 << (n - 1 - a_)) for a_, _ in pairs])
            ksign = np.stack([(2.0 * b[:, a_] - 1.0) * (1.0 - 2.0 * b[:, c_]) for a_, c_ in pairs])
            self.register_buffer("kperm", torch.as_tensor(perm, dtype=torch.long), persistent=False)
            self.register_buffer("ksign", torch.tensor(ksign, dtype=torch.float32), persistent=False)

    def forward(self, psi: torch.Tensor, scale: float | None = None) -> torch.Tensor:
        psi = psi.to(sim.CDTYPE)
        th = self.theta * (self.scale if scale is None else scale)
        if self.gates == "yzm":
            real_in = bool((psi.imag == 0).all())
            v = psi.real if real_in else torch.cat([psi.real, psi.imag])
            c, s = torch.cos(th[:, :, 0] / 2), torch.sin(th[:, :, 0] / 2)
            for l in range(self.layers):
                for m in range(2 * self.n):              # gates 2j and 2j + 1: Y_j Z_{j+1} and its mirror image
                    v = c[l, m // 2] * v + s[l, m // 2] * (v.index_select(1, self.kperm[m]) * self.ksign[m])
            return torch.complex(v, torch.zeros_like(v)) if real_in else torch.complex(*v.chunk(2))
        for l in range(self.layers):
            if self.gates == "yz":
                for j in range(self.n):
                    g = sim.apply_1q(psi * self.zsign[(j + 1) % self.n], self.ymat, j, self.n)   # Y_j Z_{j+1} psi
                    psi = torch.cos(th[l, j, 0] / 2) * psi - 1j * torch.sin(th[l, j, 0] / 2) * g
                continue
            if self.gates == "ry":
                for q in range(self.n):
                    psi = sim.apply_1q(psi, sim.ry(th[l, q, 0]), q, self.n)
            else:
                U = rot_mats(th[l, :, 0], th[l, :, 1], th[l, :, 2])
                for q in range(self.n):
                    psi = sim.apply_1q(psi, U[q], q, self.n)
            psi = psi * self.cz
        return psi

    @torch.no_grad()
    def clip_(self, eps: float):
        self.theta.clamp_(-eps, eps)


def save_generator(gen: QSUAPGenerator, path: str):
    torch.save({"state": gen.state_dict(), "real": gen.real, "gates": gen.gates, "scale": gen.scale,
                "n": gen.n, "layers": gen.layers}, path)


def load_generator(path: str) -> QSUAPGenerator:
    """Loads both formats: the current dict and the plain state_dict of the first runs."""
    obj = torch.load(path)
    if isinstance(obj, dict) and "state" in obj:
        gen = QSUAPGenerator(obj["n"], obj["layers"], real=obj["real"], gates=obj.get("gates"))
        gen.load_state_dict(obj["state"])
        gen.scale = obj["scale"]
    else:
        gen = QSUAPGenerator(8, 50)
        gen.load_state_dict(obj)
    gen.eval()
    return gen


# ------------------------------------------------------------------ losses
def loss_target(logits: torch.Tensor, t: int, k: float = 10.0) -> torch.Tensor:
    zt = logits[:, t]
    other = logits.clone()
    other[:, t] = -1e9
    return torch.clamp(other.max(1).values - zt, min=-k).mean()


def loss_dkd(student: torch.Tensor, teacher: torch.Tensor, t: int, alpha=0.5, beta=0.5, T=4.0) -> torch.Tensor:
    """Decoupled KD (Zhao et al., CVPR 2022) with 'target class' = t."""
    gt = torch.zeros_like(student, dtype=torch.bool)
    gt[:, t] = True
    ps, pt = F.softmax(student / T, 1), F.softmax(teacher / T, 1)
    bs = torch.stack([(ps * gt).sum(1), (ps * ~gt).sum(1)], 1).clamp_min(1e-8)
    bt = torch.stack([(pt * gt).sum(1), (pt * ~gt).sum(1)], 1).clamp_min(1e-8)
    tckd = (bt * (bt.log() - bs.log())).sum(1).mean() * T**2
    ls = F.log_softmax(student / T - 1000.0 * gt, 1)
    lt = F.log_softmax(teacher / T - 1000.0 * gt, 1)
    nckd = (lt.exp() * (lt - ls)).sum(1).mean() * T**2
    return alpha * tckd + beta * nckd


def loss_freq(x_clean: torch.Tensor, x_pert: torch.Tensor, side: int = 16) -> torch.Tensor:
    p = (x_pert.abs() - x_clean.abs()).reshape(-1, side, side)
    Fp = torch.fft.fftshift(torch.fft.fft2(p), dim=(-2, -1))
    i = torch.arange(side, dtype=torch.float32)
    r = side / 4
    M = ((i[:, None] - side / 2) ** 2 + (i[None, :] - side / 2) ** 2 <= r**2).float()
    return (Fp.abs() * (1 - M)).sum(dim=(-2, -1)).mean() / (side * side)


# ------------------------------------------------------------------ helpers
def states(X) -> torch.Tensor:
    """Classical images -> amplitude-encoded states; complex input is passed through."""
    X = torch.as_tensor(X)
    return X.to(sim.CDTYPE) if torch.is_complex(X) else sim.amplitude_encode(X)


@torch.no_grad()
def batched(fn, X, bs: int = 512):
    return torch.cat([fn(X[i:i + bs]) for i in range(0, len(X), bs)])


def outside_weight(x: torch.Tensor, support: torch.Tensor) -> torch.Tensor:
    """Weight of each state (rows of x) outside the span of the orthonormal columns of `support`."""
    return 1.0 - ((x @ support.conj()).abs() ** 2).sum(1)


@torch.no_grad()
def fooling_rate(gen, model, X, t: int) -> float:
    pred = batched(lambda x: model(gen(x)).argmax(1), X)
    return (pred == t).float().mean().item()


def train_qsuap(gen: QSUAPGenerator, model, X_nontarget, t: int = 0, epochs: int = 20, eps: float = 0.5,
                T_fool: float = 0.98, lam1: float = 0.2, lam2: float = 0.8, lr: float = 1e-3,
                batch_size: int = 64, seed: int = 0, log=print, f_star: float | None = None, alpha: float = 100.0,
                constraint: str = "shrink", support: torch.Tensor | None = None, lam_s: float = 0.0,
                support_term: str = "share"):
    """Algorithm 1, batched. X_nontarget: amplitude-encoded states of classes != t.

    f_star (RQ3): minimum mean fidelity |<x|G(x)>|^2. Adds alpha * max(0, f_star - mean F)^2
    to the loss on every batch (QuGAP-U uses a fidelity term in the loss; the hinge
    form targets the threshold directly). How the constraint is then enforced:

    constraint="shrink" (used for RQ3): Algorithm 1's stopping rule as published (stop once the
        fooling rate passes T_fool), then all angles are shrunk by one common factor until the
        mean fidelity over X_nontarget is >= f_star. The hinge alone did not keep the trigger
        feasible, so the bound is met by this final shrink.
    constraint="project": projected training. After every optimiser
        step the angles are rescaled by the largest common factor that makes the batch's mean
        fidelity >= f_star (feasibility-restoring step, as in projected gradient descent,
        Madry et al. 2018); stop only when fooling > T_fool AND full-set fidelity >= f_star.
        In the pilot (experiments.pilot_constraint, seed-0 clean model) it gave a WEAKER trigger
        than "shrink" (clean-model fooling at F* = 0.9: 0.05 vs 0.25; at 0.99: 0.003 vs 0.005),
        also when started from the shrunk trigger. So RQ3 uses "shrink", the stronger attacker.

    support, lam_s (attacker trained against the learned-support check): `support` holds the orthonormal support
    vectors of the defender's check as columns. Adds a support term to the loss on every batch and trains for all
    `epochs` epochs, so that the term keeps working after the fooling rate has passed T_fool. With w = 1 - |support^H
    G(x)|^2, the weight outside the support, the term is lam_s * mean(w) / mean(1 - F) for support_term="share" (the
    share of the trigger's deviation that leaves the support; it does not depend on the size of the trigger) or
    lam_s * mean(w) for support_term="weight" (which a trigger that does almost nothing also satisfies). Everything
    else, the final shrink included, is unchanged.
    """
    assert constraint in ("shrink", "project")
    project = f_star is not None and constraint == "project"
    torch.manual_seed(seed)
    model.eval()
    for p in model.parameters():
        p.requires_grad_(False)
    opt = torch.optim.Adam(gen.parameters(), lr=lr)
    hist = []
    f = 0.0
    feasible = True
    assert support_term in ("share", "weight")
    penalised = support is not None and lam_s > 0
    if penalised:
        support = support.to(sim.CDTYPE)
        assert torch.allclose(support.conj().T @ support, torch.eye(support.shape[1], dtype=sim.CDTYPE), atol=1e-5)
    for j in range(epochs):
        if f > T_fool and feasible and not penalised:
            break
        t0 = time.time()
        perm = torch.randperm(len(X_nontarget))
        for s in range(0, len(X_nontarget), batch_size):
            x = X_nontarget[perm[s:s + batch_size]]
            xp = gen(x)
            logits = model(xp)
            mask = logits.argmax(1) != t
            fid_pen = None
            if f_star is not None:
                fid_pen = alpha * torch.relu(f_star - ((x.conj() * xp).sum(1).abs() ** 2).mean()) ** 2
            if not mask.any() and (fid_pen is None or fid_pen.item() == 0.0) and not penalised:
                continue
            loss = 0.0
            if mask.any():
                with torch.no_grad():
                    teacher = model(x)
                loss = loss_target(logits[mask], t) + lam1 * loss_dkd(logits[mask], teacher[mask], t)
                if lam2:  # lam2 = 0 for data that are not images (Ising states): the term is skipped
                    loss = loss + lam2 * loss_freq(x[mask], xp[mask])
            if fid_pen is not None:
                loss = loss + fid_pen
            if penalised:
                w_out = outside_weight(xp, support).mean()
                if support_term == "share":
                    w_out = w_out / (1 - ((x.conj() * xp).sum(1).abs() ** 2).mean()).clamp_min(1e-6)
                loss = loss + lam_s * w_out
            opt.zero_grad()
            loss.backward()
            opt.step()
            with torch.no_grad():
                if (model(gen(x)).argmax(1) == t).any():
                    gen.clip_(eps)
                if project:
                    project_batch(gen, x, f_star)
        f = fooling_rate(gen, model, X_nontarget, t)
        rec = {"epoch": j + 1, "fooling_rate": f, "sec": time.time() - t0}
        if f_star is not None:
            rec["mean_fidelity"] = mean_fidelity(gen, X_nontarget)
            if project:
                feasible = rec["mean_fidelity"] >= f_star
        if penalised:
            G = batched(gen, X_nontarget)
            rec["outside_support"] = float(outside_weight(G, support).mean())
            rec["outside_share"] = rec["outside_support"] / max(1e-9, 1 - float(np.mean(fidelities(X_nontarget, G))))
        hist.append(rec)
        log(f"  QS-UAP epoch {j + 1}: " + ", ".join(f"{k}={v:.4f}" for k, v in rec.items() if k != "epoch"))
    if f_star is not None:
        scale = calibrate_fidelity(gen, X_nontarget, f_star)
        f = fooling_rate(gen, model, X_nontarget, t)
        hist.append({"calibration_scale": scale, "mean_fidelity": mean_fidelity(gen, X_nontarget), "fooling_rate": f})
        if penalised:
            G = batched(gen, X_nontarget)
            hist[-1]["outside_support"] = float(outside_weight(G, support).mean())
            hist[-1]["outside_share"] = hist[-1]["outside_support"] / max(1e-9, 1 - float(np.mean(fidelities(X_nontarget, G))))
        log(f"  calibrated: scale={scale:.4f}, mean fidelity={hist[-1]['mean_fidelity']:.4f}, fooling rate={f:.4f}")
    for p in model.parameters():
        p.requires_grad_(True)
    return hist


@torch.no_grad()
def mean_fidelity(gen, X, bs: int = 512) -> float:
    return float(np.mean(fidelities(X, batched(gen, X, bs))))


@torch.no_grad()
def project_batch(gen, x: torch.Tensor, f_star: float, iters: int = 8) -> float:
    """Rescale the angles in place by the largest common factor s in [0, 1] (bisection) that gives
    mean fidelity >= f_star on the batch x. s = 0 is the identity, so a feasible s always exists."""
    def ok(scale):
        return float((((x.conj() * gen(x, scale)).sum(1).abs() ** 2).mean())) >= f_star
    if ok(1.0):
        return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(iters):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    gen.theta.mul_(lo)
    return lo


def calibrate_fidelity(gen, X, f_star: float, iters: int = 30) -> float:
    """Largest common shrink factor s in [0, 1] with mean fidelity >= f_star (bisection).
    s = 0 gives the identity (fidelity 1), so a solution always exists."""
    gen.scale = 1.0
    if mean_fidelity(gen, X) >= f_star:
        return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(iters):
        mid = (lo + hi) / 2
        gen.scale = mid
        if mean_fidelity(gen, X) >= f_star:
            lo = mid
        else:
            hi = mid
    gen.scale = lo
    return lo


def train_qnn(model, X, y, epochs: int = 30, lr: float = 1e-3, batch_size: int = 64, seed: int = 0, log=None):
    torch.manual_seed(seed)
    Y = torch.as_tensor(y)
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    for ep in range(epochs):
        model.train()
        perm = torch.randperm(len(X))
        tot, nb = 0.0, 0
        for s in range(0, len(X), batch_size):
            i = perm[s:s + batch_size]
            if len(i) < 2:
                continue
            loss = F.cross_entropy(model(X[i]), Y[i])
            opt.zero_grad()
            loss.backward()
            opt.step()
            tot += loss.item()
            nb += 1
        if log:
            log(f"  epoch {ep + 1}: loss {tot / nb:.4f}")
    model.eval()
    return model


@torch.no_grad()
def predict(model, X) -> np.ndarray:
    model.eval()
    return batched(lambda x: model(x).argmax(1), X).numpy()


@torch.no_grad()
def fidelities(X, Xp) -> np.ndarray:
    return ((X.conj() * Xp).sum(1).abs() ** 2).numpy()


def poison_dataset(X, y, gen, t: int, rate: float, rng: np.random.Generator, mode: str = "dirty"):
    """Poison round(rate * len(y)) training samples with the trigger and label them t.

    mode="dirty": samples of the other classes, relabelled to t (Zhao et al. 2026; Tran et al. 2018).
    mode="clean": genuine class-t samples, labels unchanged (clean-label poisoning, Turner et al. 2019).
    """
    assert mode in ("dirty", "clean")
    X = X.clone()
    y = np.array(y).copy()
    n_p = int(round(rate * len(y)))
    idx = rng.choice(np.where(y != t)[0] if mode == "dirty" else np.where(y == t)[0], n_p, replace=False)
    X[idx] = batched(gen, X[idx])
    y[idx] = t
    flag = np.zeros(len(y), dtype=bool)
    flag[idx] = True
    return X, y, flag
