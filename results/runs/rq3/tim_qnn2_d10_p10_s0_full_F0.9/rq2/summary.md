# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.768, "acc_original": 0.997}, "6": {"acc_reconstruction": 0.49, "acc_original": 0.997}, "7": {"acc_reconstruction": 0.999, "acc_original": 0.997}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.857 | 0.950 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 | 0.821 | 0.963 | 0.998 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.840 | 0.978 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 | 0.579 | 0.649 | 0.921 | 0.998 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.493 | 0.537 | 0.552 | 0.739 | 0.925 | 0.965 |
| QAE++ full score [as designed: clean training set] | 0.590 | 0.679 | 0.847 | 0.839 | 0.901 | 0.945 |
| QAE++ fidelity only [as designed: clean training set] | 0.581 | 0.707 | 0.941 | 0.999 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.561 | 0.653 | 0.791 | 0.818 | 0.873 | 0.938 |
| QAE++ fidelity only [poisoned training set] | 0.565 | 0.667 | 0.890 | 0.994 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.691 | 0.875 | 0.901 | 0.853 | 0.887 | 0.990 |
| QAE++ fidelity only [trusted set only] | 0.703 | 0.921 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.545 | 0.593 | 0.670 | 0.911 | 0.992 | 1.000 |
| QSentry-PCA (best d,K) | 0.546 | 0.565 | 0.697 | 0.792 | 0.983 | 1.000 |
| Spectral signature | 0.498 | 0.471 | 0.505 | 0.686 | 0.830 | 0.880 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.51 / 0.58 | 0.83 / 0.75 | 1.00 / 0.87 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.18 | 0.50 / 0.56 | 0.88 / 0.76 | 0.99 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.52 / 0.57 | 0.93 / 0.84 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.11 / 0.21 | 0.17 / 0.26 | 0.72 / 0.73 | 1.00 / 0.93 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.13 | 0.06 / 0.09 | 0.08 / 0.12 | 0.27 / 0.32 | 0.61 / 0.64 | 0.82 / 0.79 |
| QAE++ full score [as designed: clean training set] | 0.21 / 0.29 | 0.06 / 0.16 | 0.07 / 0.15 | 0.10 / 0.17 | 0.18 / 0.28 | 0.31 / 0.42 |
| QAE++ fidelity only [as designed: clean training set] | 0.21 / 0.28 | 0.39 / 0.52 | 0.81 / 0.81 | 0.99 / 0.89 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.17 / 0.24 | 0.08 / 0.07 | 0.06 / 0.16 | 0.07 / 0.17 | 0.16 / 0.23 | 0.33 / 0.42 |
| QAE++ fidelity only [poisoned training set] | 0.17 / 0.24 | 0.36 / 0.46 | 0.63 / 0.68 | 0.97 / 0.84 | 1.00 / 0.87 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.43 / 0.49 | 0.45 / 0.65 | 0.03 / 0.41 | 0.04 / 0.08 | 0.03 / 0.04 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.44 / 0.56 | 0.86 / 0.85 | 1.00 / 0.96 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.28 | 0.05 / 0.31 | 0.14 / 0.35 | 0.59 / 0.64 | 0.96 / 0.91 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.08 / 0.27 | 0.05 / 0.30 | 0.16 / 0.36 | 0.21 / 0.44 | 0.92 / 0.87 | 1.00 / 0.84 |
| Spectral signature | 0.06 / 0.19 | 0.03 / 0.17 | 0.05 / 0.22 | 0.23 / 0.37 | 0.50 / 0.55 | 0.80 / 0.65 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.875 ± 0.097 | 0.927 ± 0.111 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.517 ± 0.181 | 0.888 ± 0.102 | 0.954 ± 0.106 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.855 ± 0.124 | 0.965 ± 0.053 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.507 ± 0.117 | 0.602 ± 0.187 | 0.716 ± 0.096 | 0.937 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.533 ± 0.170 | 0.586 ± 0.166 | 0.565 ± 0.151 | 0.755 ± 0.093 | 0.931 ± 0.063 | 0.980 ± 0.007 |
| QAE++ full score [as designed: clean training set] | 0.573 ± 0.102 | 0.621 ± 0.161 | 0.764 ± 0.105 | 0.843 ± 0.054 | 0.919 ± 0.026 | 0.941 ± 0.028 |
| QAE++ fidelity only [as designed: clean training set] | 0.555 ± 0.068 | 0.702 ± 0.186 | 0.883 ± 0.117 | 0.990 ± 0.018 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.598 ± 0.151 | 0.689 ± 0.240 | 0.764 ± 0.111 | 0.822 ± 0.048 | 0.896 ± 0.027 | 0.945 ± 0.025 |
| QAE++ fidelity only [poisoned training set] | 0.555 ± 0.068 | 0.712 ± 0.186 | 0.864 ± 0.171 | 0.990 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.661 ± 0.094 | 0.854 ± 0.085 | 0.896 ± 0.016 | 0.812 ± 0.005 | 0.867 ± 0.015 | 0.992 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.655 ± 0.112 | 0.875 ± 0.055 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.660 ± 0.073 | 0.669 ± 0.105 | 0.702 ± 0.180 | 0.713 ± 0.152 | 0.829 ± 0.092 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.697 ± 0.072 | 0.677 ± 0.102 | 0.635 ± 0.171 | 0.676 ± 0.214 | 0.847 ± 0.037 | 0.858 ± 0.029 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z2Y3> | -66.19 | +0.000 | -0.022 |
| <Z6Y7> | +30.43 | +0.000 | +0.023 |
| <X6Z7> | +30.00 | -0.000 | +0.168 |
| <Z6X7> | -28.27 | +0.000 | -0.090 |
| <Y7Z0> | +24.88 | +0.000 | +0.024 |
| <Z7X0> | +22.32 | +0.000 | +0.152 |
| <Y6Z7> | +18.75 | +0.000 | +0.012 |
| <Z2X3> | -17.50 | -0.000 | -0.115 |
| <Z3X4> | -16.94 | -0.000 | -0.039 |
| <Z7Y0> | -16.71 | +0.000 | -0.011 |
| <Z4Y5> | +12.94 | +0.000 | +0.052 |
| <Z3Y4> | -12.27 | +0.000 | -0.004 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

