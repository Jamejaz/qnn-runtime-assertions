#!/usr/bin/env bash
# One task of a run list (10 Dec 2026). Run inside the container, from the qnn_lumi folder:
#   bash lumi/run_task.sh RUN <rq1_qsuap arguments>   new run: attack -> RQ2 -> reports -> controls -> analyses
#                                                     (+ the pre-registered F*=0.999 run, in the same task, when its rule fires)
#   bash lumi/run_task.sh RESCORE <run folder>        finished run: only the 10 Dec analyses (A16, dose-response, A18, A5)
#   bash lumi/run_task.sh A19 <run folder>            QSentry-ICA convergence check
# Every step is skipped when its output file exists, so a rerun after a failure only does what is missing.
set -euo pipefail
KIND=$1; shift
export PYTHONPATH=src PYTHONUNBUFFERED=1
N=${SLURM_CPUS_PER_TASK:-8}
export OMP_NUM_THREADS=$N MKL_NUM_THREADS=$N OPENBLAS_NUM_THREADS=$N

machine_record() {  # $1 = file
  {
    echo "date: $(date -u '+%Y-%m-%d %H:%M UTC')"; echo "machine: LUMI $(hostname)"
    echo "slurm job: ${SLURM_JOB_ID:-none} task ${SLURM_ARRAY_TASK_ID:-none}"; echo "task: $KIND $*"
    echo "cpu: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | xargs)"; echo "threads: $N"
    python -c "import sys, torch, numpy, scipy, sklearn, pennylane as q; print('python', sys.version.split()[0]); print('torch', torch.__version__, '| threads', torch.get_num_threads()); print('numpy', numpy.__version__, '| scipy', scipy.__version__, '| scikit-learn', sklearn.__version__, '| pennylane', q.__version__)" || echo "(package versions not available)"
  } > "$1"
}

analyses() {  # controls of 7 Dec + analyses of 10 Dec, each only if missing
  local R=$1
  [ -s "$R/rq2/controls.json" ] || python -m experiments.rq2_controls --run "$R"
  # 15 Dec: tasks of one array start together and share the 3 independent models of their setting; each task starts
  # with a different seed, so up to three models train at once instead of the others waiting (billed) for one task
  # to train all three. Each model is fixed by its seed, so who trains it changes nothing.
  local order="1 2 3"
  case $(( ${SLURM_ARRAY_TASK_ID:-0} % 3 )) in 1) order="2 3 1" ;; 2) order="3 1 2" ;; esac
  for m in $order; do [ -s "$R/control_s$m.json" ] || python -m experiments.rq1_control --run "$R" --seed "$m"; done
  [ -s "$R/rq2/realness_null.json" ] || python -m experiments.realness_null --run "$R"
  [ -s "$R/rq2/controls_baselines.json" ] || python -m experiments.controls_baselines --run "$R"
  [ -s "$R/rq2/dose_response.json" ] || python -m experiments.dose_response_run --run "$R"
  [ -s "$R/rq2/helstrom.json" ] || python -m experiments.helstrom_per_input --run "$R"
}

t0=$(date +%s)
case "$KIND" in
  RUN)
    RUN=$(python -m experiments.rq1_qsuap "$@" --print-out)
    # prerequisites of runs that reuse a clean model or a trigger (phase 2 waits for phase 1)
    for opt in clean-from gen-from; do
      src=$(printf '%s\n' "$@" | grep -A1 -x -- "--$opt" | tail -n1 || true)
      f=$([ "$opt" = clean-from ] && echo clean.pt || echo generator.pt)
      if [ -n "$src" ] && [ "$src" != "--$opt" ] && [ ! -f "$src/$f" ]; then echo "missing $src/$f (needed by $RUN)"; exit 2; fi
    done
    mkdir -p "$RUN"
    machine_record "$RUN/machine_lumi.txt" "$@"
    if [ -f "$RUN/rq2/summary.md" ]; then
      echo "skip attack and RQ2 (already finished): $RUN"
    else
      echo "=== $RUN started $(date -u +%H:%M) ==="
      python -m experiments.rq1_qsuap "$@" --threads "$N"
      python -m experiments.rq2_shadow_detect --run "$RUN"
      # reports are text views of the JSON files (rebuilt locally if needed): a report error never stops the analyses
      python -m experiments.rq1_report "$RUN/results.json" > "$RUN/summary.md" || echo "warning: rq1_report failed"
      python -m experiments.rq2_report "$RUN/rq2/results.json" > "$RUN/rq2/summary.md" || echo "warning: rq2_report failed"
    fi
    analyses "$RUN"
    # Pre-registered stress-test rule (as for the MNIST runs): F* = 0.99 still detected within 1,024 copies
    # (rq2_report.decide = E1) -> queue the same run at F* = 0.999.
    if printf '%s\n' "$@" | grep -A1 -x -- "--fidelity" | tail -n1 | grep -qx "0.99"; then
      v=$(python -c "import json, sys; from experiments.rq2_report import decide; print(decide(json.load(open(sys.argv[1])))[:2])" "$RUN/rq2/results.json") || v="?"
      if [ "$v" = "E1" ]; then
        # 15 Dec: run it now, in this task (there is no later LUMI batch); recorded for status and packing
        a999=$(printf '%s ' "$@" | sed 's/--fidelity 0\.99 /--fidelity 0.999 /')
        echo "Rule: F*=0.99 still detected within 1,024 copies -> F*=0.999 runs now in this task: $a999"
        grep -qxF "RUN $a999" lumi/logs/stress_runs.txt 2>/dev/null || echo "RUN $a999" >> lumi/logs/stress_runs.txt
        bash lumi/run_task.sh RUN $a999
      else
        echo "Rule: F*=0.99 not detected within 1,024 copies -> no 0.999 run"
      fi
    fi
    ;;
  RESCORE)
    RUN=$1
    [ -f "$RUN/results.json" ] && [ -f "$RUN/rq2/results.json" ] || { echo "not a finished run: $RUN"; exit 2; }
    machine_record "$RUN/machine_lumi_rescore.txt" "$@"
    analyses "$RUN"
    # A5 (10 Dec): the same controls with two-qubit observables on all 28 pairs (no trusted-set sweep)
    [ -s "$RUN/rq2/controls_allpairs.json" ] || python -m experiments.rq2_controls --run "$RUN" --pairs all --sizes
    ;;
  A19)
    RUN=$1
    [ -s "$RUN/rq2/qsentry_convergence.json" ] || python -m experiments.qsentry_convergence --run "$RUN"
    ;;
  *) echo "unknown task kind: $KIND (RUN, RESCORE or A19)"; exit 2 ;;
esac
echo "done $KIND ${RUN:-} in $(( ($(date +%s) - t0) / 60 )) min"
