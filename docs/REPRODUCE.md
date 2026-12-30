# Reproducing the article

All commands are run from the package root unless stated otherwise. Python 3.12 or 3.13 with the packages in
`environment/requirements.txt` (numpy, scipy, torch, pennylane, scikit-learn, pandas, matplotlib). The versions used for
the reanalyses are in `environment/analysis_environment.txt`; the training runs on LUMI used Python 3.12.16 and
torch 2.15.0 (CPU).

## 1. Analysis reproduction (no model weights)

```bash
python tables/compute_values.py          # tables/values.txt: every table row and reported value
python tables/tables_to_csv.py           # tables/*.csv
python figures/make_figures.py figures/  # Figs. 2-5 and S2-S4 as PDF
```

`compute_values.py` reads only files under `results/`. It asserts, among other things, that the 100 main, 65 sensitivity
and 20 attacker runs are all present, that every Ising value comes from a scoring that reproduces the archived one on
all 500 pairs, and that the main claims of the article hold. Figs. 1 and S1 are diagrams.

The summary files that `compute_values.py` reads (`results/aggregate/draft60/`) can be recomputed from the per-run files, also
without model weights (from `results/`, with `data/` linked as in step 2):

```bash
cd results
cp aggregate/draft60/heldout_structure.json /tmp/d60/          # exact sign structure (written with the models, step 2)
PYTHONPATH=../src python -m experiments.article_inputs --manifest ../manifest/run_manifest.csv --out /tmp/d60 \
    --shots aggregate/round2/finite_shot.json aggregate/draft53/finite_shot_yz.json aggregate/draft60/finite_shot_yzm.json aggregate/draft60/finite_shot_yzms.json
PYTHONPATH=../src python -m experiments.property_checks_report --manifest ../manifest/run_manifest.csv --out /tmp/d5
PYTHONPATH=../src python -m experiments.dose_response_gates --out /tmp/d5          # needs torch for the thresholds
PYTHONPATH=../src python -m experiments.ising_parity_defects --data data/tim_n8_5000_1000_s0.npz --out /tmp/d5
```

The parity populations (`results/aggregate/draft51/`) need the saved trigger generators (step 2):

```bash
PYTHONPATH=../src python -m experiments.parity_population --manifest ../manifest/run_manifest.csv \
    --data ../data/tim_n8_5000_1000_s0.npz --out /tmp/d51
```

## 2. Saved-model evaluation (needs the weights archive)

The weights of the clean models, trigger generators, backdoored victims and QAE++ autoencoders are in
`weights/models_and_triggers.tar.gz`. With the archive and MNIST in place:

```bash
tar -xzf weights/models_and_triggers.tar.gz -C results/       # restores results/runs/**/{clean,victim,generator,qae_*}.pt
# MNIST: see data/README.md; files go to data/mnist/ (checksums there)
cd results && ln -s ../data data                      # the run code reads data/ relative to the working folder
PYTHONPATH=../src python -m experiments.finite_shot_validity \
    --run runs/rq1/qnn1_d10_p10_s0 runs/rq1/tim_qnn2_d10_p10_s0 --out /tmp/fs.json
```

The output must equal the corresponding entries of `results/aggregate/round2/finite_shot.json` (exact and 1,024- and
4,096-shot readout).

The subspace checks of a run (parity on Ising, blank pixels on MNIST, with the readout-error variants and the label
rule) are recomputed from its saved trigger generator and victim:

```bash
PYTHONPATH=../src python -m experiments.property_checks --run runs/rq1/qnn1_d10_p10_s0   # writes RUN/rq2/property_checks.json
PYTHONPATH=../src python -m experiments.property_capture --manifest ../manifest/run_manifest.csv --out /tmp/capture.csv
```

The mirror and learned-support checks, and the parity check on both sets of pairs:

```bash
PYTHONPATH=../src python -m experiments.ising_subspace_checks --keep aggregate/draft51/ising_p2_sources_parity.csv \
    --run runs/rq3/tim_qnn2_d10_p10_s0_yzm_F0.99                                         # writes RUN/rq2/subspace_checks.json
```

These commands overwrite the run's archived files; keep a copy to compare with. `property_capture` computes the
capture ratio p/(1-F) for the 100 main runs (Proposition 1 of the article).

The dose-response batch sampling can be checked in the same set-up:

```bash
PYTHONPATH=../src python ../tools/dose_response_sampling_audit.py --replay runs/rq1/qnn1_d10_p10_s0 --out /tmp/dr.json
```

It prints, per mixing ratio, how many inputs each batch draws from each class pool and whether that draw is with
replacement, and replays the archived test of the run; `results/aggregate/closure41/dose_response_sampling_audit.json`
holds the full audit (three replays and 20,000 simulated batches per ratio).

## Evaluation splits

`results/aggregate/splits/` holds every evaluation split as an index file (indices into the test set as
`experiments.task.load_task` returns it): the trusted pool poolA and its fit, calibration and deployment parts, the
trusted target-class pool, the MNIST sources of the held-out pairs, the transverse-field values `g` of the fresh Ising sources, the
QAE++ latent-size validation sets, and the dose-response pools Dc and Du. `splits_record.json` gives each file's size,
seed and checksum. `tools/export_splits.py` recomputes them from the seeds in the source code and checks them against
the archived runs.

## Environments

`environment/lock_analysis_shell.txt` (pip freeze; Python, numpy, scipy, pandas, matplotlib) was used for step 1;
`environment/lock_model_evaluation.txt` (adds torch 2.16.0 CPU, PennyLane 0.45.1, scikit-learn 1.9.1) for step 2 and
the reanalyses of saved models. The training runs recorded Python 3.12.16, torch 2.15.0+cpu, numpy 2.5.5, scipy 1.18.1,
scikit-learn 1.9.1 and PennyLane 0.45.1 (145 runs; the other 20 have no record).


**Thread count.** Floating-point linear algebra in the evaluation (for example the eigensolver that generates the 500
fresh Ising sources) depends in the last bits on the number of BLAS threads. On the release check, the archived subspace
check of a main Ising run was reproduced byte for byte with the machine's default (2 threads), and that of a
parity-preserving run only with one thread (`OMP_NUM_THREADS=1`, which `experiments.m1_yz` sets for its runs). With the
other setting, one source close to the 10^-6 parity threshold changed class (11 against 12 sources without definite
parity), and the AUCs of the main run changed by at most 2 x 10^-5, far below the three decimals reported.

## 3. Retraining and rescoring (hours per run)

Each run of the main study was produced by `scripts/lumi/run_one.sh` (LUMI, one CPU task per run; set your own project
in `LUMI_PROJECT`). Per run, from a working folder that contains `data/` and `runs/`:

```bash
PYTHONPATH=src python -m experiments.rq1_qsuap --arch qnn1 --depth 10 --seed S [--fidelity F --trigger full|real --clean-from RUN0]
PYTHONPATH=src python -m experiments.rq2_shadow_detect --run RUN
PYTHONPATH=src python -m experiments.rq2_controls --run RUN
PYTHONPATH=src python -m experiments.rq1_control --run RUN --seed 1   # and --seed 2, 3: independent clean models
PYTHONPATH=src python -m experiments.realness_null --run RUN
```

The arguments of every run are in `configs/runs/` (Ising runs: `--data tim --arch qnn2`). The later analyses reuse the
saved models and are run per run or over the run folder:

```bash
python -m experiments.dose_response_run --run RUN            # model-level test and contamination sweep
python -m experiments.controls_baselines --run RUN
python -m experiments.review_extras --run RUN
python -m experiments.qae_k_reselect --runs runs --out FILE  # QAE++ latent size on disjoint clean states
python -m experiments.qae_select --reselect FILE
python -m experiments.heldout_p2 --run RUN [RUN ...]         # every per-input test on the held-out pairs
python -m experiments.ising_rescore --keep KEEP.csv --run RUN [RUN ...]            # Ising: the same on the 489 pairs of definite parity
python -m experiments.ising_rescore --deploy --keep KEEP.csv --run RUN [RUN ...]   # Ising: deployment check on that set
python -m experiments.ising_subspace_checks --keep KEEP.csv --run RUN [RUN ...]    # Ising: parity, mirror and learned support
python -m experiments.heldout_deploy --run RUN [RUN ...]     # deployment check
python -m experiments.global_x_sign RUN [RUN ...]            # X-basis sign test
python -m experiments.finite_shot_validity --run RUN [RUN ...] --out FILE.json
python -m experiments.noise_realness --out runs/noise_realness.json   # then --report > runs/noise_realness.md
python -m experiments.noise_readout --out runs/noise_readout.json     # then --report > runs/noise_readout.md
python -m experiments.generality_heldout --runs runs --out DIR
python -m experiments.heldout_summary --out DIR
python -m experiments.journal_draft3 --primary heldout --tables runs/final_tables --runs runs --out DIR
python -m experiments.property_checks --run RUN [RUN ...]    # subspace checks
python -m experiments.property_checks_report --manifest MANIFEST.csv --out DIR
python -m experiments.property_capture --manifest MANIFEST.csv --out DIR/property_capture.csv
python -m experiments.dose_response_gates --out DIR
python -m experiments.ising_parity_defects --out DIR
python -m experiments.parity_population --manifest MANIFEST.csv --out DIR   # parity populations; writes KEEP.csv
python -m experiments.article_inputs --manifest MANIFEST.csv --out DIR --shots FILES   # every summary that compute_values.py reads
```

A rerun follows the same procedure and seeds; floating-point and thread-count differences mean that retrained weights,
and the numbers computed from them, are not expected to match the archived ones bit for bit. The article's numbers come
from the archived runs.

## Run counts

20 main and 13 sensitivity settings with 5 seeds each (165 runs), and 4 settings of the attackers who keep the checked
properties (20 runs). The attacker runs reuse the clean models of the main runs:

```bash
python -m experiments.m1_yz --seeds 0 1 2 3 4 --fstar 0.9 0.99 --workers 2 --out DIR      # parity-preserving
python -m experiments.informed_attackers --trigger yzm --keep KEEP.csv --out DIR          # mirror-symmetric, F* = 0.99
python -m experiments.support_penalty_pilot --lam-s 100 30 10 --out DIR/pilot             # weight of the support term, seed 0
python -m experiments.informed_attackers --trigger yzms --lam-s 100 --keep KEEP.csv --out DIR   # support-trained, F* = 0.99
python -m experiments.ising_subspace_checks --keep KEEP.csv --extras --run RUN [RUN ...]   # settings of the learned support (Table S13)
python -m experiments.nearest_clean_state --keep KEEP.csv --out DIR/nearest_clean.json --run RUN [RUN ...]
```

One attacker run takes about 15 min on one CPU core, scoring included. `manifest/run_manifest.csv` lists each run with
its setting, seed, target class, fidelity bound and measured fidelity, backdoor validity under exact and 4,096-shot
readout, QAE++ latent size, reused generators, machine, the SHA-256 of its model files and of its `results.json`, and the
post-processing files it carries. `docs/RUN_MANIFEST.md` explains the columns.

## Resource use (measured)

All runs use exact state-vector simulation on CPUs; no GPU is needed. Measured values, from the job records:

| Work | Hardware | Measured |
|---|---|---|
| One training run (clean model, trigger generator, victim) plus its RQ2 analyses, first LUMI batch (25 runs) | LUMI-C, 8 cores per task | attack about 42 min and analyses about 30 min per task on average; 46-101 min per run; peak memory 2.45-2.79 GiB |
| Final LUMI batch (166 tasks: re-scoring, Ising F* runs, sensitivity runs) | LUMI-C, 2 cores and 3,900 MB per task | 326 core-hours in total; peak memory 2.92 GiB |
| Re-scoring one MNIST run, single thread | 2-core cloud machine | trusted-set and output tests about 204 s; dose-response test with the pi sweep about 340 s; peak memory 2.53 GB |
| Subspace checks of one run (`property_checks`) | 2-core cloud machine, one thread | about 15-35 s (3 runs in 42 s; 153 runs in about 1.5 h) |
| Parity population and sensitivity, 55 Ising runs (`parity_population`) | 2-core cloud machine | about 2 min |
| One Ising run on 489 pairs with every per-input test (`ising_rescore`), two processes sharing one core with other jobs | 2-core cloud machine | about 2-5 min |
| Analysis reproduction (step 1: `compute_values.py` about 2 s, `make_figures.py` about 9 s, tables) | 2-core cloud machine | peak memory about 0.3 GB |

A second CPU thread does not speed up QNN or QS-UAP training (measured 0.99-1.02x) but speeds up shadow sampling
(1.62x). Retraining all 165 main and sensitivity runs from scratch therefore costs on the order of several hundred core-hours.
