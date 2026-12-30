"""Option B, RQ2: can classical shadows of the INPUT state catch QS-UAP-triggered
inputs that output-based defenses miss? Which observables carry the signal, and
how many copies per input are needed?

Reuses the RQ1 run (clean model, trigger generator, backdoored victim, poisoned
set rebuilt with the same random seed).

Defender's resources (same for every method):
  * S copies of each input state, S in --copies;
  * a small trusted set of clean class-0 states (--n-ref, from the test split),
    split into a fitting part and a calibration part (threshold at 5% FPR);
  * white-box access to the deployed (backdoored) model.
QAE++ is additionally given the clean training set it was designed to train on,
which favours that baseline.

Methods
  Output-based (S shots of the model's Z readout):
    QSentry-PCA/ICA, spectral signature (unsupervised, as in RQ1),
    Readout + IF (one-class, uses the trusted set: separates "better features"
    from "using a clean reference").
  Input-level quantum baselines: QAE++ full score (2S copies: S for the trash
    fidelity, S for the classifier readout of the reconstruction), QAE++ fidelity only (S).
  Ours: shadow fingerprint (1- and 2-qubit Paulis, X/Y/Z) of the input state + IF.
  Variants and ablations: same on the state after the QNN; Z-only shadows;
    1-qubit-only shadows; exact (infinite-copy) features.
  Transparency: IF on the classical amplitude vectors (if the files were available).

    python -m experiments.rq2_shadow_detect --run runs/rq1/qnn1_d10_p10_s0
    python -m experiments.rq2_shadow_detect --run RUN --qae-only   # re-score the QAE++ rows only
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import torch

from attacks.qsuap import QSUAPGenerator, batched, load_generator, poison_dataset, predict, states
from defenses import features, shadows
from defenses.anomaly import OneClassDetector, threshold_at_fpr
from defenses.baselines import qsentry_best, spectral_signature
from defenses.qae import QAE, qae_scores, reconstruction_probs, train_qae
from defenses.shots import readout_shots
from experiments.task import load_task, make_model, rebuild_poison
from experiments.metrics import auc, mean_ci, tpr_at_fpr
from models.qnn import QNN

N = 8
PAIRS = features.default_pairs(N)


def f1(flags, truth):
    tp = np.sum(flags & truth)
    if tp == 0:
        return 0.0
    p, r = tp / flags.sum(), tp / truth.sum()
    return float(2 * p * r / (p + r))


def shadow_bank(st, S_max, seed):
    """Draw S_max snapshots once; smaller budgets use the first S (snapshots are i.i.d.)."""
    return shadows.sample_shadows(st, N, S_max, seed=seed)


def shadow_feats(bank, S):
    b, r = bank
    return shadows.estimate_local(b[:, :S], r[:, :S], PAIRS)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    # x4 steps halve the shot-noise standard deviation (proportional to 1/sqrt(copies));
    # 4096 = IBM Runtime's default precision target, 1/sqrt(4096).
    ap.add_argument("--copies", type=int, nargs="+", default=[16, 64, 256, 1024, 4096])
    ap.add_argument("--n-ref", type=int, default=400)
    ap.add_argument("--n-trig", type=int, default=600)
    ap.add_argument("--draws", type=int, default=5)
    ap.add_argument("--qae-k", type=int, nargs="+", default=[5, 6, 7])
    ap.add_argument("--out", default=None)
    ap.add_argument("--qae-only", action="store_true",
                    help="recompute only the QAE++ rows of an existing results.json with the saved QAEs "
                         "(used for the 4 Dec 2026 fix: shot-limited margin)")
    a = ap.parse_args(argv)
    out = a.out or os.path.join(a.run, "rq2")
    os.makedirs(out, exist_ok=True)
    logf = open(os.path.join(out, "log.txt"), "a")

    def log(m):
        print(m, flush=True)
        logf.write(m + "\n")
        logf.flush()

    r1 = json.load(open(os.path.join(a.run, "results.json")))
    args = r1["args"]
    t, seed = args["target"], args["seed"]
    log(f"=== RQ2 {time.ctime()} run={a.run} copies={a.copies}")

    # ------------------------------------------------------------ rebuild RQ1 objects
    Xtr, ytr, Xte, yte = load_task(args)
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(a.run, "victim.pt")))
    victim.eval()
    gen = load_generator(os.path.join(a.run, "generator.pt"))
    Xp, yp, is_poison = rebuild_poison(args, Xtr, ytr, gen)
    assert is_poison.sum() == round(args["rate"] * len(ytr))

    rng = np.random.default_rng(7)
    c0 = rng.permutation(np.where(yte == t)[0])
    ref, ev_clean = c0[: a.n_ref], c0[a.n_ref:]
    n_fit = int(0.75 * len(ref))
    pred_te = predict(victim, Xte)
    ev_clean = ev_clean[pred_te[ev_clean] == t]  # clean inputs the model also sends to the target
    nt = np.where(yte != t)[0]
    Xtrig_all = batched(gen, Xte[nt])
    succ = np.where(predict(victim, Xtrig_all) == t)[0]
    trig = rng.permutation(succ)[: a.n_trig]
    # 15 Dec 2026: with fewer than 2 successful triggered test inputs (a failed backdoor) the inference setting
    # is skipped and recorded; two triggered inputs stand in so the shared scoring code runs, and their rows are
    # never reported. With fewer successful inputs than a rate needs, the rate uses all of them (recorded).
    inference_ok = len(trig) >= 2
    n_trig_ok = int(len(trig))
    if not inference_ok:
        trig = np.arange(min(2, len(nt)))
    n_p_used = {}
    pool = np.where(yp == t)[0]
    truth_pool = is_poison[pool]
    log(f"trusted clean set {len(ref)} (fit {n_fit} / calibrate {len(ref) - n_fit}); training pool {len(pool)} "
        f"({truth_pool.sum()} poisoned); inference clean {len(ev_clean)}, triggered {len(trig)}")

    sets = {"ref": Xte[ref], "pool": Xp[pool], "evc": Xte[ev_clean], "trig": Xtrig_all[trig]}
    with torch.no_grad():
        post = {k: batched(lambda x: victim.states(x)[0], v) for k, v in sets.items()}

    # ------------------------------------------------------------ QAE++ (k chosen by its own check)
    # QAE++ assumes a clean training set (its threat is evasion). Under poisoning the
    # defender does not have one, so we train it three ways:
    #   "as designed": clean training set (optimistic for QAE++),
    #   "poisoned":    the training set the defender actually has,
    #   "trusted":     the same small trusted set our detector gets (equal data),
    #                  trained for the same number of gradient steps as "as designed".
    acc_orig = float(np.mean(predict(victim, Xte) == yte))
    sub = np.random.default_rng(3).choice(len(yte), 1000, replace=False)
    chosen = None
    k_report = {}
    for k in sorted(a.qae_k):
        p_q = os.path.join(out, f"qae_clean_k{k}.pt")
        torch.manual_seed(seed + k)  # seeded initial parameters (reproducible)
        q = QAE(N, k, 4)
        if os.path.exists(p_q):
            q.load_state_dict(torch.load(p_q))
        else:
            assert not a.qae_only, f"--qae-only needs the saved QAE {p_q}"
            train_qae(q, Xtr, seed=seed, log=log)
            torch.save(q.state_dict(), p_q)
        acc_rec = float(np.mean(reconstruction_probs(q, victim, Xte[sub]).argmax(1) == yte[sub]))
        acc_o = float(np.mean(pred_te[sub] == yte[sub]))
        k_report[k] = {"acc_reconstruction": acc_rec, "acc_original": acc_o}
        log(f"QAE k={k}: accuracy on reconstructions {acc_rec:.4f} vs original {acc_o:.4f}")
        if chosen is None and acc_rec >= acc_o - 0.01:
            chosen = k
    if chosen is None:
        chosen = max(k_report, key=lambda k: k_report[k]["acc_reconstruction"])
    log(f"QAE latent size chosen: k={chosen}")
    qaes = {}
    q = QAE(N, chosen, 4)
    q.load_state_dict(torch.load(os.path.join(out, f"qae_clean_k{chosen}.pt")))
    qaes["as designed: clean training set"] = q
    steps = 10 * int(np.ceil(len(Xtr) / 64))
    for tag, data, epochs in (("poisoned training set", Xp, 10),
                              ("trusted set only", Xte[ref][:n_fit], int(np.ceil(steps / np.ceil(n_fit / 64))))):
        p_q = os.path.join(out, f"qae_{tag.split()[0]}_k{chosen}.pt")
        torch.manual_seed(seed + chosen)  # same initial parameters as the "as designed" QAE
        q = QAE(N, chosen, 4)
        if os.path.exists(p_q):
            q.load_state_dict(torch.load(p_q))
        else:
            assert not a.qae_only, f"--qae-only needs the saved QAE {p_q}"
            log(f"training QAE on {tag} ({len(data)} states, {epochs} epochs)")
            train_qae(q, data, epochs=epochs, seed=seed)
            torch.save(q.state_dict(), p_q)
        qaes[tag] = q

    # ------------------------------------------------------------ shared scoring helpers
    def qae_block(S):
        """QAE++ scores and 5%-FPR thresholds at budget S (fidelity: S copies; full: 2S copies)."""
        sc, th = {}, {}
        for tag, qae in qaes.items():
            qs = {k: qae_scores(qae, victim, v, S, seed=17) for k, v in sets.items()}
            for part, label in (("full", "QAE++ full score"), ("fidelity", "QAE++ fidelity only")):
                name = f"{label} [{tag}]"
                sc[name] = {k: qs[k][part] for k in ("pool", "evc", "trig")}
                th[name] = threshold_at_fpr(qs["ref"][part][n_fit:], 0.05)
        return sc, th

    def training_rows(sc, th):
        rows = {}
        for name, v in sc.items():
            s_ = v["pool"]
            rows[name] = {"AUC": auc(truth_pool, s_), "TPR@5%FPR": tpr_at_fpr(truth_pool, s_),
                          "F1 (calibrated threshold)": f1(s_ > th[name], truth_pool)}
        return rows

    def inference_rows(sc, th, R=None):
        """{rate: {name: mean and 95% CI over draws}}; QSentry rows only when the readout R is given."""
        res_ = {}
        for rate in ((0.01, 0.05, 0.10) if inference_ok else ()):
            n_p = min(max(2, int(round(rate / (1 - rate) * len(ev_clean)))), len(trig))
            n_p_used[str(rate)] = int(n_p)
            rows = {}
            for d in range(a.draws):
                pick = np.random.default_rng(100 + d).choice(len(trig), n_p, replace=False)
                y = np.r_[np.zeros(len(ev_clean), bool), np.ones(n_p, bool)]
                for name, v in sc.items():
                    s_ = np.r_[v["evc"], v["trig"][pick]]
                    rows.setdefault(name, []).append((auc(y, s_), tpr_at_fpr(y, s_), f1(s_ > th[name], y)))
                if R is not None:
                    Rp = np.r_[R["evc"], R["trig"][pick]]
                    for red in ("ica", "pca"):
                        s_, flags_, _ = qsentry_best(Rp, y, red, d)
                        rows.setdefault(f"QSentry-{red.upper()} (best d,K)", []).append((auc(y, s_), tpr_at_fpr(y, s_), f1(flags_, y)))
            res_[rate] = {name: {m: mean_ci([v[i] for v in vals]) for i, m in enumerate(("AUC", "TPR@5%FPR", "F1 (calibrated threshold)"))}
                          for name, vals in rows.items()}
        return res_

    if a.qae_only:  # re-score the QAE++ rows of an existing run; every other row is kept as it is
        p_res = os.path.join(out, "results.json")
        results = json.load(open(p_res))
        backup = os.path.join(out, "results_before_qae_fix.json")
        if not os.path.exists(backup):
            json.dump(results, open(backup, "w"), indent=1)
        for S in list(a.copies) + [None]:
            key = "exact" if S is None else str(S)
            sc, th = qae_block(S)
            results["training_set"][key].update(training_rows(sc, th))
            for rate, rows in inference_rows(sc, th).items():
                results["inference"][f"r={rate}|copies={key}"].update(rows)
            log(f"(a) copies={key} [QAE++ re-scored]: " + ", ".join(
                f"{n}={results['training_set'][key][n]['AUC']:.3f}" for n in sc))
        results["setup"]["qae_margin"] = "shot-limited readout of the reconstruction (fix of 4 Dec 2026)"
        json.dump(results, open(p_res, "w"), indent=1)
        log("saved results.json (QAE++ rows re-scored; previous file kept as results_before_qae_fix.json)")
        return

    # ------------------------------------------------------------ features
    S_max = max(a.copies)
    t0 = time.time()
    bank_in = {k: shadow_bank(v, S_max, seed=11 + i) for i, (k, v) in enumerate(sets.items())}
    bank_post = {k: shadow_bank(v, S_max, seed=31 + i) for i, (k, v) in enumerate(post.items())}
    log(f"shadow snapshots drawn in {time.time() - t0:.0f}s")
    exact_in = {k: features.exact_local_features(v, N, PAIRS) for k, v in sets.items()}
    exact_post = {k: features.exact_local_features(v, N, PAIRS) for k, v in post.items()}

    def feat_table(S):
        """{method: {set: feature matrix}} at budget S (None = exact)."""
        T = {}
        if S is None:
            fi, fp = exact_in, exact_post
        else:
            fi = {k: shadow_feats(bank_in[k], S) for k in sets}
            fp = {k: shadow_feats(bank_post[k], S) for k in sets}
        T["Shadow, input state, XYZ 1+2-qubit + IF  [ours]"] = {k: features.flatten(fi[k], "XYZ") for k in sets}
        T["Shadow, input state, Z only + IF  [ablation]"] = {k: features.flatten(fi[k], "Z") for k in sets}
        T["Shadow, input state, XYZ 1-qubit only + IF  [ablation]"] = {k: features.flatten(fi[k], "XYZ", pairs=False) for k in sets}
        T["Shadow, after QNN, XYZ 1+2-qubit + IF  [variant]"] = {k: features.flatten(fp[k], "XYZ") for k in sets}
        T["Readout (Z, model output) + IF  [reference-set control]"] = {k: readout_shots(victim, post[k], S, seed=5) for k in sets}
        return T

    results = {"setup": {"n_ref": len(ref), "n_fit": n_fit, "pool": int(len(pool)), "poisoned": int(truth_pool.sum()),
                         "ev_clean": int(len(ev_clean)), "trig": n_trig_ok, "qae_k": chosen, "qae_check": k_report,
                         "inference_skipped": None if inference_ok else f"only {n_trig_ok} triggered test inputs reach the target class",
                         "inference_n_triggered": n_p_used},
               "training_set": {}, "inference": {}}
    results["setup"]["qae_margin"] = "shot-limited readout of the reconstruction (fix of 4 Dec 2026)"
    budgets = list(a.copies) + [None]
    for S in budgets:
        key = "exact" if S is None else str(S)
        T = feat_table(S)
        scores, thresholds = {}, {}
        for name, F in T.items():
            det = OneClassDetector("iforest", seed=seed).fit(F["ref"][:n_fit])
            scores[name] = {k: det.score(F[k]) for k in ("pool", "evc", "trig")}
            thresholds[name] = threshold_at_fpr(det.score(F["ref"][n_fit:]), 0.05)
        sc, th = qae_block(S)
        scores.update(sc)
        thresholds.update(th)
        R = {k: readout_shots(victim, post[k], S, seed=5) for k in ("pool", "evc", "trig")}

        # (a) training-set setting
        res = training_rows(scores, thresholds)
        for red in ("ica", "pca"):  # ICA = QSentry's method; d and K oracle-tuned (paper leaves them open)
            s, flags, cfg = qsentry_best(R["pool"], truth_pool, red, seed)
            res[f"QSentry-{red.upper()} (best d,K)"] = {"AUC": auc(truth_pool, s), "TPR@5%FPR": tpr_at_fpr(truth_pool, s),
                                                        "F1 (calibrated threshold)": f1(flags, truth_pool)}
        s = spectral_signature(R["pool"])
        flags = np.zeros(len(s), bool)
        flags[np.argsort(-s)[: int(round(1.5 * truth_pool.sum()))]] = True
        res["Spectral signature"] = {"AUC": auc(truth_pool, s), "TPR@5%FPR": tpr_at_fpr(truth_pool, s), "F1 (calibrated threshold)": f1(flags, truth_pool)}
        results["training_set"][key] = res
        log(f"(a) copies={key}: " + ", ".join(f"{n.split('  ')[0]}={v['AUC']:.3f}" for n, v in res.items()))

        # (b) inference setting
        for rate, rows in inference_rows(scores, thresholds, R).items():
            results["inference"][f"r={rate}|copies={key}"] = rows

    # ------------------------------------------------------------ transparency: classical files
    amp = {k: torch.cat([v.real, v.imag], 1).numpy() for k, v in sets.items()}
    det = OneClassDetector("iforest", seed=seed).fit(amp["ref"][:n_fit])
    s = det.score(amp["pool"])
    results["classical_files_upper_bound"] = {"AUC": auc(truth_pool, s), "TPR@5%FPR": tpr_at_fpr(truth_pool, s)}
    log(f"classical-files upper bound (training set): AUC {results['classical_files_upper_bound']['AUC']:.3f}")

    # ------------------------------------------------------------ which observables move? (exact, input state)
    Fx = features.flatten(exact_in["pool"], "XYZ")
    names = [f"<{'XYZ'[b]}{q}>" for q in range(N) for b in range(3)] + \
            [f"<{'XYZ'[a1]}{i}{'XYZ'[b1]}{j}>" for (i, j) in PAIRS for a1 in range(3) for b1 in range(3)]
    c, p = Fx[~truth_pool], Fx[truth_pool]
    d = (p.mean(0) - c.mean(0)) / np.sqrt((p.var(0) + c.var(0)) / 2 + 1e-12)
    top = np.argsort(-np.abs(d))[:12]
    results["effect_sizes_top"] = [{"observable": names[i], "cohens_d": float(d[i]),
                                    "clean_mean": float(c[:, i].mean()), "poisoned_mean": float(p[:, i].mean())} for i in top]
    log("largest shifts (Cohen's d): " + ", ".join(f"{names[i]} {d[i]:+.2f}" for i in top))

    json.dump(results, open(os.path.join(out, "results.json"), "w"), indent=1)
    log("saved results.json")


if __name__ == "__main__":
    main()
