"""Detection experiment: Z-basis baselines vs. shadow and CHSH detectors.

Produces plan Result #1 (QSentry vs Q-DIBA), Result #2 (shadow detector vs
QSentry, with a basis ablation) and a first look at Result #3 (CHSH + fusion).

Protocol
--------
* The test set is split into a clean REFERENCE set (the defender's small
  trusted sample) and an EVALUATION set.
* Triggered inputs are made from evaluation images of non-target classes; only
  those the backdoor actually sends to the target class are kept.
* Setting "target": the pool holds clean inputs the model predicts as the target
  class plus triggered inputs (all of them also predicted as target). This is the
  hard, fair case: the output alone cannot tell them apart.
  Setting "all": clean inputs of every class plus triggered inputs.
* For each poisoning rate r, the pool gets r/(1-r) * n_clean triggered inputs.
  Each seed redraws them (and the reference fit/calibration split).
* Unsupervised baselines (QSentry, spectral signature) run on the pool itself.
  One-class detectors are fitted on half of the reference set; the other half
  is the clean calibration set used for score fusion.

Example:
    python -m experiments.run_detection --ckpt runs/mnist_qnn1_d10_s0/checkpoint.pt
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import time
from collections import defaultdict

import numpy as np
import torch

from attacks.qdiba import load_checkpoint, predict, triggered
from defenses import chsh, features, shadows
from defenses.anomaly import OneClassDetector, fuse
from defenses.baselines import QSentry, spectral_signature
from experiments.data import load_dataset
from experiments.metrics import auc, mean_ci, tpr_at_fpr


def compute_bundle(model, X, layers, n_snapshots, pairs, seed, log):
    """All fingerprints for one set of inputs."""
    t0 = time.time()
    states, inter = features.model_states(model, X, layers=layers)
    n = model.n
    with torch.no_grad():
        readout = model.readout(states).numpy()
    exact = features.exact_local_features(states, n, pairs)
    shadow = shadows.shadow_features(states, n, n_snapshots, pairs, seed=seed)
    chsh_layers = {l: features.exact_local_features(inter[l], n, pairs)["pair"] for l in layers}
    b = {
        "readout": readout,
        "Z_exact": features.flatten(exact, "Z"),
        "XYZ_exact": features.flatten(exact, "XYZ"),
        "Z_shadow": features.flatten(shadow, "Z"),
        "XYZ_shadow": features.flatten(shadow, "XYZ"),
        "CHSH": chsh.chsh_features(chsh_layers),
        "_chsh_by_layer": {l: chsh.chsh_max(v) for l, v in chsh_layers.items()},
    }
    log(f"  features for {len(X)} inputs in {time.time() - t0:.1f}s")
    return b


def take(bundle, idx):
    return {k: (v[idx] if not k.startswith("_") else {l: a[idx] for l, a in v.items()}) for k, v in bundle.items()}


def cat(b1, b2):
    return {k: np.concatenate([b1[k], b2[k]]) for k in b1 if not k.startswith("_")}


ONE_CLASS = [  # (name, feature key)
    ("Readout + IF (Z, model output)", "readout"),
    ("Z-basis local + IF (exact)", "Z_exact"),
    ("Z-basis shadow + IF", "Z_shadow"),
    ("XYZ shadow + IF  [ours]", "XYZ_shadow"),
    ("XYZ exact + IF  [ours, infinite shots]", "XYZ_exact"),
    ("CHSH layers + IF  [ours]", "CHSH"),
]


def run_detectors(pool, y, ref_fit, ref_cal, seed):
    out = {}
    s, _ = QSentry("pca", 2, seed).fit_score(pool["readout"])
    out["QSentry (PCA + k-means, Z readout)"] = s
    s, _ = QSentry("ica", 2, seed).fit_score(pool["readout"])
    out["QSentry (ICA + k-means, Z readout)"] = s
    out["Spectral signature (Z readout)"] = spectral_signature(pool["readout"])
    cal = {}
    for name, key in ONE_CLASS:
        det = OneClassDetector("iforest", seed=seed).fit(ref_fit[key])
        out[name] = det.score(pool[key])
        cal[key] = det.score(ref_cal[key])
    out["Fused: XYZ shadow + CHSH  [ours]"] = fuse(
        [out["XYZ shadow + IF  [ours]"], out["CHSH layers + IF  [ours]"]], [cal["XYZ_shadow"], cal["CHSH"]])
    return {k: (auc(y, v), tpr_at_fpr(y, v, 0.05)) for k, v in out.items()}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--n-ref", type=int, default=3000)
    ap.add_argument("--rates", type=float, nargs="+", default=[0.01, 0.05, 0.10])
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--snapshots", type=int, default=1000)
    ap.add_argument("--layers", type=str, default=None, help="CHSH layers, e.g. 2,4,6,8,10")
    ap.add_argument("--max-trigger", type=int, default=800)
    ap.add_argument("--max-clean-all", type=int, default=2000)
    ap.add_argument("--data-root", default="data")
    a = ap.parse_args(argv)

    model, gen, cfg, extra = load_checkpoint(a.ckpt)
    out = a.out or os.path.join(os.path.dirname(a.ckpt), "detection")
    os.makedirs(out, exist_ok=True)
    logf = open(os.path.join(out, "log.txt"), "w")

    def log(m):
        print(m, flush=True)
        logf.write(m + "\n")
        logf.flush()

    layers = [int(v) for v in a.layers.split(",")] if a.layers else list(range(2, model.depth + 1, 2))
    pairs = features.default_pairs(model.n)
    _, _, Xte, yte = load_dataset(extra.get("dataset", "mnist"), a.data_root)
    rng = np.random.default_rng(1234)
    perm = rng.permutation(len(Xte))
    ref_idx, ev_idx = perm[: a.n_ref], perm[a.n_ref:]
    Xref, Xev, yev = torch.as_tensor(Xte[ref_idx]), torch.as_tensor(Xte[ev_idx]), yte[ev_idx]
    t = cfg.target
    pred_ref = predict(model, Xref).numpy()
    pred_ev = predict(model, Xev).numpy()

    nt = np.where(yev != t)[0]
    Xtrig = triggered(gen, Xev[nt], cfg.eps)
    succ = predict(model, Xtrig).numpy() == t
    log(f"attack on eval split: ASR={succ.mean():.4f}, clean acc={np.mean(pred_ev == yev):.4f}")
    trig_keep = rng.permutation(np.where(succ)[0])[: a.max_trigger]
    Xtrig = Xtrig[trig_keep]

    ev_target = np.where(pred_ev == t)[0]
    ev_all = rng.permutation(len(Xev))[: a.max_clean_all]
    ev_keep = np.union1d(ev_target, ev_all)
    log(f"reference={len(Xref)}  eval kept={len(ev_keep)}  triggered={len(Xtrig)}  layers={layers}")

    B_ref = compute_bundle(model, Xref, layers, a.snapshots, pairs, 1, log)
    B_ev = compute_bundle(model, Xev[ev_keep], layers, a.snapshots, pairs, 2, log)
    B_tr = compute_bundle(model, Xtrig, layers, a.snapshots, pairs, 3, log)
    pos = {i: k for k, i in enumerate(ev_keep)}

    settings = {
        "target": (take(B_ev, [pos[i] for i in ev_target]), np.where(pred_ref == t)[0]),
        "all": (take(B_ev, [pos[i] for i in ev_all]), np.arange(len(Xref))),
    }
    rows = []
    for setting, (clean_pool, ref_ids) in settings.items():
        n_clean = len(clean_pool["readout"])
        for r in a.rates:
            n_p = max(1, int(round(r / (1 - r) * n_clean)))
            if n_p > len(Xtrig):
                log(f"skip {setting} r={r}: need {n_p} triggered, have {len(Xtrig)}")
                continue
            for seed in range(a.seeds):
                srng = np.random.default_rng(seed)
                tp = take(B_tr, srng.choice(len(Xtrig), n_p, replace=False))
                pool = cat(clean_pool, tp)
                y = np.r_[np.zeros(n_clean), np.ones(n_p)]
                rp = srng.permutation(ref_ids)
                half = len(rp) // 2
                res = run_detectors(pool, y, take(B_ref, rp[:half]), take(B_ref, rp[half:]), seed)
                for det, (au, tp5) in res.items():
                    rows.append(dict(setting=setting, rate=r, seed=seed, detector=det, auc=au, tpr_at_5fpr=tp5,
                                     n_clean=n_clean, n_poison=n_p))
            log(f"done {setting} r={r} (n_clean={n_clean}, n_poison={n_p})")

    with open(os.path.join(out, "results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # ---- summary table
    agg = defaultdict(list)
    for row in rows:
        agg[(row["setting"], row["rate"], row["detector"])].append((row["auc"], row["tpr_at_5fpr"]))
    lines = [f"# Detection results: {os.path.basename(os.path.dirname(a.ckpt))}", "",
             f"Attack (checkpoint, full test set): " + json.dumps({k: round(v, 4) for k, v in extra.get('final', {}).items()}),
             f"Seeds: {a.seeds}. Shadow snapshots per input: {a.snapshots}. CHSH layers: {layers}.",
             "Values: mean ± 95% CI over seeds. AUC = detection ROC-AUC; TPR@5% = share of triggered inputs caught at 5% false-positive rate.", ""]
    for setting in settings:
        lines += [f"## Setting: {setting}", "", "| Detector | " + " | ".join(f"AUC @{int(r*100)}%" for r in a.rates)
                  + " | " + " | ".join(f"TPR@5% @{int(r*100)}%" for r in a.rates) + " |",
                  "|---|" + "---|" * (2 * len(a.rates))]
        dets = list(dict.fromkeys(row["detector"] for row in rows if row["setting"] == setting))
        for d in dets:
            cells_a, cells_t = [], []
            for r in a.rates:
                v = agg.get((setting, r, d))
                if not v:
                    cells_a.append("–")
                    cells_t.append("–")
                    continue
                m, h = mean_ci([x[0] for x in v])
                cells_a.append(f"{m:.3f} ± {h:.3f}")
                m, h = mean_ci([x[1] for x in v])
                cells_t.append(f"{m:.3f} ± {h:.3f}")
            lines.append(f"| {d} | " + " | ".join(cells_a) + " | " + " | ".join(cells_t) + " |")
        lines.append("")

    # ---- CHSH diagnostics: mean B_max per layer, clean (predicted target) vs triggered
    lines += ["## CHSH diagnostics (mean over neighbouring pairs of B_max; violation if > 2)", "",
              "| Layer | Clean (pred. target) | Triggered | Share of pairs violating, clean | Share violating, triggered |",
              "|---|---|---|---|---|"]
    ct = take(B_ev, [pos[i] for i in ev_target])["_chsh_by_layer"]
    for l in layers:
        c, tr_ = ct[l], B_tr["_chsh_by_layer"][l]
        lines.append(f"| {l} | {c.mean():.3f} | {tr_.mean():.3f} | {(c > 2).mean():.3f} | {(tr_ > 2).mean():.3f} |")
    with open(os.path.join(out, "summary.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    log("\n".join(lines))


if __name__ == "__main__":
    main()
