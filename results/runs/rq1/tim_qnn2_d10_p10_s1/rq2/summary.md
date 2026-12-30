# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 6 (check: {"5": {"acc_reconstruction": 0.977, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.998, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.993, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.819 | 0.980 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.584 | 0.789 | 0.960 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.900 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.528 | 0.579 | 0.732 | 0.966 | 1.000 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 | 0.571 | 0.780 | 0.947 | 0.996 | 0.992 |
| QAE++ full score [as designed: clean training set] | 0.946 | 0.958 | 0.931 | 0.940 | 0.966 | 0.976 |
| QAE++ fidelity only [as designed: clean training set] | 0.979 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.960 | 0.959 | 0.963 | 0.980 | 0.993 | 1.000 |
| QAE++ fidelity only [poisoned training set] | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.969 | 0.964 | 0.967 | 0.991 | 1.000 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.621 | 0.704 | 0.940 | 0.997 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) | 0.464 | 0.691 | 0.933 | 0.996 | 1.000 | 1.000 |
| Spectral signature | 0.490 | 0.523 | 0.812 | 0.940 | 0.980 | 1.000 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.41 / 0.51 | 0.91 / 0.77 | 1.00 / 0.81 | 1.00 / 0.92 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.23 | 0.43 / 0.52 | 0.85 / 0.80 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.66 / 0.69 | 0.98 / 0.84 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.10 | 0.08 / 0.09 | 0.24 / 0.31 | 0.85 / 0.78 | 1.00 / 0.89 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.15 | 0.12 / 0.21 | 0.29 / 0.38 | 0.74 / 0.74 | 0.99 / 0.87 | 1.00 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.77 / 0.76 | 0.81 / 0.75 | 0.18 / 0.20 | 0.25 / 0.33 | 1.00 / 0.39 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.92 / 0.90 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.82 / 0.68 | 0.78 / 0.17 | 0.78 / 0.81 | 1.00 / 0.89 | 1.00 / 0.86 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.94 / 0.93 | 1.00 / 0.95 | 1.00 / 0.86 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.93 / 0.82 | 0.82 / 0.79 | 0.83 / 0.69 | 1.00 / 0.86 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.97 / 0.84 | 1.00 / 0.90 | 1.00 / 0.94 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.09 / 0.33 | 0.22 / 0.41 | 0.77 / 0.72 | 0.99 / 0.95 | 1.00 / 1.00 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.02 / 0.24 | 0.17 / 0.38 | 0.69 / 0.70 | 0.98 / 0.94 | 1.00 / 0.99 | 1.00 / 1.00 |
| Spectral signature | 0.02 / 0.18 | 0.07 / 0.21 | 0.45 / 0.53 | 0.80 / 0.70 | 0.91 / 0.76 | 1.00 / 0.80 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.758 ± 0.145 | 0.988 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.647 ± 0.203 | 0.836 ± 0.155 | 0.988 ± 0.017 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.890 ± 0.053 | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.605 ± 0.153 | 0.644 ± 0.105 | 0.836 ± 0.129 | 0.928 ± 0.106 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.573 ± 0.143 | 0.602 ± 0.141 | 0.780 ± 0.116 | 0.937 ± 0.077 | 0.998 ± 0.002 | 0.999 ± 0.001 |
| QAE++ full score [as designed: clean training set] | 0.924 ± 0.074 | 0.968 ± 0.002 | 0.945 ± 0.017 | 0.921 ± 0.020 | 0.965 ± 0.014 | 0.979 ± 0.007 |
| QAE++ fidelity only [as designed: clean training set] | 0.969 ± 0.057 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.914 ± 0.072 | 0.954 ± 0.009 | 0.970 ± 0.008 | 0.978 ± 0.002 | 0.984 ± 0.003 | 1.000 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.973 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.945 ± 0.013 | 0.954 ± 0.018 | 0.976 ± 0.009 | 0.982 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.691 ± 0.060 | 0.710 ± 0.102 | 0.840 ± 0.113 | 0.952 ± 0.102 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.679 ± 0.124 | 0.654 ± 0.133 | 0.810 ± 0.127 | 0.912 ± 0.095 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X1Z2> | -160.76 | -0.000 | -0.202 |
| <Z7X0> | -25.06 | +0.000 | -0.083 |
| <Y7Z0> | +23.31 | +0.000 | +0.037 |
| <Z4Y5> | -22.49 | +0.000 | -0.043 |
| <Z4X5> | +22.31 | -0.000 | +0.334 |
| <Z1X2> | +22.03 | +0.000 | +0.312 |
| <X3Z4> | +21.31 | +0.000 | +0.124 |
| <Y0Y1> | +11.54 | -0.294 | +0.005 |
| <Y1Z2> | -10.65 | +0.000 | -0.089 |
| <Y2Z3> | -10.56 | +0.000 | -0.016 |
| <X7Z0> | +10.23 | -0.000 | +0.128 |
| <X2Z3> | +8.85 | -0.000 | +0.286 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

