# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 6 (check: {"5": {"acc_reconstruction": 0.878, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.937, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.921, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.797 | 0.918 | 0.980 | 0.997 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.593 | 0.841 | 0.956 | 0.992 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.867 | 0.931 | 0.984 | 0.998 | 0.999 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 | 0.582 | 0.763 | 0.902 | 0.982 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.519 | 0.557 | 0.679 | 0.884 | 0.979 | 0.997 |
| QAE++ full score [as designed: clean training set] | 0.559 | 0.625 | 0.746 | 0.793 | 0.759 | 0.718 |
| QAE++ fidelity only [as designed: clean training set] | 0.560 | 0.645 | 0.781 | 0.909 | 0.985 | 1.000 |
| QAE++ full score [poisoned training set] | 0.564 | 0.633 | 0.751 | 0.800 | 0.750 | 0.698 |
| QAE++ fidelity only [poisoned training set] | 0.560 | 0.648 | 0.786 | 0.913 | 0.985 | 1.000 |
| QAE++ full score [trusted set only] | 0.854 | 0.951 | 0.971 | 0.940 | 0.932 | 0.936 |
| QAE++ fidelity only [trusted set only] | 0.863 | 0.970 | 0.997 | 0.999 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.559 | 0.622 | 0.815 | 0.950 | 0.991 | 1.000 |
| QSentry-PCA (best d,K) | 0.554 | 0.615 | 0.829 | 0.957 | 0.989 | 1.000 |
| Spectral signature | 0.476 | 0.502 | 0.674 | 0.882 | 0.955 | 0.988 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.44 / 0.51 | 0.76 / 0.72 | 0.92 / 0.78 | 0.98 / 0.89 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.20 | 0.53 / 0.59 | 0.85 / 0.79 | 0.96 / 0.82 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.62 / 0.62 | 0.80 / 0.77 | 0.94 / 0.88 | 0.99 / 0.84 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.03 | 0.08 / 0.14 | 0.32 / 0.38 | 0.70 / 0.70 | 0.94 / 0.86 | 1.00 / 0.92 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.10 | 0.06 / 0.13 | 0.14 / 0.14 | 0.56 / 0.56 | 0.92 / 0.87 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.16 / 0.24 | 0.17 / 0.25 | 0.11 / 0.10 | 0.07 / 0.09 | 0.05 / 0.14 | 0.02 / 0.04 |
| QAE++ fidelity only [as designed: clean training set] | 0.17 / 0.23 | 0.24 / 0.24 | 0.38 / 0.43 | 0.65 / 0.69 | 0.92 / 0.85 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.17 / 0.25 | 0.18 / 0.26 | 0.14 / 0.11 | 0.07 / 0.10 | 0.05 / 0.10 | 0.02 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.17 / 0.23 | 0.24 / 0.24 | 0.39 / 0.45 | 0.66 / 0.70 | 0.92 / 0.85 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.65 / 0.64 | 0.87 / 0.78 | 0.93 / 0.84 | 0.42 / 0.58 | 0.37 / 0.05 | 0.37 / 0.05 |
| QAE++ fidelity only [trusted set only] | 0.70 / 0.73 | 0.91 / 0.86 | 0.99 / 0.92 | 1.00 / 0.90 | 1.00 / 0.88 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.29 | 0.10 / 0.33 | 0.36 / 0.50 | 0.82 / 0.81 | 0.95 / 0.90 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.07 / 0.28 | 0.10 / 0.33 | 0.40 / 0.52 | 0.81 / 0.76 | 0.95 / 0.93 | 1.00 / 0.99 |
| Spectral signature | 0.05 / 0.18 | 0.05 / 0.22 | 0.21 / 0.36 | 0.62 / 0.62 | 0.85 / 0.72 | 0.96 / 0.77 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.806 ± 0.135 | 0.871 ± 0.190 | 0.958 ± 0.114 | 0.999 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.596 ± 0.136 | 0.863 ± 0.111 | 0.975 ± 0.039 | 0.994 ± 0.013 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.839 ± 0.195 | 0.928 ± 0.105 | 0.995 ± 0.013 | 1.000 ± 0.000 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.567 ± 0.131 | 0.555 ± 0.114 | 0.769 ± 0.122 | 0.850 ± 0.155 | 0.994 ± 0.018 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.534 ± 0.148 | 0.529 ± 0.131 | 0.766 ± 0.134 | 0.880 ± 0.082 | 0.948 ± 0.080 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.599 ± 0.152 | 0.634 ± 0.127 | 0.708 ± 0.132 | 0.817 ± 0.149 | 0.826 ± 0.097 | 0.796 ± 0.026 |
| QAE++ fidelity only [as designed: clean training set] | 0.570 ± 0.137 | 0.588 ± 0.110 | 0.774 ± 0.131 | 0.905 ± 0.150 | 0.967 ± 0.060 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.561 ± 0.128 | 0.537 ± 0.090 | 0.743 ± 0.084 | 0.820 ± 0.143 | 0.823 ± 0.047 | 0.791 ± 0.039 |
| QAE++ fidelity only [poisoned training set] | 0.570 ± 0.137 | 0.584 ± 0.111 | 0.772 ± 0.137 | 0.905 ± 0.154 | 0.992 ± 0.003 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.786 ± 0.149 | 0.988 ± 0.011 | 0.957 ± 0.011 | 0.950 ± 0.017 | 0.958 ± 0.015 | 0.967 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.802 ± 0.140 | 0.991 ± 0.010 | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.720 ± 0.073 | 0.648 ± 0.178 | 0.744 ± 0.118 | 0.902 ± 0.050 | 0.963 ± 0.088 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.644 ± 0.115 | 0.738 ± 0.104 | 0.652 ± 0.145 | 0.945 ± 0.032 | 0.973 ± 0.060 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y4Z5> | -43.64 | +0.000 | -0.000 |
| <X4Z5> | +29.72 | +0.000 | +0.044 |
| <Z2X3> | +26.52 | -0.000 | +0.021 |
| <Z2Y3> | -23.57 | +0.000 | -0.000 |
| <X1Z2> | +20.65 | -0.000 | +0.019 |
| <Y7Z0> | +13.62 | +0.000 | +0.000 |
| <Z3Y4> | -8.09 | +0.000 | -0.000 |
| <Y1Z2> | +7.89 | +0.000 | +0.000 |
| <Y3Z4> | -6.94 | +0.000 | -0.000 |
| <Z1Y2> | -6.67 | +0.000 | -0.000 |
| <Z3X4> | +6.17 | -0.000 | +0.037 |
| <Z1X2> | +6.16 | +0.000 | +0.011 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

