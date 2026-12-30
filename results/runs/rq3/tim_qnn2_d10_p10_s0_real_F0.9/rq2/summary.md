# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.848, "acc_original": 0.998}, "6": {"acc_reconstruction": 0.49, "acc_original": 0.998}, "7": {"acc_reconstruction": 0.999, "acc_original": 0.998}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.830 | 0.921 | 0.992 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.560 | 0.806 | 0.974 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.822 | 0.955 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 | 0.520 | 0.628 | 0.899 | 0.995 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.500 | 0.582 | 0.743 | 0.932 | 0.987 | 0.979 |
| QAE++ full score [as designed: clean training set] | 0.619 | 0.794 | 0.874 | 0.871 | 0.921 | 0.945 |
| QAE++ fidelity only [as designed: clean training set] | 0.625 | 0.836 | 0.991 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.545 | 0.629 | 0.716 | 0.814 | 0.924 | 0.957 |
| QAE++ fidelity only [poisoned training set] | 0.550 | 0.632 | 0.784 | 0.942 | 0.996 | 1.000 |
| QAE++ full score [trusted set only] | 0.723 | 0.878 | 0.884 | 0.860 | 0.894 | 0.960 |
| QAE++ fidelity only [trusted set only] | 0.722 | 0.925 | 0.998 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.544 | 0.600 | 0.896 | 0.989 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) | 0.507 | 0.647 | 0.865 | 0.988 | 0.999 | 1.000 |
| Spectral signature | 0.510 | 0.539 | 0.781 | 0.938 | 0.976 | 0.997 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.49 / 0.56 | 0.76 / 0.72 | 0.97 / 0.86 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.18 | 0.47 / 0.54 | 0.90 / 0.77 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.49 / 0.56 | 0.85 / 0.80 | 0.99 / 0.88 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.11 | 0.07 / 0.08 | 0.13 / 0.18 | 0.64 / 0.66 | 0.97 / 0.88 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.09 / 0.15 | 0.23 / 0.34 | 0.66 / 0.61 | 0.92 / 0.83 | 0.98 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.29 / 0.37 | 0.09 / 0.45 | 0.06 / 0.10 | 0.09 / 0.17 | 0.13 / 0.24 | 0.26 / 0.36 |
| QAE++ fidelity only [as designed: clean training set] | 0.29 / 0.39 | 0.62 / 0.70 | 0.96 / 0.90 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.14 / 0.23 | 0.09 / 0.06 | 0.05 / 0.11 | 0.07 / 0.21 | 0.18 / 0.57 | 0.39 / 0.54 |
| QAE++ fidelity only [poisoned training set] | 0.15 / 0.21 | 0.21 / 0.21 | 0.37 / 0.43 | 0.71 / 0.73 | 0.98 / 0.85 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.49 / 0.57 | 0.25 / 0.33 | 0.07 / 0.17 | 0.04 / 0.08 | 0.04 / 0.07 | 0.81 / 0.79 |
| QAE++ fidelity only [trusted set only] | 0.47 / 0.60 | 0.86 / 0.85 | 0.99 / 0.96 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.29 | 0.06 / 0.31 | 0.57 / 0.62 | 0.94 / 0.90 | 1.00 / 0.98 | 1.00 / 0.98 |
| QSentry-PCA (best d,K) | 0.04 / 0.25 | 0.11 / 0.35 | 0.46 / 0.58 | 0.94 / 0.90 | 0.99 / 0.97 | 1.00 / 1.00 |
| Spectral signature | 0.03 / 0.21 | 0.07 / 0.24 | 0.39 / 0.50 | 0.76 / 0.70 | 0.92 / 0.75 | 0.99 / 0.79 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.850 ± 0.199 | 0.972 ± 0.033 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.636 ± 0.114 | 0.900 ± 0.041 | 0.995 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.775 ± 0.162 | 0.985 ± 0.021 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.512 ± 0.194 | 0.591 ± 0.200 | 0.742 ± 0.119 | 0.931 ± 0.034 | 0.997 ± 0.006 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.606 ± 0.071 | 0.537 ± 0.177 | 0.590 ± 0.113 | 0.938 ± 0.054 | 0.994 ± 0.011 | 0.974 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.575 ± 0.132 | 0.810 ± 0.141 | 0.861 ± 0.042 | 0.902 ± 0.055 | 0.914 ± 0.018 | 0.926 ± 0.028 |
| QAE++ fidelity only [as designed: clean training set] | 0.570 ± 0.104 | 0.809 ± 0.164 | 0.971 ± 0.060 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.542 ± 0.107 | 0.663 ± 0.198 | 0.701 ± 0.165 | 0.888 ± 0.037 | 0.926 ± 0.018 | 0.944 ± 0.025 |
| QAE++ fidelity only [poisoned training set] | 0.550 ± 0.068 | 0.641 ± 0.163 | 0.781 ± 0.142 | 0.937 ± 0.121 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.631 ± 0.145 | 0.869 ± 0.067 | 0.840 ± 0.009 | 0.907 ± 0.007 | 0.901 ± 0.012 | 0.956 ± 0.024 |
| QAE++ fidelity only [trusted set only] | 0.655 ± 0.112 | 0.895 ± 0.087 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.744 ± 0.055 | 0.722 ± 0.123 | 0.873 ± 0.072 | 0.951 ± 0.067 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.682 ± 0.141 | 0.395 ± 0.078 | 0.835 ± 0.077 | 0.968 ± 0.049 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +100.58 | -0.000 | +0.254 |
| <X6Z7> | +44.15 | -0.000 | +0.289 |
| <Z0X1> | -30.09 | -0.000 | -0.161 |
| <Z6X7> | -28.36 | +0.000 | -0.206 |
| <X3Z4> | -25.09 | +0.000 | -0.361 |
| <X4Z5> | +17.35 | +0.000 | +0.229 |
| <Z5X6> | +12.20 | -0.000 | +0.257 |
| <Z7X0> | +12.17 | +0.000 | +0.210 |
| <X0Z1> | +9.28 | -0.000 | +0.204 |
| <X7Z0> | -8.96 | -0.000 | -0.180 |
| <Z1X2> | +6.75 | +0.000 | +0.058 |
| <Z2X3> | -5.92 | -0.000 | -0.311 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

