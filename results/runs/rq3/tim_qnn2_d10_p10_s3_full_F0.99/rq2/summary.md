# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.982, "acc_original": 0.988}, "6": {"acc_reconstruction": 0.895, "acc_original": 0.988}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.988}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.748 | 0.915 | 0.978 | 0.998 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.585 | 0.817 | 0.963 | 0.996 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.851 | 0.946 | 0.991 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.553 | 0.551 | 0.673 | 0.914 | 0.979 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.502 | 0.514 | 0.513 | 0.717 | 0.892 | 0.968 |
| QAE++ full score [as designed: clean training set] | 0.534 | 0.559 | 0.612 | 0.585 | 0.569 | 0.537 |
| QAE++ fidelity only [as designed: clean training set] | 0.531 | 0.565 | 0.623 | 0.625 | 0.630 | 0.634 |
| QAE++ full score [poisoned training set] | 0.507 | 0.516 | 0.512 | 0.505 | 0.489 | 0.430 |
| QAE++ fidelity only [poisoned training set] | 0.508 | 0.509 | 0.542 | 0.548 | 0.545 | 0.547 |
| QAE++ full score [trusted set only] | 0.896 | 0.953 | 0.943 | 0.904 | 0.908 | 0.933 |
| QAE++ fidelity only [trusted set only] | 0.903 | 0.977 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.531 | 0.582 | 0.688 | 0.889 | 0.977 | 1.000 |
| QSentry-PCA (best d,K) | 0.526 | 0.440 | 0.637 | 0.852 | 0.962 | 1.000 |
| Spectral signature | 0.447 | 0.480 | 0.532 | 0.787 | 0.917 | 0.972 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.31 / 0.27 | 0.73 / 0.73 | 0.91 / 0.80 | 0.99 / 0.91 | 1.00 / 0.92 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.20 | 0.49 / 0.56 | 0.88 / 0.78 | 0.98 / 0.90 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.54 / 0.60 | 0.82 / 0.76 | 0.95 / 0.87 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.07 / 0.13 | 0.16 / 0.30 | 0.72 / 0.69 | 0.92 / 0.86 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.09 | 0.04 / 0.01 | 0.08 / 0.16 | 0.20 / 0.17 | 0.52 / 0.58 | 0.70 / 0.72 |
| QAE++ full score [as designed: clean training set] | 0.09 / 0.11 | 0.09 / 0.15 | 0.09 / 0.07 | 0.08 / 0.12 | 0.10 / 0.13 | 0.02 / 0.03 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.08 | 0.14 / 0.17 | 0.23 / 0.33 | 0.33 / 0.41 | 0.35 / 0.45 | 0.37 / 0.44 |
| QAE++ full score [poisoned training set] | 0.08 / 0.10 | 0.09 / 0.17 | 0.05 / 0.07 | 0.05 / 0.10 | 0.08 / 0.08 | 0.07 / 0.05 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.07 | 0.09 / 0.11 | 0.11 / 0.16 | 0.16 / 0.24 | 0.19 / 0.27 | 0.20 / 0.28 |
| QAE++ full score [trusted set only] | 0.72 / 0.72 | 0.84 / 0.80 | 0.51 / 0.67 | 0.14 / 0.46 | 0.14 / 0.41 | 0.31 / 0.42 |
| QAE++ fidelity only [trusted set only] | 0.81 / 0.79 | 0.92 / 0.88 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.27 | 0.08 / 0.30 | 0.12 / 0.37 | 0.55 / 0.60 | 0.90 / 0.90 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.07 / 0.27 | 0.03 / 0.21 | 0.08 / 0.34 | 0.45 / 0.55 | 0.85 / 0.85 | 1.00 / 0.84 |
| Spectral signature | 0.05 / 0.16 | 0.04 / 0.18 | 0.07 / 0.22 | 0.41 / 0.50 | 0.79 / 0.67 | 0.92 / 0.74 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.788 ± 0.133 | 0.823 ± 0.217 | 0.990 ± 0.018 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.603 ± 0.145 | 0.801 ± 0.089 | 0.974 ± 0.060 | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.747 ± 0.215 | 0.943 ± 0.060 | 0.997 ± 0.008 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.412 ± 0.112 | 0.523 ± 0.206 | 0.727 ± 0.137 | 0.871 ± 0.110 | 0.998 ± 0.003 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.515 ± 0.170 | 0.525 ± 0.086 | 0.524 ± 0.055 | 0.814 ± 0.109 | 0.886 ± 0.022 | 0.992 ± 0.005 |
| QAE++ full score [as designed: clean training set] | 0.616 ± 0.171 | 0.537 ± 0.257 | 0.557 ± 0.211 | 0.529 ± 0.213 | 0.530 ± 0.284 | 0.453 ± 0.291 |
| QAE++ fidelity only [as designed: clean training set] | 0.526 ± 0.167 | 0.494 ± 0.161 | 0.545 ± 0.244 | 0.525 ± 0.263 | 0.523 ± 0.293 | 0.544 ± 0.283 |
| QAE++ full score [poisoned training set] | 0.486 ± 0.128 | 0.446 ± 0.191 | 0.416 ± 0.139 | 0.498 ± 0.219 | 0.487 ± 0.255 | 0.361 ± 0.278 |
| QAE++ fidelity only [poisoned training set] | 0.477 ± 0.149 | 0.466 ± 0.177 | 0.443 ± 0.203 | 0.489 ± 0.250 | 0.442 ± 0.224 | 0.452 ± 0.246 |
| QAE++ full score [trusted set only] | 0.871 ± 0.164 | 0.982 ± 0.008 | 0.961 ± 0.018 | 0.918 ± 0.042 | 0.930 ± 0.018 | 0.940 ± 0.018 |
| QAE++ fidelity only [trusted set only] | 0.856 ± 0.141 | 0.998 ± 0.003 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.672 ± 0.084 | 0.685 ± 0.077 | 0.651 ± 0.092 | 0.807 ± 0.112 | 0.873 ± 0.087 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.654 ± 0.142 | 0.612 ± 0.190 | 0.661 ± 0.038 | 0.727 ± 0.187 | 0.851 ± 0.104 | 0.806 ± 0.067 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X4Z5> | -44.10 | +0.000 | -0.036 |
| <Z3X4> | -31.44 | -0.000 | -0.037 |
| <Z5Y6> | -17.95 | +0.000 | -0.000 |
| <Z0Y1> | +16.73 | +0.000 | +0.001 |
| <Z5X6> | -15.98 | -0.000 | -0.038 |
| <Z2X3> | -11.07 | -0.000 | -0.044 |
| <Z0X1> | +9.58 | -0.000 | +0.140 |
| <X5Z6> | +8.31 | +0.000 | +0.023 |
| <Y5Z6> | -8.18 | +0.000 | -0.001 |
| <Z2Y3> | -7.87 | +0.000 | -0.002 |
| <Z3Y4> | -7.57 | +0.000 | -0.000 |
| <Y4Z5> | -7.24 | +0.000 | -0.000 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

