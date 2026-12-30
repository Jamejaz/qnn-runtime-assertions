# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.902, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.907, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.987, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.552 | 0.670 | 0.865 | 0.961 | 0.993 | 0.997 |
| Shadow, input state, Z only + IF  [ablation] | 0.553 | 0.691 | 0.814 | 0.907 | 0.942 | 0.955 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.557 | 0.701 | 0.845 | 0.922 | 0.951 | 0.983 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.533 | 0.566 | 0.738 | 0.926 | 0.971 |
| Readout (Z, model output) + IF  [reference-set control] | 0.511 | 0.584 | 0.691 | 0.789 | 0.859 | 0.872 |
| QAE++ full score [as designed: clean training set] | 0.690 | 0.777 | 0.851 | 0.931 | 0.963 | 0.976 |
| QAE++ fidelity only [as designed: clean training set] | 0.721 | 0.883 | 0.969 | 0.986 | 0.989 | 0.991 |
| QAE++ full score [poisoned training set] | 0.608 | 0.663 | 0.728 | 0.818 | 0.859 | 0.877 |
| QAE++ fidelity only [poisoned training set] | 0.623 | 0.723 | 0.821 | 0.867 | 0.882 | 0.888 |
| QAE++ full score [trusted set only] | 0.654 | 0.724 | 0.799 | 0.880 | 0.911 | 0.922 |
| QAE++ fidelity only [trusted set only] | 0.679 | 0.807 | 0.896 | 0.924 | 0.931 | 0.933 |
| QSentry-ICA (best d,K) | 0.569 | 0.662 | 0.776 | 0.877 | 0.894 | 0.878 |
| QSentry-PCA (best d,K) | 0.512 | 0.673 | 0.789 | 0.865 | 0.891 | 0.895 |
| Spectral signature | 0.484 | 0.498 | 0.587 | 0.641 | 0.674 | 0.677 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.19 / 0.32 | 0.48 / 0.64 | 0.78 / 0.83 | 0.97 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.09 | 0.23 / 0.40 | 0.37 / 0.58 | 0.58 / 0.74 | 0.70 / 0.80 | 0.74 / 0.83 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.17 | 0.20 / 0.32 | 0.38 / 0.58 | 0.58 / 0.72 | 0.71 / 0.79 | 0.91 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.14 | 0.06 / 0.10 | 0.08 / 0.11 | 0.21 / 0.27 | 0.59 / 0.76 | 0.83 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.06 | 0.11 / 0.15 | 0.21 / 0.36 | 0.30 / 0.46 | 0.46 / 0.64 | 0.45 / 0.65 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.12 | 0.10 / 0.17 | 0.15 / 0.22 | 0.36 / 0.54 | 0.66 / 0.89 | 0.89 / 0.90 |
| QAE++ fidelity only [as designed: clean training set] | 0.29 / 0.41 | 0.52 / 0.69 | 0.82 / 0.85 | 0.96 / 0.89 | 0.99 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.07 / 0.11 | 0.07 / 0.14 | 0.09 / 0.15 | 0.15 / 0.31 | 0.23 / 0.37 | 0.30 / 0.56 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.16 | 0.21 / 0.24 | 0.30 / 0.35 | 0.37 / 0.48 | 0.38 / 0.47 | 0.39 / 0.43 |
| QAE++ full score [trusted set only] | 0.07 / 0.22 | 0.07 / 0.13 | 0.12 / 0.22 | 0.22 / 0.24 | 0.44 / 0.68 | 0.51 / 0.66 |
| QAE++ fidelity only [trusted set only] | 0.20 / 0.22 | 0.36 / 0.39 | 0.50 / 0.63 | 0.59 / 0.68 | 0.59 / 0.69 | 0.58 / 0.68 |
| QSentry-ICA (best d,K) | 0.08 / 0.41 | 0.14 / 0.48 | 0.34 / 0.60 | 0.59 / 0.73 | 0.67 / 0.76 | 0.69 / 0.76 |
| QSentry-PCA (best d,K) | 0.05 / 0.38 | 0.17 / 0.48 | 0.36 / 0.61 | 0.57 / 0.72 | 0.65 / 0.76 | 0.68 / 0.76 |
| Spectral signature | 0.04 / 0.35 | 0.06 / 0.35 | 0.12 / 0.42 | 0.18 / 0.47 | 0.26 / 0.49 | 0.25 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.551 ± 0.050 | 0.682 ± 0.102 | 0.863 ± 0.061 | 0.961 ± 0.016 | 0.991 ± 0.003 | 0.997 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.527 ± 0.034 | 0.672 ± 0.045 | 0.760 ± 0.048 | 0.885 ± 0.025 | 0.937 ± 0.032 | 0.955 ± 0.018 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.563 ± 0.091 | 0.711 ± 0.078 | 0.848 ± 0.036 | 0.914 ± 0.017 | 0.949 ± 0.013 | 0.983 ± 0.008 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.512 ± 0.051 | 0.477 ± 0.050 | 0.552 ± 0.041 | 0.715 ± 0.033 | 0.917 ± 0.025 | 0.976 ± 0.005 |
| Readout (Z, model output) + IF  [reference-set control] | 0.527 ± 0.089 | 0.582 ± 0.052 | 0.673 ± 0.033 | 0.804 ± 0.045 | 0.854 ± 0.043 | 0.877 ± 0.035 |
| QAE++ full score [as designed: clean training set] | 0.689 ± 0.039 | 0.773 ± 0.030 | 0.850 ± 0.013 | 0.932 ± 0.014 | 0.972 ± 0.003 | 0.983 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.708 ± 0.029 | 0.876 ± 0.032 | 0.967 ± 0.016 | 0.989 ± 0.003 | 0.993 ± 0.001 | 0.995 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.617 ± 0.043 | 0.633 ± 0.016 | 0.719 ± 0.022 | 0.830 ± 0.026 | 0.870 ± 0.031 | 0.882 ± 0.020 |
| QAE++ fidelity only [poisoned training set] | 0.629 ± 0.042 | 0.711 ± 0.040 | 0.799 ± 0.026 | 0.855 ± 0.016 | 0.872 ± 0.019 | 0.877 ± 0.017 |
| QAE++ full score [trusted set only] | 0.695 ± 0.049 | 0.725 ± 0.041 | 0.803 ± 0.034 | 0.888 ± 0.020 | 0.926 ± 0.015 | 0.934 ± 0.016 |
| QAE++ fidelity only [trusted set only] | 0.689 ± 0.043 | 0.801 ± 0.024 | 0.892 ± 0.029 | 0.925 ± 0.030 | 0.936 ± 0.014 | 0.939 ± 0.018 |
| QSentry-ICA (best d,K) | 0.582 ± 0.095 | 0.666 ± 0.034 | 0.743 ± 0.055 | 0.764 ± 0.053 | 0.687 ± 0.066 | 0.762 ± 0.033 |
| QSentry-PCA (best d,K) | 0.565 ± 0.082 | 0.627 ± 0.058 | 0.675 ± 0.056 | 0.583 ± 0.036 | 0.589 ± 0.101 | 0.551 ± 0.088 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.994.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +6.01 | -0.001 | +0.307 |
| <Z4X5> | -3.25 | -0.031 | -0.250 |
| <X3> | -2.69 | +0.848 | +0.686 |
| <X3Z4> | -2.34 | -0.020 | -0.347 |
| <X5Z6> | +2.25 | +0.029 | +0.196 |
| <Y3Y4> | -2.22 | +0.022 | -0.132 |
| <Z5> | +1.78 | -0.079 | +0.233 |
| <Z4> | -1.70 | -0.040 | -0.247 |
| <Z7Z0> | +1.67 | +0.001 | +0.151 |
| <X0Z1> | +1.55 | -0.106 | +0.121 |
| <X3X4> | -1.53 | +0.222 | +0.036 |
| <X4> | -1.41 | +0.224 | +0.050 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

