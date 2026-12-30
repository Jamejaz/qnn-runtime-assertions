# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 6 (check: {"5": {"acc_reconstruction": 0.98, "acc_original": 1.0}, "6": {"acc_reconstruction": 1.0, "acc_original": 1.0}, "7": {"acc_reconstruction": 0.99, "acc_original": 1.0}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.777 | 0.969 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.562 | 0.802 | 0.979 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.884 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.545 | 0.603 | 0.800 | 0.997 | 1.000 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.511 | 0.485 | 0.527 | 0.570 | 0.749 | 0.943 |
| QAE++ full score [as designed: clean training set] | 0.825 | 0.921 | 0.923 | 0.923 | 0.951 | 0.960 |
| QAE++ fidelity only [as designed: clean training set] | 0.851 | 0.972 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.769 | 0.870 | 0.884 | 0.886 | 0.909 | 0.905 |
| QAE++ fidelity only [poisoned training set] | 0.790 | 0.928 | 0.994 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.909 | 0.947 | 0.923 | 0.925 | 0.976 | 0.995 |
| QAE++ fidelity only [trusted set only] | 0.931 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.513 | 0.525 | 0.524 | 0.639 | 0.703 | 1.000 |
| QSentry-PCA (best d,K) | 0.514 | 0.520 | 0.542 | 0.582 | 0.597 | 0.611 |
| Spectral signature | 0.465 | 0.442 | 0.476 | 0.429 | 0.368 | 0.262 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.29 / 0.29 | 0.89 / 0.82 | 1.00 / 0.83 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.17 | 0.42 / 0.53 | 0.90 / 0.79 | 1.00 / 0.91 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.61 / 0.65 | 0.97 / 0.83 | 1.00 / 0.90 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.06 | 0.10 / 0.19 | 0.36 / 0.43 | 0.99 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.06 | 0.04 / 0.06 | 0.07 / 0.10 | 0.09 / 0.10 | 0.28 / 0.38 | 0.65 / 0.67 |
| QAE++ full score [as designed: clean training set] | 0.42 / 0.52 | 0.35 / 0.49 | 0.14 / 0.20 | 0.18 / 0.48 | 0.54 / 0.62 | 0.85 / 0.82 |
| QAE++ fidelity only [as designed: clean training set] | 0.54 / 0.54 | 0.87 / 0.84 | 1.00 / 0.87 | 1.00 / 0.88 | 1.00 / 0.84 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.27 / 0.36 | 0.18 / 0.50 | 0.10 / 0.51 | 0.13 / 0.24 | 0.15 / 0.21 | 0.11 / 0.16 |
| QAE++ fidelity only [poisoned training set] | 0.38 / 0.37 | 0.73 / 0.74 | 0.97 / 0.83 | 1.00 / 0.89 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.70 / 0.70 | 0.56 / 0.78 | 0.17 / 0.20 | 0.21 / 0.38 | 0.95 / 0.84 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.88 / 0.87 | 0.99 / 0.96 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.86 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.26 | 0.05 / 0.26 | 0.05 / 0.27 | 0.13 / 0.34 | 0.07 / 0.41 | 1.00 / 0.93 |
| QSentry-PCA (best d,K) | 0.03 / 0.26 | 0.05 / 0.26 | 0.07 / 0.26 | 0.08 / 0.29 | 0.00 / 0.28 | 0.00 / 0.23 |
| Spectral signature | 0.03 / 0.15 | 0.02 / 0.16 | 0.04 / 0.19 | 0.02 / 0.15 | 0.01 / 0.11 | 0.00 / 0.01 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.818 ± 0.048 | 0.955 ± 0.066 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.636 ± 0.232 | 0.805 ± 0.092 | 0.995 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.919 ± 0.053 | 0.980 ± 0.033 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.558 ± 0.117 | 0.577 ± 0.165 | 0.866 ± 0.108 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.466 ± 0.068 | 0.447 ± 0.204 | 0.522 ± 0.129 | 0.633 ± 0.064 | 0.664 ± 0.206 | 0.960 ± 0.018 |
| QAE++ full score [as designed: clean training set] | 0.851 ± 0.114 | 0.951 ± 0.020 | 0.878 ± 0.022 | 0.921 ± 0.018 | 0.940 ± 0.009 | 0.961 ± 0.018 |
| QAE++ fidelity only [as designed: clean training set] | 0.828 ± 0.100 | 0.988 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.743 ± 0.128 | 0.886 ± 0.066 | 0.902 ± 0.029 | 0.870 ± 0.038 | 0.912 ± 0.016 | 0.908 ± 0.030 |
| QAE++ fidelity only [poisoned training set] | 0.767 ± 0.083 | 0.921 ± 0.088 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.847 ± 0.104 | 0.913 ± 0.025 | 0.947 ± 0.017 | 0.912 ± 0.019 | 0.959 ± 0.017 | 0.994 ± 0.008 |
| QAE++ fidelity only [trusted set only] | 0.896 ± 0.088 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.663 ± 0.098 | 0.634 ± 0.130 | 0.658 ± 0.074 | 0.724 ± 0.067 | 0.734 ± 0.130 | 0.928 ± 0.122 |
| QSentry-PCA (best d,K) | 0.632 ± 0.161 | 0.556 ± 0.144 | 0.656 ± 0.186 | 0.648 ± 0.099 | 0.683 ± 0.120 | 0.535 ± 0.151 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y2Z3> | -78.31 | +0.000 | -0.088 |
| <Z2X3> | -66.54 | -0.000 | -0.241 |
| <Z4Y5> | -30.46 | +0.000 | -0.070 |
| <Z0X1> | +25.63 | -0.000 | +0.326 |
| <X0Z1> | -24.13 | -0.000 | -0.235 |
| <Z4X5> | +20.96 | -0.000 | +0.334 |
| <X4Z5> | -18.46 | +0.000 | -0.185 |
| <X2Z3> | +15.49 | -0.000 | +0.318 |
| <Z0Y1> | -13.97 | +0.000 | -0.073 |
| <Z5X6> | -13.10 | -0.000 | -0.169 |
| <Y5Z6> | -10.69 | +0.000 | -0.059 |
| <X5Z6> | +10.53 | +0.000 | +0.319 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

