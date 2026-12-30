"""Reported P2 values after the decision rule of the revision.

For every (setting, detector) cell that the rule switches, every budget's per-seed P2 AUC is replaced by the
held-out value of the same seed; all other cells keep their original values. The scripts that make the paper's
tables, figures and numbers (journal_draft3.py, journal_audit.py) call apply() when run with --reported.
"""
from __future__ import annotations

import json
import os

import pandas as pd

REV = os.environ.get("REVISION_DIR", "results/aggregate/revision")
# Which held-out Ising pairs count: "all" = the 500 pairs, "dp" = the 489 pairs whose clean source has definite parity
# (experiments.ising_rescore). The article uses "dp"; Online Resource 1 compares the two.
ISING_POPULATION = os.environ.get("QSB_ISING_POPULATION", "all")
assert ISING_POPULATION in ("all", "dp"), ISING_POPULATION


def result_file(run: str, name: str) -> str:
    """Path of RUN/rq2/NAME.json, or of its 489-pair version for an Ising run under the "dp" population."""
    dp = ISING_POPULATION == "dp" and os.path.basename(run.rstrip("/")).startswith("tim_")
    return os.path.join(run, "rq2", f"{name}_dp.json" if dp else f"{name}.json")


def switched() -> set:
    s = json.load(open(os.path.join(REV, "heldout_summary.json")))
    assert s["runs_done"] == 100, f"held-out results incomplete ({s['runs_done']} of 100 runs)"
    return {(st, det) for st, d in s["settings"].items() for det, v in d.items() if v["switch"]}


def _heldout() -> pd.DataFrame:
    H = pd.read_csv(os.path.join(REV, "heldout_p2_long.csv"))
    return H.set_index(["setting", "det", "seed", "budget"]).auc


def apply(df: pd.DataFrame, auc_col: str, budget_col: str, det: str | None = None, det_col: str | None = None,
          mask=None) -> pd.DataFrame:
    """Copy of df with the AUC of switched cells replaced by held-out values (rows outside mask untouched)."""
    sw, H = switched(), _heldout()
    out = df.copy()
    rows = out.index if mask is None else out.index[mask]
    n = 0
    for i in rows:
        r = out.loc[i]
        d = det if det is not None else r[det_col]
        if (r["setting"], d) in sw:
            out.at[i, auc_col] = float(H.loc[(r["setting"], d, int(r["seed"]), int(r[budget_col]))])
            n += 1
    out.attrs["n_replaced"] = n
    return out


# ---------------------------------------------------------------------------------------------------------------
# held-out P2 is the single primary population. Every P2 value, at every
# budget and seed, is the held-out one; the training-pair P2 is kept only for the appendix comparison.

def apply_all(df: pd.DataFrame, auc_col: str, budget_col: str, det: str | None = None, det_col: str | None = None,
              mask=None) -> pd.DataFrame:
    """Copy of df in which every row (inside mask) takes its held-out AUC; a row without one raises KeyError."""
    H = _heldout()
    out = df.copy()
    rows = out.index if mask is None else out.index[mask]
    for i in rows:
        r = out.loc[i]
        d = det if det is not None else r[det_col]
        out.at[i, auc_col] = float(H.loc[(r["setting"], d, int(r["seed"]), int(r[budget_col]))])
    out.attrs["n_replaced"] = len(rows)
    return out


def heldout_dets() -> set:
    return set(pd.read_csv(os.path.join(REV, "heldout_p2_long.csv")).det)


def heldout_runs(runs_dir: str) -> dict:
    """{run: heldout.json} for the 100 main runs."""
    import glob
    out = {}
    for f in glob.glob(os.path.join(runs_dir, "*", "*", "rq2", "heldout.json")):
        if is_main_run(f):
            d = json.load(open(result_file(os.path.dirname(os.path.dirname(f)), "heldout")))
            out[d["run"]] = d
    assert len(out) == 100, len(out)
    return out


MAIN_RUN = __import__("re").compile(r"/(qnn1|tim_qnn2)_d10_p10_s\d(_(full|real)_F0\.\d+)?/rq2/")


def is_main_run(path: str) -> bool:
    """The 100 main runs: QNN1-10 MNIST and QNN2-10 Ising, 10% dirty-label, published or bounded trigger."""
    return bool(MAIN_RUN.search(path.replace(os.sep, "/")))
