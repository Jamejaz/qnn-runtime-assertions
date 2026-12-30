# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 7161 samples labelled 0, 1238 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.718, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.89, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.733 | 0.962 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.552 | 0.667 | 0.813 | 0.905 | 0.929 | 0.950 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.861 | 0.987 | 0.999 | 1.000 | 1.000 | 0.997 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.493 | 0.554 | 0.675 | 0.892 | 0.982 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 | 0.565 | 0.720 | 0.839 | 0.904 | 0.924 |
| QAE++ full score [as designed: clean training set] | 0.932 | 0.927 | 0.943 | 0.980 | 0.991 | 0.994 |
| QAE++ fidelity only [as designed: clean training set] | 0.983 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.678 | 0.711 | 0.735 | 0.798 | 0.823 | 0.831 |
| QAE++ fidelity only [poisoned training set] | 0.727 | 0.826 | 0.870 | 0.890 | 0.895 | 0.897 |
| QAE++ full score [trusted set only] | 0.931 | 0.928 | 0.950 | 0.980 | 0.990 | 0.992 |
| QAE++ fidelity only [trusted set only] | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.564 | 0.665 | 0.755 | 0.930 | 0.956 | 0.969 |
| QSentry-PCA (best d,K) | 0.576 | 0.625 | 0.766 | 0.895 | 0.928 | 0.943 |
| Spectral signature | 0.506 | 0.491 | 0.499 | 0.467 | 0.460 | 0.450 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.21 / 0.27 | 0.80 / 0.75 | 1.00 / 0.83 | 1.00 / 0.83 | 1.00 / 0.88 | 1.00 / 0.77 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.09 | 0.16 / 0.28 | 0.37 / 0.46 | 0.58 / 0.65 | 0.65 / 0.70 | 0.72 / 0.72 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.46 / 0.56 | 0.94 / 0.85 | 1.00 / 0.84 | 1.00 / 0.85 | 1.00 / 0.84 | 1.00 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.07 | 0.07 / 0.12 | 0.16 / 0.33 | 0.51 / 0.62 | 0.91 / 0.84 | 1.00 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.09 | 0.08 / 0.16 | 0.23 / 0.29 | 0.46 / 0.56 | 0.58 / 0.64 | 0.64 / 0.69 |
| QAE++ full score [as designed: clean training set] | 0.45 / 0.37 | 0.30 / 0.34 | 0.38 / 0.45 | 0.98 / 0.88 | 1.00 / 0.90 | 1.00 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.92 / 0.89 | 1.00 / 0.89 | 1.00 / 0.87 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.90 |
| QAE++ full score [poisoned training set] | 0.08 / 0.17 | 0.08 / 0.14 | 0.08 / 0.12 | 0.05 / 0.10 | 0.06 / 0.12 | 0.05 / 0.07 |
| QAE++ fidelity only [poisoned training set] | 0.16 / 0.14 | 0.23 / 0.34 | 0.26 / 0.42 | 0.24 / 0.35 | 0.22 / 0.32 | 0.21 / 0.31 |
| QAE++ full score [trusted set only] | 0.38 / 0.69 | 0.29 / 0.35 | 0.44 / 0.79 | 1.00 / 0.81 | 1.00 / 0.86 | 1.00 / 0.87 |
| QAE++ fidelity only [trusted set only] | 0.94 / 0.85 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.86 | 1.00 / 0.89 |
| QSentry-ICA (best d,K) | 0.08 / 0.30 | 0.14 / 0.36 | 0.35 / 0.47 | 0.74 / 0.75 | 0.84 / 0.83 | 0.88 / 0.85 |
| QSentry-PCA (best d,K) | 0.08 / 0.27 | 0.09 / 0.33 | 0.34 / 0.48 | 0.66 / 0.69 | 0.77 / 0.76 | 0.80 / 0.77 |
| Spectral signature | 0.05 / 0.21 | 0.04 / 0.20 | 0.05 / 0.20 | 0.04 / 0.18 | 0.03 / 0.17 | 0.02 / 0.17 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.721 ± 0.037 | 0.982 ± 0.008 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.523 ± 0.027 | 0.677 ± 0.035 | 0.832 ± 0.042 | 0.896 ± 0.016 | 0.929 ± 0.010 | 0.951 ± 0.012 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.876 ± 0.027 | 0.994 ± 0.005 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.511 ± 0.061 | 0.542 ± 0.063 | 0.653 ± 0.060 | 0.870 ± 0.032 | 0.987 ± 0.003 | 0.998 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.529 ± 0.029 | 0.556 ± 0.057 | 0.763 ± 0.069 | 0.858 ± 0.037 | 0.922 ± 0.030 | 0.945 ± 0.026 |
| QAE++ full score [as designed: clean training set] | 0.930 ± 0.023 | 0.916 ± 0.005 | 0.948 ± 0.007 | 0.985 ± 0.002 | 0.995 ± 0.001 | 0.997 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.982 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.629 ± 0.020 | 0.687 ± 0.032 | 0.728 ± 0.021 | 0.784 ± 0.010 | 0.806 ± 0.016 | 0.828 ± 0.012 |
| QAE++ fidelity only [poisoned training set] | 0.687 ± 0.036 | 0.810 ± 0.036 | 0.871 ± 0.011 | 0.880 ± 0.011 | 0.884 ± 0.012 | 0.889 ± 0.007 |
| QAE++ full score [trusted set only] | 0.904 ± 0.016 | 0.901 ± 0.011 | 0.954 ± 0.008 | 0.983 ± 0.003 | 0.994 ± 0.002 | 0.997 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.980 ± 0.013 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.593 ± 0.044 | 0.660 ± 0.084 | 0.755 ± 0.068 | 0.837 ± 0.061 | 0.741 ± 0.041 | 0.786 ± 0.124 |
| QSentry-PCA (best d,K) | 0.581 ± 0.058 | 0.659 ± 0.045 | 0.745 ± 0.059 | 0.734 ± 0.271 | 0.589 ± 0.081 | 0.615 ± 0.117 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.988.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -17.08 | +0.818 | -0.306 |
| <X3> | -13.39 | +0.848 | +0.181 |
| <Y3> | +11.36 | +0.000 | +0.592 |
| <Z3X4> | -8.66 | -0.001 | -0.286 |
| <Z3Y4> | -7.40 | +0.000 | -0.062 |
| <Y7> | -5.94 | +0.000 | -0.578 |
| <Z4Y5> | -5.26 | +0.000 | -0.180 |
| <X2Y3> | +5.15 | +0.000 | +0.384 |
| <X2X3> | -4.87 | +0.486 | +0.115 |
| <X6X7> | -4.48 | +0.494 | +0.057 |
| <Y2Y3> | -4.41 | +0.131 | -0.163 |
| <Y2> | -4.07 | +0.000 | -0.233 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

