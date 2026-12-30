# Run manifest

`manifest/run_manifest.csv` has one row per run (185 rows: 100 main, 65 generality, 20 attacker runs; 37 settings x 5 seeds).

| Column | Meaning |
|---|---|
| run_id | run folder, relative to `results/` |
| role | `main` (20 settings: published, complex and real triggers at each fidelity bound, MNIST and Ising), `generality` (13 exploratory MNIST settings) or `attacker who keeps a property` (4 Ising settings) |
| setting | dataset, circuit, poisoning and trigger, as named in the article's tables |
| dataset, architecture, readout | MNIST or Ising (`tim`); circuit family and depth; readout normalisation |
| poisoning_rate, poisoning | share of training states replaced; dirty-label or clean-label |
| lambda_distill, lambda_freq | QS-UAP loss weights (the loss ablations set one to 0) |
| trigger_family, fidelity_target | published, complex (all gates), real (RY and CZ), parity-preserving (`yz`), mirror-symmetric (`yzm`) or support-trained (`yzms`); fidelity bound F* (empty for the published trigger) |
| seed, target_class | training seed (0-4); attack target class (0 in every run: MNIST digit 0, Ising paramagnetic) |
| measured_fidelity_* | mean and 5%/95% quantiles of the trigger fidelity on test inputs |
| heldout_pairs, heldout_sources, heldout_fidelity_mean | size, kind and mean fidelity of the held-out pairs (1,000 MNIST, 500 Ising; the article uses the 489 Ising pairs whose clean state has definite parity) |
| step0_valid_exact, step0_valid_4096_shots | valid backdoor (attack success at least 0.90, drop in clean accuracy at most 0.05) with exact readout and with 4,096-shot readout (main and attacker runs) |
| qae_latent_k, qae_rescored_after_k_reselection | QAE++ latent size selected on disjoint clean states; whether the run was rescored after the re-selection (5 Ising runs) |
| generator_identical_to | earlier runs whose saved trigger generator is byte-identical (the 1%, 5% and clean-label runs reuse the generator of the matching main run, trained before poisoning) |
| model_files_sha256 | SHA-256 of `clean.pt`, `victim.pt` and `generator.pt` (the files themselves are in `weights/models_and_triggers.tar.gz`) |
| postprocessing_files | reanalysis outputs present in the run's `rq2/` folder; all reuse the saved models |
| results_json_sha256, result_path | checksum of the run's `results.json`; its location in this package |
