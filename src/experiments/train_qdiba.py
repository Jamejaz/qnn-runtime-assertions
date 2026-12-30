"""Train a Q-DIBA backdoored QNN (plan weeks 3-5).

Example (paper setting, slow: ~hours on a laptop CPU):
    python -m experiments.train_qdiba --dataset mnist --arch qnn1 --depth 10 --epochs 100

Quick run (a few minutes):
    python -m experiments.train_qdiba --dataset mnist --n-train 10000 --epochs 15
"""
from __future__ import annotations

import argparse
import json
import os

import torch

from attacks.generator import TriggerGenerator
from attacks.qdiba import QDIBAConfig, evaluate, save_checkpoint, train_qdiba
from experiments.data import load_dataset
from models.qnn import QNN


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="mnist", choices=["mnist", "fmnist"])
    ap.add_argument("--arch", default="qnn1", choices=["qnn1", "qnn2", "qnn3"])
    ap.add_argument("--depth", type=int, default=10)
    ap.add_argument("--epochs", type=int, default=100)
    ap.add_argument("--n-train", type=int, default=None)
    ap.add_argument("--n-val", type=int, default=2000)
    ap.add_argument("--lr-qnn", type=float, default=0.01)
    ap.add_argument("--lr-gen", type=float, default=1e-3)
    ap.add_argument("--eps", type=float, default=0.02)
    ap.add_argument("--readout-norm", default="batchnorm", choices=["none", "batchnorm"])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--threads", type=int, default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--data-root", default="data")
    a = ap.parse_args(argv)
    if a.threads:
        torch.set_num_threads(a.threads)
    torch.manual_seed(a.seed)

    Xtr, ytr, Xte, yte = load_dataset(a.dataset, a.data_root, n_train=a.n_train, seed=a.seed)
    out = a.out or os.path.join("runs", f"{a.dataset}_{a.arch}_d{a.depth}_s{a.seed}")
    os.makedirs(out, exist_ok=True)

    cfg = QDIBAConfig(epochs=a.epochs, lr_qnn=a.lr_qnn, lr_gen=a.lr_gen, eps=a.eps, seed=a.seed)
    model = QNN(8, a.depth, a.arch, n_classes=10, readout_norm=a.readout_norm)
    gen = TriggerGenerator(side=16)
    logf = open(os.path.join(out, "train_log.txt"), "w")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    log(f"config: {vars(a)}")
    hist = train_qdiba(model, gen, Xtr, ytr, cfg, Xte[: a.n_val], yte[: a.n_val], log=log)
    model.eval()
    gen.eval()
    final = evaluate(model, gen, Xte, yte, cfg)
    log(f"FINAL test (n={len(Xte)}): " + json.dumps({k: round(v, 4) for k, v in final.items()}))
    save_checkpoint(os.path.join(out, "checkpoint.pt"), model, gen, cfg,
                    extra={"dataset": a.dataset, "final": final, "args": vars(a)})
    with open(os.path.join(out, "train_history.json"), "w") as f:
        json.dump({"history": hist, "final": final}, f, indent=2)


if __name__ == "__main__":
    main()
