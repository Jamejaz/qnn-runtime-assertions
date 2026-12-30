# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.897, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.903, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.958, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.801 | 0.919 | 0.983 | 0.996 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.594 | 0.836 | 0.954 | 0.993 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.870 | 0.929 | 0.987 | 0.998 | 0.999 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.526 | 0.578 | 0.756 | 0.914 | 0.982 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.546 | 0.587 | 0.700 | 0.934 | 0.991 | 0.991 |
| QAE++ full score [as designed: clean training set] | 0.503 | 0.533 | 0.579 | 0.648 | 0.666 | 0.822 |
| QAE++ fidelity only [as designed: clean training set] | 0.514 | 0.541 | 0.613 | 0.747 | 0.847 | 0.907 |
| QAE++ full score [poisoned training set] | 0.533 | 0.605 | 0.691 | 0.763 | 0.786 | 0.933 |
| QAE++ fidelity only [poisoned training set] | 0.535 | 0.610 | 0.734 | 0.860 | 0.936 | 0.970 |
| QAE++ full score [trusted set only] | 0.633 | 0.756 | 0.827 | 0.836 | 0.791 | 0.864 |
| QAE++ fidelity only [trusted set only] | 0.626 | 0.771 | 0.879 | 0.949 | 0.986 | 1.000 |
| QSentry-ICA (best d,K) | 0.555 | 0.717 | 0.875 | 0.968 | 0.993 | 1.000 |
| QSentry-PCA (best d,K) | 0.563 | 0.682 | 0.865 | 0.974 | 0.992 | 1.000 |
| Spectral signature | 0.486 | 0.574 | 0.742 | 0.902 | 0.956 | 0.987 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.44 / 0.52 | 0.78 / 0.74 | 0.92 / 0.79 | 0.98 / 0.88 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.20 | 0.53 / 0.59 | 0.83 / 0.78 | 0.96 / 0.82 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.61 / 0.62 | 0.80 / 0.76 | 0.94 / 0.88 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.13 | 0.08 / 0.13 | 0.33 / 0.37 | 0.74 / 0.74 | 0.93 / 0.82 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.06 | 0.09 / 0.13 | 0.21 / 0.29 | 0.74 / 0.73 | 0.96 / 0.84 | 1.00 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.09 | 0.07 / 0.07 | 0.04 / 0.08 | 0.06 / 0.12 | 0.04 / 0.13 | 0.20 / 0.11 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.07 | 0.13 / 0.18 | 0.20 / 0.19 | 0.35 / 0.39 | 0.57 / 0.63 | 0.75 / 0.75 |
| QAE++ full score [poisoned training set] | 0.10 / 0.19 | 0.12 / 0.12 | 0.07 / 0.13 | 0.06 / 0.17 | 0.05 / 0.05 | 0.22 / 0.32 |
| QAE++ fidelity only [poisoned training set] | 0.12 / 0.16 | 0.18 / 0.14 | 0.31 / 0.32 | 0.62 / 0.67 | 0.76 / 0.73 | 0.86 / 0.83 |
| QAE++ full score [trusted set only] | 0.31 / 0.39 | 0.56 / 0.60 | 0.15 / 0.63 | 0.05 / 0.16 | 0.07 / 0.10 | 0.09 / 0.09 |
| QAE++ fidelity only [trusted set only] | 0.29 / 0.40 | 0.57 / 0.68 | 0.78 / 0.77 | 0.86 / 0.87 | 0.94 / 0.88 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.28 | 0.17 / 0.38 | 0.50 / 0.58 | 0.87 / 0.85 | 0.96 / 0.91 | 1.00 / 0.78 |
| QSentry-PCA (best d,K) | 0.05 / 0.29 | 0.15 / 0.37 | 0.48 / 0.55 | 0.88 / 0.84 | 0.96 / 0.92 | 1.00 / 0.99 |
| Spectral signature | 0.06 / 0.19 | 0.11 / 0.26 | 0.33 / 0.44 | 0.72 / 0.66 | 0.87 / 0.72 | 0.96 / 0.77 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.844 ± 0.148 | 0.888 ± 0.135 | 0.961 ± 0.106 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.569 ± 0.122 | 0.820 ± 0.139 | 0.969 ± 0.056 | 0.991 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.804 ± 0.214 | 0.931 ± 0.077 | 0.992 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.570 ± 0.098 | 0.548 ± 0.100 | 0.802 ± 0.053 | 0.922 ± 0.085 | 0.989 ± 0.025 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.592 ± 0.097 | 0.639 ± 0.157 | 0.756 ± 0.116 | 0.920 ± 0.070 | 0.981 ± 0.052 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.473 ± 0.052 | 0.588 ± 0.112 | 0.644 ± 0.137 | 0.716 ± 0.160 | 0.730 ± 0.063 | 0.888 ± 0.047 |
| QAE++ fidelity only [as designed: clean training set] | 0.495 ± 0.000 | 0.570 ± 0.104 | 0.620 ± 0.070 | 0.734 ± 0.120 | 0.794 ± 0.176 | 0.919 ± 0.102 |
| QAE++ full score [poisoned training set] | 0.545 ± 0.105 | 0.621 ± 0.197 | 0.725 ± 0.224 | 0.748 ± 0.096 | 0.783 ± 0.075 | 0.945 ± 0.014 |
| QAE++ fidelity only [poisoned training set] | 0.550 ± 0.111 | 0.591 ± 0.138 | 0.749 ± 0.225 | 0.869 ± 0.096 | 0.957 ± 0.074 | 0.971 ± 0.053 |
| QAE++ full score [trusted set only] | 0.580 ± 0.138 | 0.712 ± 0.151 | 0.811 ± 0.201 | 0.871 ± 0.111 | 0.858 ± 0.089 | 0.898 ± 0.023 |
| QAE++ fidelity only [trusted set only] | 0.575 ± 0.104 | 0.696 ± 0.125 | 0.853 ± 0.209 | 0.970 ± 0.073 | 0.998 ± 0.003 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.666 ± 0.095 | 0.692 ± 0.133 | 0.784 ± 0.099 | 0.830 ± 0.085 | 0.983 ± 0.031 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.655 ± 0.127 | 0.592 ± 0.142 | 0.799 ± 0.109 | 0.902 ± 0.070 | 0.987 ± 0.023 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X1Z2> | +22.24 | -0.000 | +0.030 |
| <X4Z5> | +19.07 | +0.000 | +0.046 |
| <Z3X4> | +7.36 | -0.000 | +0.041 |
| <Z4X5> | -6.45 | -0.000 | -0.019 |
| <Z2X3> | +5.15 | -0.000 | +0.011 |
| <Z3Z4> | +4.49 | +0.375 | +0.873 |
| <Z2Z3> | +4.44 | +0.374 | +0.871 |
| <Z4Z5> | +4.44 | +0.374 | +0.870 |
| <Z0X1> | +4.31 | -0.000 | +0.024 |
| <Z5Z6> | +4.25 | +0.369 | +0.859 |
| <Z1Z2> | +4.25 | +0.369 | +0.859 |
| <X3X4> | -4.13 | +0.843 | +0.203 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

