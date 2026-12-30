# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.947, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.951, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.787 | 0.944 | 0.992 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.595 | 0.795 | 0.967 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.861 | 0.961 | 0.996 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.537 | 0.571 | 0.729 | 0.959 | 0.999 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.506 | 0.525 | 0.556 | 0.707 | 0.897 | 0.957 |
| QAE++ full score [as designed: clean training set] | 0.646 | 0.833 | 0.874 | 0.801 | 0.797 | 0.908 |
| QAE++ fidelity only [as designed: clean training set] | 0.653 | 0.880 | 0.996 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.570 | 0.717 | 0.798 | 0.754 | 0.760 | 0.923 |
| QAE++ fidelity only [poisoned training set] | 0.589 | 0.751 | 0.926 | 0.997 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.711 | 0.874 | 0.875 | 0.820 | 0.826 | 0.896 |
| QAE++ fidelity only [trusted set only] | 0.722 | 0.931 | 0.995 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.533 | 0.578 | 0.684 | 0.825 | 0.955 | 0.991 |
| QSentry-PCA (best d,K) | 0.552 | 0.592 | 0.695 | 0.850 | 0.942 | 0.999 |
| Spectral signature | 0.490 | 0.511 | 0.557 | 0.716 | 0.819 | 0.845 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.39 / 0.48 | 0.81 / 0.73 | 0.96 / 0.79 | 1.00 / 0.92 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.23 | 0.44 / 0.53 | 0.87 / 0.79 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.60 / 0.65 | 0.87 / 0.80 | 0.98 / 0.88 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.15 | 0.08 / 0.14 | 0.26 / 0.34 | 0.82 / 0.80 | 0.99 / 0.81 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.07 | 0.04 / 0.10 | 0.09 / 0.12 | 0.18 / 0.27 | 0.63 / 0.67 | 0.70 / 0.76 |
| QAE++ full score [as designed: clean training set] | 0.35 / 0.43 | 0.09 / 0.57 | 0.05 / 0.09 | 0.06 / 0.10 | 0.06 / 0.10 | 0.21 / 0.29 |
| QAE++ fidelity only [as designed: clean training set] | 0.34 / 0.46 | 0.78 / 0.80 | 0.99 / 0.97 | 1.00 / 0.86 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.09 / 0.13 | 0.07 / 0.14 | 0.04 / 0.07 | 0.03 / 0.07 | 0.02 / 0.05 | 0.02 / 0.04 |
| QAE++ fidelity only [poisoned training set] | 0.15 / 0.08 | 0.32 / 0.28 | 0.69 / 0.71 | 0.99 / 0.88 | 1.00 / 0.87 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.46 / 0.53 | 0.06 / 0.66 | 0.05 / 0.08 | 0.03 / 0.07 | 0.02 / 0.03 | 0.05 / 0.08 |
| QAE++ fidelity only [trusted set only] | 0.48 / 0.59 | 0.82 / 0.79 | 0.99 / 0.89 | 1.00 / 0.93 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.07 / 0.26 | 0.06 / 0.30 | 0.18 / 0.38 | 0.43 / 0.53 | 0.79 / 0.79 | 0.97 / 0.99 |
| QSentry-PCA (best d,K) | 0.08 / 0.25 | 0.07 / 0.31 | 0.16 / 0.38 | 0.49 / 0.54 | 0.77 / 0.78 | 1.00 / 0.99 |
| Spectral signature | 0.05 / 0.18 | 0.04 / 0.20 | 0.10 / 0.24 | 0.28 / 0.43 | 0.57 / 0.56 | 0.77 / 0.62 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.776 ± 0.133 | 0.928 ± 0.096 | 0.992 ± 0.017 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.582 ± 0.192 | 0.756 ± 0.127 | 0.989 ± 0.017 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.744 ± 0.181 | 0.973 ± 0.055 | 0.999 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.647 ± 0.089 | 0.571 ± 0.153 | 0.836 ± 0.079 | 0.979 ± 0.058 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.623 ± 0.183 | 0.556 ± 0.112 | 0.544 ± 0.210 | 0.702 ± 0.174 | 0.896 ± 0.098 | 0.987 ± 0.009 |
| QAE++ full score [as designed: clean training set] | 0.554 ± 0.181 | 0.768 ± 0.123 | 0.841 ± 0.035 | 0.796 ± 0.056 | 0.920 ± 0.028 | 0.931 ± 0.020 |
| QAE++ fidelity only [as designed: clean training set] | 0.635 ± 0.142 | 0.855 ± 0.114 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.654 ± 0.073 | 0.742 ± 0.178 | 0.799 ± 0.057 | 0.756 ± 0.020 | 0.820 ± 0.008 | 0.929 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.555 ± 0.103 | 0.750 ± 0.132 | 0.906 ± 0.109 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.642 ± 0.095 | 0.881 ± 0.080 | 0.894 ± 0.013 | 0.809 ± 0.022 | 0.873 ± 0.011 | 0.920 ± 0.007 |
| QAE++ fidelity only [trusted set only] | 0.656 ± 0.069 | 0.892 ± 0.090 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.636 ± 0.195 | 0.748 ± 0.100 | 0.689 ± 0.114 | 0.766 ± 0.098 | 0.865 ± 0.088 | 0.997 ± 0.008 |
| QSentry-PCA (best d,K) | 0.454 ± 0.100 | 0.726 ± 0.052 | 0.615 ± 0.073 | 0.789 ± 0.066 | 0.888 ± 0.082 | 0.959 ± 0.113 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3Z4> | +129.01 | +0.000 | +0.230 |
| <X1Z2> | -68.58 | -0.000 | -0.258 |
| <Z1X2> | +51.89 | +0.000 | +0.273 |
| <Z4X5> | +42.33 | -0.000 | +0.279 |
| <Y7Y0> | -15.47 | -0.001 | -0.029 |
| <Z7X0> | -14.80 | +0.000 | -0.216 |
| <X7Z0> | +14.62 | -0.000 | +0.216 |
| <X2Z3> | +5.46 | -0.000 | +0.222 |
| <X5Z6> | +4.59 | +0.000 | +0.223 |
| <X4X5> | -4.54 | +0.846 | +0.165 |
| <X3X4> | -4.51 | +0.843 | +0.168 |
| <Z3Z4> | +4.51 | +0.375 | +0.859 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

