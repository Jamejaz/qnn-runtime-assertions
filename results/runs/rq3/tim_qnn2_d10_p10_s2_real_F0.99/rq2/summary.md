# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.954, "acc_original": 0.996}, "6": {"acc_reconstruction": 0.935, "acc_original": 0.996}, "7": {"acc_reconstruction": 0.991, "acc_original": 0.996}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.790 | 0.914 | 0.981 | 0.998 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.594 | 0.825 | 0.953 | 0.995 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.858 | 0.931 | 0.987 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.537 | 0.591 | 0.752 | 0.915 | 0.983 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.539 | 0.561 | 0.679 | 0.879 | 0.978 | 0.993 |
| QAE++ full score [as designed: clean training set] | 0.514 | 0.532 | 0.598 | 0.678 | 0.741 | 0.850 |
| QAE++ fidelity only [as designed: clean training set] | 0.519 | 0.556 | 0.648 | 0.817 | 0.930 | 0.987 |
| QAE++ full score [poisoned training set] | 0.553 | 0.620 | 0.759 | 0.791 | 0.836 | 0.946 |
| QAE++ fidelity only [poisoned training set] | 0.552 | 0.636 | 0.845 | 0.991 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.632 | 0.753 | 0.818 | 0.824 | 0.835 | 0.926 |
| QAE++ fidelity only [trusted set only] | 0.636 | 0.782 | 0.905 | 0.981 | 0.997 | 1.000 |
| QSentry-ICA (best d,K) | 0.564 | 0.664 | 0.811 | 0.958 | 0.995 | 1.000 |
| QSentry-PCA (best d,K) | 0.551 | 0.662 | 0.785 | 0.939 | 0.991 | 1.000 |
| Spectral signature | 0.501 | 0.511 | 0.678 | 0.855 | 0.947 | 0.981 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.42 / 0.48 | 0.77 / 0.73 | 0.92 / 0.78 | 0.99 / 0.89 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.18 | 0.50 / 0.58 | 0.85 / 0.79 | 0.98 / 0.83 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.59 / 0.61 | 0.81 / 0.76 | 0.94 / 0.87 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.16 | 0.11 / 0.18 | 0.26 / 0.43 | 0.74 / 0.75 | 0.93 / 0.80 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.09 / 0.17 | 0.06 / 0.09 | 0.17 / 0.23 | 0.51 / 0.59 | 0.90 / 0.84 | 0.98 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.15 | 0.04 / 0.06 | 0.05 / 0.08 | 0.08 / 0.09 | 0.08 / 0.09 | 0.00 / 0.00 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.09 | 0.16 / 0.22 | 0.24 / 0.23 | 0.45 / 0.49 | 0.74 / 0.75 | 0.87 / 0.82 |
| QAE++ full score [poisoned training set] | 0.14 / 0.22 | 0.10 / 0.22 | 0.09 / 0.12 | 0.06 / 0.07 | 0.12 / 0.26 | 0.37 / 0.48 |
| QAE++ fidelity only [poisoned training set] | 0.15 / 0.19 | 0.31 / 0.41 | 0.56 / 0.57 | 0.96 / 0.93 | 1.00 / 0.92 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.31 / 0.39 | 0.27 / 0.34 | 0.04 / 0.47 | 0.09 / 0.21 | 0.09 / 0.14 | 0.29 / 0.40 |
| QAE++ fidelity only [trusted set only] | 0.31 / 0.43 | 0.59 / 0.70 | 0.83 / 0.80 | 0.93 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.07 / 0.29 | 0.11 / 0.36 | 0.32 / 0.50 | 0.80 / 0.72 | 0.98 / 0.93 | 1.00 / 0.88 |
| QSentry-PCA (best d,K) | 0.07 / 0.28 | 0.11 / 0.35 | 0.24 / 0.48 | 0.65 / 0.65 | 0.96 / 0.91 | 1.00 / 0.99 |
| Spectral signature | 0.06 / 0.20 | 0.07 / 0.22 | 0.18 / 0.38 | 0.47 / 0.56 | 0.79 / 0.72 | 0.97 / 0.78 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.813 ± 0.153 | 0.875 ± 0.135 | 0.970 ± 0.081 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.576 ± 0.119 | 0.844 ± 0.092 | 0.976 ± 0.026 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.808 ± 0.193 | 0.936 ± 0.070 | 0.997 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.594 ± 0.119 | 0.582 ± 0.161 | 0.822 ± 0.106 | 0.859 ± 0.211 | 0.977 ± 0.061 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.630 ± 0.213 | 0.501 ± 0.202 | 0.652 ± 0.174 | 0.876 ± 0.140 | 0.975 ± 0.015 | 0.994 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.450 ± 0.054 | 0.595 ± 0.123 | 0.594 ± 0.119 | 0.617 ± 0.076 | 0.855 ± 0.096 | 0.874 ± 0.017 |
| QAE++ fidelity only [as designed: clean training set] | 0.495 ± 0.000 | 0.570 ± 0.104 | 0.673 ± 0.090 | 0.788 ± 0.166 | 0.933 ± 0.097 | 0.988 ± 0.019 |
| QAE++ full score [poisoned training set] | 0.509 ± 0.111 | 0.586 ± 0.238 | 0.766 ± 0.061 | 0.711 ± 0.088 | 0.900 ± 0.056 | 0.930 ± 0.015 |
| QAE++ fidelity only [poisoned training set] | 0.555 ± 0.112 | 0.591 ± 0.125 | 0.833 ± 0.082 | 0.973 ± 0.071 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.616 ± 0.177 | 0.691 ± 0.160 | 0.798 ± 0.082 | 0.858 ± 0.092 | 0.940 ± 0.020 | 0.928 ± 0.026 |
| QAE++ fidelity only [trusted set only] | 0.595 ± 0.125 | 0.716 ± 0.105 | 0.914 ± 0.107 | 0.996 ± 0.007 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.683 ± 0.089 | 0.723 ± 0.206 | 0.760 ± 0.081 | 0.830 ± 0.161 | 0.938 ± 0.051 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.668 ± 0.052 | 0.669 ± 0.135 | 0.738 ± 0.103 | 0.820 ± 0.140 | 0.923 ± 0.061 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X1Z2> | +19.63 | -0.000 | +0.090 |
| <X4Z5> | +18.79 | +0.000 | +0.145 |
| <Z2X3> | +7.74 | -0.000 | +0.036 |
| <Z3X4> | +7.27 | -0.000 | +0.131 |
| <Z4X5> | -6.33 | -0.000 | -0.056 |
| <Z3Z4> | +4.44 | +0.375 | +0.863 |
| <Z2Z3> | +4.43 | +0.374 | +0.870 |
| <Z4Z5> | +4.36 | +0.374 | +0.859 |
| <Z5Z6> | +4.26 | +0.369 | +0.859 |
| <Z1Z2> | +4.25 | +0.369 | +0.855 |
| <X7Z0> | -4.23 | -0.000 | -0.025 |
| <X3X4> | -4.15 | +0.843 | +0.205 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

