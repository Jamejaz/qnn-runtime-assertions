# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.99, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.906, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.975, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.734 | 0.914 | 0.982 | 0.997 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.580 | 0.806 | 0.957 | 0.995 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.838 | 0.952 | 0.990 | 0.998 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.552 | 0.703 | 0.911 | 0.985 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.510 | 0.543 | 0.597 | 0.833 | 0.927 | 0.968 |
| QAE++ full score [as designed: clean training set] | 0.525 | 0.552 | 0.589 | 0.612 | 0.615 | 0.651 |
| QAE++ fidelity only [as designed: clean training set] | 0.531 | 0.563 | 0.618 | 0.624 | 0.624 | 0.630 |
| QAE++ full score [poisoned training set] | 0.514 | 0.554 | 0.615 | 0.582 | 0.635 | 0.627 |
| QAE++ fidelity only [poisoned training set] | 0.526 | 0.564 | 0.618 | 0.621 | 0.634 | 0.634 |
| QAE++ full score [trusted set only] | 0.900 | 0.950 | 0.948 | 0.910 | 0.909 | 0.959 |
| QAE++ fidelity only [trusted set only] | 0.903 | 0.977 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.562 | 0.633 | 0.857 | 0.955 | 0.990 | 0.994 |
| QSentry-PCA (best d,K) | 0.574 | 0.607 | 0.791 | 0.937 | 0.981 | 0.998 |
| Spectral signature | 0.494 | 0.536 | 0.701 | 0.880 | 0.930 | 0.959 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.27 / 0.24 | 0.73 / 0.73 | 0.91 / 0.80 | 0.99 / 0.90 | 1.00 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.17 | 0.47 / 0.56 | 0.86 / 0.77 | 0.98 / 0.90 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.52 / 0.59 | 0.84 / 0.77 | 0.95 / 0.87 | 0.99 / 0.92 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.08 | 0.09 / 0.14 | 0.22 / 0.35 | 0.72 / 0.67 | 0.92 / 0.87 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.04 / 0.06 | 0.06 / 0.10 | 0.10 / 0.13 | 0.43 / 0.49 | 0.62 / 0.69 | 0.93 / 0.85 |
| QAE++ full score [as designed: clean training set] | 0.11 / 0.13 | 0.08 / 0.14 | 0.07 / 0.16 | 0.09 / 0.29 | 0.11 / 0.14 | 0.42 / 0.51 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.08 | 0.14 / 0.16 | 0.23 / 0.33 | 0.34 / 0.43 | 0.36 / 0.45 | 0.37 / 0.44 |
| QAE++ full score [poisoned training set] | 0.07 / 0.15 | 0.10 / 0.15 | 0.10 / 0.15 | 0.09 / 0.14 | 0.19 / 0.27 | 0.16 / 0.26 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.13 | 0.12 / 0.20 | 0.19 / 0.26 | 0.27 / 0.35 | 0.30 / 0.38 | 0.31 / 0.38 |
| QAE++ full score [trusted set only] | 0.74 / 0.73 | 0.82 / 0.79 | 0.62 / 0.69 | 0.23 / 0.21 | 0.26 / 0.22 | 0.69 / 0.72 |
| QAE++ fidelity only [trusted set only] | 0.81 / 0.79 | 0.92 / 0.88 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.27 | 0.11 / 0.33 | 0.47 / 0.56 | 0.85 / 0.81 | 0.95 / 0.91 | 0.99 / 0.95 |
| QSentry-PCA (best d,K) | 0.07 / 0.29 | 0.10 / 0.32 | 0.35 / 0.46 | 0.75 / 0.71 | 0.92 / 0.88 | 0.99 / 0.85 |
| Spectral signature | 0.05 / 0.20 | 0.06 / 0.24 | 0.25 / 0.40 | 0.65 / 0.63 | 0.83 / 0.69 | 0.91 / 0.73 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.800 ± 0.233 | 0.867 ± 0.171 | 0.982 ± 0.049 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.589 ± 0.075 | 0.849 ± 0.124 | 0.986 ± 0.022 | 0.998 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.762 ± 0.244 | 0.958 ± 0.062 | 0.994 ± 0.017 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.352 ± 0.061 | 0.484 ± 0.161 | 0.707 ± 0.150 | 0.867 ± 0.101 | 0.994 ± 0.010 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.614 ± 0.127 | 0.562 ± 0.136 | 0.533 ± 0.202 | 0.944 ± 0.082 | 0.945 ± 0.058 | 0.991 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.569 ± 0.208 | 0.479 ± 0.130 | 0.553 ± 0.198 | 0.506 ± 0.256 | 0.581 ± 0.200 | 0.542 ± 0.241 |
| QAE++ fidelity only [as designed: clean training set] | 0.526 ± 0.167 | 0.494 ± 0.161 | 0.541 ± 0.240 | 0.521 ± 0.238 | 0.541 ± 0.286 | 0.537 ± 0.284 |
| QAE++ full score [poisoned training set] | 0.528 ± 0.175 | 0.463 ± 0.172 | 0.567 ± 0.205 | 0.538 ± 0.227 | 0.632 ± 0.174 | 0.526 ± 0.228 |
| QAE++ fidelity only [poisoned training set] | 0.515 ± 0.124 | 0.493 ± 0.175 | 0.528 ± 0.233 | 0.571 ± 0.213 | 0.570 ± 0.253 | 0.546 ± 0.257 |
| QAE++ full score [trusted set only] | 0.855 ± 0.163 | 0.920 ± 0.021 | 0.959 ± 0.032 | 0.954 ± 0.038 | 0.922 ± 0.022 | 0.968 ± 0.021 |
| QAE++ fidelity only [trusted set only] | 0.856 ± 0.141 | 0.998 ± 0.003 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.614 ± 0.130 | 0.724 ± 0.076 | 0.678 ± 0.073 | 0.898 ± 0.076 | 0.982 ± 0.029 | 0.963 ± 0.102 |
| QSentry-PCA (best d,K) | 0.554 ± 0.205 | 0.561 ± 0.221 | 0.462 ± 0.234 | 0.875 ± 0.084 | 0.976 ± 0.032 | 0.958 ± 0.117 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | +55.58 | -0.000 | +0.045 |
| <Z5X6> | -24.33 | -0.000 | -0.058 |
| <X5Z6> | +14.01 | +0.000 | +0.043 |
| <Z0X1> | +12.26 | -0.000 | +0.155 |
| <X1Z2> | +5.42 | -0.000 | +0.136 |
| <Z6X7> | -4.96 | +0.000 | -0.019 |
| <Z3Z4> | +4.58 | +0.375 | +0.878 |
| <Z2Z3> | +4.57 | +0.374 | +0.875 |
| <Z4Z5> | +4.54 | +0.374 | +0.875 |
| <Z5Z6> | +4.35 | +0.369 | +0.862 |
| <Z1Z2> | +4.30 | +0.369 | +0.851 |
| <X3X4> | -4.25 | +0.843 | +0.196 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

