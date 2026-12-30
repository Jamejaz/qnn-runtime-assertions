# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.954, "acc_original": 0.978}, "6": {"acc_reconstruction": 0.895, "acc_original": 0.978}, "7": {"acc_reconstruction": 0.959, "acc_original": 0.978}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.797 | 0.921 | 0.983 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.585 | 0.834 | 0.959 | 0.996 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.866 | 0.934 | 0.988 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.514 | 0.593 | 0.711 | 0.906 | 0.982 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.513 | 0.527 | 0.610 | 0.799 | 0.977 | 0.974 |
| QAE++ full score [as designed: clean training set] | 0.520 | 0.565 | 0.613 | 0.665 | 0.670 | 0.801 |
| QAE++ fidelity only [as designed: clean training set] | 0.519 | 0.560 | 0.661 | 0.830 | 0.938 | 0.991 |
| QAE++ full score [poisoned training set] | 0.568 | 0.640 | 0.756 | 0.759 | 0.621 | 0.748 |
| QAE++ fidelity only [poisoned training set] | 0.558 | 0.650 | 0.862 | 0.992 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.637 | 0.750 | 0.818 | 0.796 | 0.765 | 0.876 |
| QAE++ fidelity only [trusted set only] | 0.633 | 0.780 | 0.904 | 0.980 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.557 | 0.660 | 0.784 | 0.929 | 0.981 | 1.000 |
| QSentry-PCA (best d,K) | 0.564 | 0.606 | 0.769 | 0.919 | 0.988 | 0.996 |
| Spectral signature | 0.506 | 0.494 | 0.631 | 0.799 | 0.912 | 0.958 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.39 / 0.46 | 0.76 / 0.73 | 0.92 / 0.79 | 0.99 / 0.89 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.18 | 0.51 / 0.58 | 0.86 / 0.79 | 0.98 / 0.83 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.60 / 0.61 | 0.82 / 0.77 | 0.95 / 0.88 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.12 | 0.10 / 0.13 | 0.23 / 0.34 | 0.67 / 0.68 | 0.92 / 0.87 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.15 | 0.06 / 0.06 | 0.12 / 0.16 | 0.30 / 0.32 | 0.88 / 0.78 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.15 | 0.05 / 0.26 | 0.05 / 0.08 | 0.04 / 0.02 | 0.06 / 0.12 | 0.11 / 0.00 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.09 | 0.17 / 0.23 | 0.25 / 0.24 | 0.48 / 0.52 | 0.76 / 0.77 | 0.91 / 0.84 |
| QAE++ full score [poisoned training set] | 0.16 / 0.24 | 0.18 / 0.25 | 0.09 / 0.14 | 0.05 / 0.11 | 0.02 / 0.06 | 0.02 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.16 / 0.21 | 0.34 / 0.44 | 0.58 / 0.61 | 0.96 / 0.92 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.32 / 0.39 | 0.39 / 0.58 | 0.04 / 0.11 | 0.03 / 0.03 | 0.06 / 0.08 | 0.12 / 0.10 |
| QAE++ fidelity only [trusted set only] | 0.30 / 0.42 | 0.59 / 0.70 | 0.82 / 0.80 | 0.93 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.07 / 0.29 | 0.13 / 0.36 | 0.30 / 0.46 | 0.65 / 0.67 | 0.92 / 0.86 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.07 / 0.28 | 0.08 / 0.30 | 0.23 / 0.45 | 0.57 / 0.62 | 0.94 / 0.90 | 0.99 / 0.98 |
| Spectral signature | 0.06 / 0.20 | 0.06 / 0.21 | 0.13 / 0.32 | 0.33 / 0.49 | 0.66 / 0.65 | 0.85 / 0.71 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.792 ± 0.134 | 0.877 ± 0.139 | 0.978 ± 0.060 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.541 ± 0.122 | 0.814 ± 0.116 | 0.977 ± 0.022 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.824 ± 0.125 | 0.897 ± 0.167 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.435 ± 0.125 | 0.634 ± 0.140 | 0.760 ± 0.121 | 0.911 ± 0.125 | 0.997 ± 0.006 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.525 ± 0.224 | 0.458 ± 0.080 | 0.682 ± 0.099 | 0.787 ± 0.156 | 0.984 ± 0.006 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.563 ± 0.069 | 0.540 ± 0.077 | 0.634 ± 0.201 | 0.634 ± 0.119 | 0.758 ± 0.102 | 0.878 ± 0.038 |
| QAE++ fidelity only [as designed: clean training set] | 0.495 ± 0.000 | 0.570 ± 0.104 | 0.705 ± 0.104 | 0.797 ± 0.166 | 0.964 ± 0.044 | 0.993 ± 0.014 |
| QAE++ full score [poisoned training set] | 0.529 ± 0.139 | 0.614 ± 0.064 | 0.745 ± 0.078 | 0.744 ± 0.068 | 0.654 ± 0.069 | 0.851 ± 0.015 |
| QAE++ fidelity only [poisoned training set] | 0.575 ± 0.104 | 0.591 ± 0.125 | 0.881 ± 0.135 | 0.990 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.574 ± 0.122 | 0.729 ± 0.099 | 0.827 ± 0.056 | 0.839 ± 0.019 | 0.851 ± 0.051 | 0.921 ± 0.017 |
| QAE++ fidelity only [trusted set only] | 0.595 ± 0.125 | 0.716 ± 0.105 | 0.893 ± 0.154 | 0.996 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.646 ± 0.106 | 0.694 ± 0.224 | 0.767 ± 0.120 | 0.840 ± 0.111 | 0.959 ± 0.059 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.570 ± 0.170 | 0.715 ± 0.197 | 0.711 ± 0.218 | 0.802 ± 0.136 | 0.941 ± 0.090 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y4Z5> | -141.52 | +0.000 | -0.003 |
| <Z2Y3> | -96.47 | +0.000 | -0.002 |
| <X4Z5> | +37.06 | +0.000 | +0.129 |
| <Z2X3> | +29.84 | -0.000 | +0.061 |
| <X1Z2> | +26.27 | -0.000 | +0.081 |
| <Y1Z2> | +21.68 | +0.000 | +0.002 |
| <Y7Z0> | +14.54 | +0.000 | +0.001 |
| <X7Z0> | -10.51 | -0.000 | -0.038 |
| <Y0Z1> | -8.77 | +0.000 | -0.001 |
| <Y6Z7> | -8.10 | +0.000 | -0.000 |
| <Z3Y4> | -7.69 | +0.000 | -0.002 |
| <Z3X4> | +6.26 | -0.000 | +0.109 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

