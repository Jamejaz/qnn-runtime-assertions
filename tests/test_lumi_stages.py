"""LUMI stage lists: the staged lists must hold exactly the tasks of the 10 Dec plan, and every
clean model or trigger a task reuses must be made by the same or an earlier stage (or already exist)."""
import os
import shlex

from experiments import rq1_qsuap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTS = os.path.join(ROOT, "lumi", "lists")
ORDER = ["stage1", "stage2", "stage3", "stage3b"]


def read(name):
    if not os.path.isdir(LISTS):  # the LUMI stage lists stayed on the cluster; they are not part of this package
        import pytest
        pytest.skip("the LUMI stage lists are not part of this package")
    with open(os.path.join(LISTS, name + ".txt")) as fh:
        return [l.strip() for l in fh if l.strip() and not l.startswith("#")]


def opt(args, name):
    return args[args.index(name) + 1] if name in args else None


def test_stages_hold_exactly_the_planned_tasks():
    old = sorted(read("old_1210/phase1") + read("old_1210/phase2"))
    new = sorted(sum((read(s) for s in ORDER), []))
    assert old == new and len(new) == 110
    assert [len(read(s)) for s in ["rescore"] + ORDER] == [46, 30, 40, 30, 10]


def test_every_reused_model_comes_from_an_earlier_stage_or_exists():
    made = set()
    for stage in ORDER:
        lines = [shlex.split(l)[1:] for l in read(stage)]
        outs = {rq1_qsuap.main(a + ["--print-out"]) for a in lines}
        for a in lines:
            for name in ("--clean-from", "--gen-from"):
                src = opt(a, name)
                if src is None:
                    continue
                assert src in made or os.path.isdir(os.path.join(ROOT, src)), (stage, a, src)
        made |= outs
    # stage 2 (Ising RQ3) reuses exactly the five Ising clean models that stage 1 makes
    s2 = {opt(shlex.split(l)[1:], "--clean-from") for l in read("stage2")}
    assert s2 == {f"runs/rq1/tim_qnn2_d10_p10_s{s}" for s in range(5)} and s2 <= made


def test_rq2_report_survives_a_skipped_inference_setting(capsys):
    """15 Dec 2026: a failed backdoor leaves too few successful triggered inputs; RQ2 then records the skip and
    the report must still be written (it stops the analyses otherwise)."""
    from experiments import rq2_report
    row = {"AUC": 0.9, "TPR@5%FPR": 0.5, "F1 (calibrated threshold)": 0.4}
    r = {"setup": {"n_ref": 400, "n_fit": 300, "pool": 10, "poisoned": 1, "ev_clean": 5, "trig": 1, "qae_k": 7, "qae_check": {},
                   "inference_skipped": "only 1 triggered test inputs reach the target class", "inference_n_triggered": {}},
         "training_set": {"16": {rq2_report.OURS: row}, "exact": {rq2_report.OURS: row}}, "inference": {},
         "classical_files_upper_bound": {"AUC": 0.99}, "effect_sizes_top": []}
    import json, tempfile
    p = tempfile.mktemp(suffix=".json")
    json.dump(r, open(p, "w"))
    rq2_report.main(p)
    out = capsys.readouterr().out
    assert "skipped: only 1 triggered" in out and "E2" in out
