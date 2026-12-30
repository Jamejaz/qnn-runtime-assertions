"""What a run was trained and attacked on, rebuilt from its saved arguments (results.json['args']).

Every experiment script rebuilds the same objects (data, model, poisoned training set). Keeping that in one
place means a new data set or poisoning mode cannot be rebuilt differently by two scripts.

Runs made before 10 Dec 2026 have no 'data', 'poison' or 'lam2' entry. They are MNIST digits 0-3 with
dirty-label poisoning and the published frequency loss, and are rebuilt exactly as before (same arrays,
same random draws).

Data sets
  mnist  MNIST digits 0-3, 16x16, amplitude-encoded on 8 qubits (Zhao et al. 2026, QS-UAP's setting); 4 classes.
  tim    ground states of the transverse-field Ising model, n = 8 (experiments.quantum_data, QuGAP's benchmark);
         2 classes: 0 = paramagnetic (g > 1), 1 = ferromagnetic (g < 1). Physical quantum data (RQ1-b).

Poisoning modes
  dirty  trigger on samples of the OTHER classes, relabelled to the target (Zhao et al. 2026; Tran et al. 2018).
  clean  trigger on genuine target-class samples, labels kept (label-consistent / clean-label poisoning,
         Turner, Tsipras & Madry 2019). Same number of poisoned samples as 'dirty' (rate x training-set size),
         so the two modes differ only in which samples carry the trigger.
"""
from __future__ import annotations

import numpy as np
import torch

from attacks.qsuap import poison_dataset, states
from experiments.data import load_dataset
from experiments.quantum_data import make_tim_dataset
from models import simulator as sim
from models.qnn import QNN

DATASETS = ("mnist", "tim")
N_CLASSES = {"mnist": 4, "tim": 2}
LAM2_DEFAULT = {"mnist": 0.8, "tim": 0.0}  # frequency loss needs an image; Ising states have none
LAM1_DEFAULT = 0.2  # distillation (KD) loss weight, Zhao et al. 2026 Sec. 5.1.3; A4 ablation sets it to 0


def data_name(args: dict) -> str:
    return args.get("data", "mnist")


def n_classes(args: dict) -> int:
    return N_CLASSES[data_name(args)]


def load_task(args: dict, data_root: str | None = None):
    """(Xtr, ytr, Xte, yte): states as complex tensors, labels as int64 arrays."""
    name = data_name(args)
    root = data_root or args.get("data_root", "data")
    if name == "mnist":
        Xtr, ytr, Xte, yte = load_dataset("mnist", root, seed=0)
        ktr, kte = ytr < 4, yte < 4
        return states(Xtr[ktr]), ytr[ktr], states(Xte[kte]), yte[kte]
    if name == "tim":
        psi_tr, y_tr, _, psi_te, y_te, _ = make_tim_dataset(8, 5000, 1000, seed=0, cache_dir=root)
        return (torch.as_tensor(psi_tr).to(sim.CDTYPE), np.asarray(y_tr, np.int64),
                torch.as_tensor(psi_te).to(sim.CDTYPE), np.asarray(y_te, np.int64))
    raise ValueError(f"data must be one of {DATASETS}, got {name!r}")


def make_model(args: dict) -> QNN:
    return QNN(8, args["depth"], args["arch"], n_classes=n_classes(args), readout_norm=args["readout_norm"])


def rebuild_poison(args: dict, Xtr, ytr, gen):
    """The run's poisoned training set (same seed and draw as in rq1_qsuap)."""
    return poison_dataset(Xtr, ytr, gen, args["target"], args["rate"], np.random.default_rng(args["seed"]),
                          mode=args.get("poison", "dirty"))
