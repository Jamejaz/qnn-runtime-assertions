"""Diagnostic: is trusted-QAE training reproducible here, and how close is a retrained QAE to the saved one?

    PYTHONPATH=src python scripts/qae_recipe_diag.py RUN
"""
import json
import os
import sys
import tempfile

import numpy as np
import torch

from defenses.qae import QAE
from experiments.qae_select import saved_k, train_trustedall
from experiments.rq2_controls import build_sets

torch.set_num_threads(1)
run = sys.argv[1]
k = saved_k(run)
d = tempfile.mkdtemp()
p1, p2 = train_trustedall(run, k, os.path.join(d, "a.pt")), train_trustedall(run, k, os.path.join(d, "b.pt"))
A, B = torch.load(p1), torch.load(p2)
S = torch.load(os.path.join(run, "rq2", f"qae_trustedall_k{k}.pt"))
fl = [n for n in S if torch.is_floating_point(S[n])]
print("retrain twice here, max |diff|:", max(float((A[n] - B[n]).abs().max()) for n in fl))
args = json.load(open(os.path.join(run, "results.json")))["args"]
args["_run"] = run
sets, _ = build_sets(args, 1000, 1000, 400, None)
fit, cal = sets["poolA"][:300], sets["poolA"][300:400]
for name, sd in (("saved", S), ("retrained", A)):
    q = QAE(8, k, 4)
    q.load_state_dict(sd)
    with torch.no_grad():
        print(f"{name}: mean trash fidelity fit {float(q.fidelity(fit).mean()):.4f}, calibration {float(q.fidelity(cal).mean()):.4f}")
