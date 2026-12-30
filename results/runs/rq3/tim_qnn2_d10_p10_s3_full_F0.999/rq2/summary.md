# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.976, "acc_original": 0.991}, "6": {"acc_reconstruction": 0.613, "acc_original": 0.991}, "7": {"acc_reconstruction": 0.905, "acc_original": 0.991}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.737 | 0.904 | 0.977 | 0.997 | 0.999 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.579 | 0.809 | 0.961 | 0.993 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.841 | 0.947 | 0.987 | 0.997 | 0.999 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.548 | 0.603 | 0.712 | 0.931 | 0.984 | 1.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.519 | 0.585 | 0.723 | 0.937 | 0.988 | 0.998 |
| QAE++ full score [as designed: clean training set] | 0.510 | 0.517 | 0.530 | 0.523 | 0.494 | 0.452 |
| QAE++ fidelity only [as designed: clean training set] | 0.513 | 0.522 | 0.543 | 0.528 | 0.531 | 0.528 |
| QAE++ full score [poisoned training set] | 0.552 | 0.577 | 0.627 | 0.623 | 0.658 | 0.716 |
| QAE++ fidelity only [poisoned training set] | 0.552 | 0.583 | 0.641 | 0.644 | 0.640 | 0.643 |
| QAE++ full score [trusted set only] | 0.897 | 0.960 | 0.964 | 0.937 | 0.908 | 0.974 |
| QAE++ fidelity only [trusted set only] | 0.897 | 0.974 | 0.995 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.594 | 0.647 | 0.910 | 0.982 | 0.996 | 1.000 |
| QSentry-PCA (best d,K) | 0.514 | 0.746 | 0.902 | 0.984 | 0.996 | 1.000 |
| Spectral signature | 0.491 | 0.580 | 0.796 | 0.935 | 0.970 | 0.985 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.29 / 0.26 | 0.72 / 0.73 | 0.90 / 0.80 | 0.98 / 0.90 | 1.00 / 0.92 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.15 / 0.20 | 0.46 / 0.55 | 0.85 / 0.77 | 0.97 / 0.89 | 0.99 / 0.85 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.53 / 0.60 | 0.82 / 0.76 | 0.94 / 0.87 | 0.98 / 0.92 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.15 | 0.11 / 0.17 | 0.24 / 0.34 | 0.76 / 0.68 | 0.93 / 0.86 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.08 / 0.17 | 0.24 / 0.33 | 0.74 / 0.75 | 0.94 / 0.81 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.08 | 0.10 / 0.12 | 0.04 / 0.06 | 0.06 / 0.11 | 0.06 / 0.14 | 0.02 / 0.03 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.07 | 0.11 / 0.12 | 0.18 / 0.27 | 0.26 / 0.35 | 0.30 / 0.40 | 0.31 / 0.38 |
| QAE++ full score [poisoned training set] | 0.09 / 0.12 | 0.14 / 0.14 | 0.18 / 0.07 | 0.06 / 0.43 | 0.43 / 0.44 | 0.51 / 0.56 |
| QAE++ fidelity only [poisoned training set] | 0.10 / 0.11 | 0.17 / 0.25 | 0.30 / 0.39 | 0.41 / 0.49 | 0.45 / 0.52 | 0.46 / 0.51 |
| QAE++ full score [trusted set only] | 0.77 / 0.76 | 0.90 / 0.81 | 0.82 / 0.62 | 0.50 / 0.57 | 0.23 / 0.59 | 0.82 / 0.80 |
| QAE++ fidelity only [trusted set only] | 0.80 / 0.78 | 0.91 / 0.87 | 0.98 / 0.87 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.07 / 0.32 | 0.13 / 0.34 | 0.62 / 0.65 | 0.92 / 0.89 | 0.98 / 0.95 | 1.00 / 0.96 |
| QSentry-PCA (best d,K) | 0.05 / 0.27 | 0.17 / 0.43 | 0.60 / 0.60 | 0.92 / 0.89 | 0.99 / 0.95 | 1.00 / 0.99 |
| Spectral signature | 0.04 / 0.20 | 0.12 / 0.26 | 0.43 / 0.51 | 0.81 / 0.69 | 0.91 / 0.73 | 0.96 / 0.77 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.817 ± 0.110 | 0.858 ± 0.166 | 0.990 ± 0.018 | 0.998 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.604 ± 0.152 | 0.849 ± 0.070 | 0.966 ± 0.061 | 0.991 ± 0.020 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.798 ± 0.249 | 0.954 ± 0.064 | 0.995 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.433 ± 0.075 | 0.494 ± 0.188 | 0.721 ± 0.174 | 0.911 ± 0.123 | 0.992 ± 0.015 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.431 ± 0.122 | 0.576 ± 0.194 | 0.691 ± 0.151 | 0.965 ± 0.048 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.494 ± 0.155 | 0.442 ± 0.192 | 0.459 ± 0.217 | 0.528 ± 0.143 | 0.435 ± 0.294 | 0.378 ± 0.296 |
| QAE++ fidelity only [as designed: clean training set] | 0.506 ± 0.126 | 0.436 ± 0.210 | 0.455 ± 0.245 | 0.491 ± 0.299 | 0.444 ± 0.289 | 0.441 ± 0.302 |
| QAE++ full score [poisoned training set] | 0.583 ± 0.221 | 0.478 ± 0.159 | 0.529 ± 0.263 | 0.578 ± 0.203 | 0.562 ± 0.283 | 0.666 ± 0.199 |
| QAE++ fidelity only [poisoned training set] | 0.542 ± 0.167 | 0.488 ± 0.151 | 0.565 ± 0.271 | 0.556 ± 0.299 | 0.569 ± 0.294 | 0.567 ± 0.297 |
| QAE++ full score [trusted set only] | 0.864 ± 0.176 | 0.975 ± 0.012 | 0.970 ± 0.012 | 0.968 ± 0.022 | 0.900 ± 0.074 | 0.981 ± 0.021 |
| QAE++ fidelity only [trusted set only] | 0.856 ± 0.141 | 0.995 ± 0.008 | 1.000 ± 0.001 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.653 ± 0.135 | 0.644 ± 0.167 | 0.904 ± 0.043 | 0.983 ± 0.030 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.697 ± 0.084 | 0.603 ± 0.168 | 0.882 ± 0.159 | 0.987 ± 0.036 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X4Z5> | -17.77 | +0.000 | -0.011 |
| <Z3X4> | -16.40 | -0.000 | -0.012 |
| <Z0Y1> | +14.54 | +0.000 | +0.000 |
| <Z5X6> | -11.75 | -0.000 | -0.012 |
| <Z2X3> | -10.24 | -0.000 | -0.014 |
| <Z0X1> | +9.43 | -0.000 | +0.045 |
| <Y4Z5> | -8.58 | +0.000 | -0.000 |
| <Z3Y4> | -7.17 | +0.000 | -0.000 |
| <Z2Y3> | -7.15 | +0.000 | -0.000 |
| <X5Z6> | +6.03 | +0.000 | +0.006 |
| <X2Z3> | +5.70 | -0.000 | +0.023 |
| <Z5Y6> | -5.57 | +0.000 | -0.000 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

