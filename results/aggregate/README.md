# Aggregated analysis files

The table and figure scripts read these files. They were computed from the per-run files in `results/runs/`. The subfolder
names record the order in which the analyses were added during the study.

| Path | Contents |
|---|---|
| `draft60/` | **the values of the article**, written by `experiments.article_inputs` (Ising: the 489 held-out pairs of definite parity): AUCs of every run, test and budget (`heldout_p2_long.csv`, `heldout_summary.*`), copies needed, reference points and operating points (`journal3_numbers.json`), the subspace checks (`property_checks_*`, `ising_subspace_runs.csv`), the attackers (`attackers_*`, `finite_shot_yzm*.json`), every Ising test on 489 and on all 500 pairs (`ising_population.csv`), the fidelity of triggered states with the nearest clean training state (`nearest_clean.json`), and the choice of the support penalty (`pilot/`, `early_pilots/`) |
| `revision/` | the held-out values on all 500 Ising pairs (`heldout_p2_long.csv`, `heldout_summary.*`), attack details, the run manifest of the 165 main and generality runs, the dose-response figure data and seed-level P2 values |
| `draft33_orig/` | the detection table rows of the earlier training-pair analysis |
| `round2/` | attack validity with 1,024 and 4,096 shots, the exact sign structure of the held-out pairs, the QAE++ latent-size overlap |
| `round3/` | the QAE++ latent size re-selected on disjoint clean data and its effect, the generality runs on held-out pairs, one long table of all detection results |
| `draft5/` | the parity check (all 500 Ising pairs) and the blank-pixel check (MNIST), capture ratios, the Ising parity defects, a check of the parity-preserving gates without training, and the dose-response gates, onset and threshold sensitivity |
| `draft51/` | the parity populations of the Ising sets, the parity check on both sets of pairs and the held-out Ising sources with their parity group |
| `draft52/` | the code-level check of the dose-response baseline (archived records and one replay) |
| `draft53/` | the parity-preserving attacker: per-setting summary, per-run table and finite-shot validity |
| `closure41/` | the check of the dose-response batch sampling (three replays, 20,000 simulated batches per ratio) |
| `splits/` | the exact evaluation splits as index files (`tools/export_splits.py`) |
| `repo_root/` | per-run results of `review_extras.py` in one table, the table rows of the first analysis, and the list of runs rescored after the QAE++ latent-size re-selection |
| `revision_audit.json` | exact two-state counterexamples, clean-state structure, absolute accuracies and the provenance of the held-out pairs (`experiments.revision_audit`) |
| `global_x_check.json` | the sign test with every copy measured in the global X basis |
| `audit_numbers.json` | reference points and sign structure of the training-pair analysis |
