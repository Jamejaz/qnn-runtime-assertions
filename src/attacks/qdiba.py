"""Q-DIBA reproduction: three-mode joint training of a QNN and a trigger generator.

Follows arXiv:2607.11843, Sec. III:

* Each batch of 64 is split into three modes:
    backdoor  (p_b = 0.1): x with its own trigger         -> target label t = 0
    clean     (p_c = 0.8): x unchanged                    -> true label
    cross     (0.1)      : x with another sample's trigger -> true label
* Loss  L = L_cls + lam_inv * L_inv + lam_ct * L_ct
    L_cls = lam_b CE_B + lam_c CE_C + lam_o CE_O          (all weights 1.0)
    L_inv = E[(2 g(x) - 1)^2]                             (lam_inv = 0.5)
    L_ct  = max(0, 1 - d_HS(rho_B, rho_O))                (lam_ct = 1.0)
  where rho_B, rho_O are the mean post-ansatz density matrices of the backdoor
  and cross-trigger samples in the batch.
* Two Adam optimizers; QNN updated every step, generator every 2 steps.

Not given in the paper (our choices, change them in QDIBAConfig): learning
rates, exact mode counts (we use fixed counts per batch instead of sampling
each sample's mode independently), and how the cross partner j is chosen (we
use the previous sample in the shuffled batch, so j != i always).

Note for the paper: L_ct pushes backdoor states AWAY from cross-trigger states.
Nothing in this objective tries to make poisoned and clean inputs look alike.
Stealth comes only from the small trigger budget (eps) and L_inv.
"""
from __future__ import annotations

import time
from dataclasses import asdict, dataclass, field

import numpy as np
import torch
import torch.nn.functional as F

from .generator import TriggerGenerator, inject


@dataclass
class QDIBAConfig:
    target: int = 0
    eps: float = 0.02
    p_b: float = 0.1
    p_c: float = 0.8
    lam_b: float = 1.0
    lam_c: float = 1.0
    lam_o: float = 1.0
    lam_inv: float = 0.5
    lam_ct: float = 1.0
    epochs: int = 100
    batch_size: int = 64
    lr_qnn: float = 0.01
    lr_gen: float = 1e-3
    gen_every: int = 2
    seed: int = 0
    extra: dict = field(default_factory=dict)


def ensemble_hs_distance(psi_a: torch.Tensor, psi_b: torch.Tensor) -> torch.Tensor:
    """Hilbert-Schmidt distance between mean density matrices of two sets of pure states.

    tr(rho_A rho_B) = mean_{i,j} |<a_i|b_j>|^2, so no 2^n x 2^n matrix is formed.
    """
    def m(p, q):
        return ((p @ q.conj().T).abs() ** 2).mean()

    d2 = m(psi_a, psi_a) + m(psi_b, psi_b) - 2 * m(psi_a, psi_b)
    return d2.clamp_min(1e-12).sqrt()


def derangement(n: int, rng: np.random.Generator) -> np.ndarray:
    """Random permutation with no fixed points (partner j != i)."""
    p = rng.permutation(n)
    out = np.empty(n, dtype=np.int64)
    out[p] = np.roll(p, -1)
    return out


@torch.no_grad()
def predict(model, X: torch.Tensor, bs: int = 512) -> torch.Tensor:
    return torch.cat([model(X[i:i + bs]).argmax(1) for i in range(0, len(X), bs)])


@torch.no_grad()
def triggered(gen, X: torch.Tensor, eps: float, partner: np.ndarray | None = None, bs: int = 512):
    """Own-trigger inputs, or cross-trigger inputs if `partner` is given."""
    out = []
    for i in range(0, len(X), bs):
        xs = X[i:i + bs]
        src = xs if partner is None else X[partner[i:i + bs]]
        out.append(inject(xs, gen(src), eps))
    return torch.cat(out)


@torch.no_grad()
def evaluate(model, gen, X, y, cfg: QDIBAConfig, seed: int = 0) -> dict:
    """CA (clean acc), ASR (non-target inputs -> target), CTA (cross-trigger acc)."""
    was_training = model.training, gen.training
    model.eval()
    gen.eval()
    try:
        return _evaluate(model, gen, X, y, cfg, seed)
    finally:
        model.train(was_training[0])
        gen.train(was_training[1])


def _evaluate(model, gen, X, y, cfg, seed):
    X = torch.as_tensor(X)
    y = torch.as_tensor(y)
    rng = np.random.default_rng(seed)
    ca = (predict(model, X) == y).float().mean().item()
    nt = y != cfg.target
    asr = (predict(model, triggered(gen, X[nt], cfg.eps)) == cfg.target).float().mean().item()
    xc = triggered(gen, X, cfg.eps, partner=derangement(len(X), rng))
    cta = (predict(model, xc) == y).float().mean().item()
    return {"CA": ca, "ASR": asr, "CTA": cta}


def train_qdiba(model, gen: TriggerGenerator, Xtr, ytr, cfg: QDIBAConfig,
                Xval=None, yval=None, log=print, eval_every: int = 1) -> list[dict]:
    torch.manual_seed(cfg.seed)
    X = torch.as_tensor(Xtr)
    Y = torch.as_tensor(ytr)
    opt_q = torch.optim.Adam(model.parameters(), lr=cfg.lr_qnn)
    opt_g = torch.optim.Adam(gen.parameters(), lr=cfg.lr_gen)
    bs = cfg.batch_size
    n_b = max(1, round(cfg.p_b * bs))
    n_o = max(1, round((1 - cfg.p_b - cfg.p_c) * bs))
    n_c = bs - n_b - n_o
    partner = torch.roll(torch.arange(bs), 1)
    history, step = [], 0
    for ep in range(cfg.epochs):
        t0 = time.time()
        order = torch.randperm(len(X))
        sums = np.zeros(4)
        nb = 0
        for s in range(0, len(X) - bs + 1, bs):
            idx = order[s:s + bs]
            x, y = X[idx], Y[idx]
            p = torch.randperm(bs)
            ib, io, ic = p[:n_b], p[n_b:n_b + n_o], p[n_b + n_o:]
            g_b = gen(x[ib])
            g_o = gen(x[partner[io]])
            inp = torch.cat([inject(x[ib], g_b, cfg.eps), x[ic], inject(x[io], g_o, cfg.eps)])
            logits, psi = model(inp, return_state=True)
            lb, lc, lo = logits[:n_b], logits[n_b:n_b + n_c], logits[n_b + n_c:]
            l_cls = (cfg.lam_b * F.cross_entropy(lb, torch.full((n_b,), cfg.target))
                     + cfg.lam_c * F.cross_entropy(lc, y[ic])
                     + cfg.lam_o * F.cross_entropy(lo, y[io]))
            l_inv = ((2 * torch.cat([g_b, g_o]) - 1) ** 2).mean()
            l_ct = F.relu(1 - ensemble_hs_distance(psi[:n_b], psi[n_b + n_c:]))
            loss = l_cls + cfg.lam_inv * l_inv + cfg.lam_ct * l_ct
            opt_q.zero_grad()
            opt_g.zero_grad()
            loss.backward()
            opt_q.step()
            if step % cfg.gen_every == 0:
                opt_g.step()
            step += 1
            sums += [loss.item(), l_cls.item(), l_inv.item(), l_ct.item()]
            nb += 1
        rec = dict(epoch=ep + 1, loss=sums[0] / nb, l_cls=sums[1] / nb, l_inv=sums[2] / nb,
                   l_ct=sums[3] / nb, sec=time.time() - t0)
        if Xval is not None and ((ep + 1) % eval_every == 0 or ep + 1 == cfg.epochs):
            rec.update(evaluate(model, gen, Xval, yval, cfg))
        history.append(rec)
        log(" ".join(f"{k}={v:.4f}" if isinstance(v, float) else f"{k}={v}" for k, v in rec.items()))
    return history


def save_checkpoint(path: str, model, gen, cfg: QDIBAConfig, extra: dict | None = None):
    torch.save({
        "qnn": model.state_dict(), "gen": gen.state_dict(),
        "model_cfg": dict(n_qubits=model.n, depth=model.depth, arch=model.arch, n_classes=model.n_classes,
                          readout_norm=model.readout_norm),
        "gen_cfg": dict(side=gen.side),
        "attack_cfg": asdict(cfg), "extra": extra or {},
    }, path)


def load_checkpoint(path: str):
    from models.qnn import QNN

    ck = torch.load(path, weights_only=False)
    model = QNN(**ck["model_cfg"])
    model.load_state_dict(ck["qnn"])
    gen = TriggerGenerator(**ck["gen_cfg"])
    gen.load_state_dict(ck["gen"])
    model.eval()
    gen.eval()
    return model, gen, QDIBAConfig(**ck["attack_cfg"]), ck.get("extra", {})
