# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 7161 samples labelled 0, 1238 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.935, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.832, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.759 | 0.923 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.594 | 0.756 | 0.925 | 0.972 | 0.987 | 0.990 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.821 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 | 0.553 | 0.666 | 0.858 | 0.988 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 | 0.619 | 0.757 | 0.891 | 0.934 | 0.946 |
| QAE++ full score [as designed: clean training set] | 0.589 | 0.614 | 0.620 | 0.627 | 0.664 | 0.674 |
| QAE++ fidelity only [as designed: clean training set] | 0.631 | 0.704 | 0.728 | 0.735 | 0.738 | 0.740 |
| QAE++ full score [poisoned training set] | 0.588 | 0.592 | 0.582 | 0.605 | 0.634 | 0.646 |
| QAE++ fidelity only [poisoned training set] | 0.604 | 0.665 | 0.682 | 0.689 | 0.690 | 0.691 |
| QAE++ full score [trusted set only] | 0.841 | 0.867 | 0.907 | 0.955 | 0.973 | 0.978 |
| QAE++ fidelity only [trusted set only] | 0.907 | 0.990 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.585 | 0.732 | 0.856 | 0.938 | 0.966 | 0.975 |
| QSentry-PCA (best d,K) | 0.487 | 0.702 | 0.871 | 0.939 | 0.961 | 0.966 |
| Spectral signature | 0.492 | 0.546 | 0.696 | 0.811 | 0.843 | 0.865 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.26 / 0.38 | 0.65 / 0.69 | 0.99 / 0.86 | 1.00 / 0.90 | 1.00 / 0.88 | 1.00 / 0.79 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.30 / 0.42 | 0.68 / 0.71 | 0.86 / 0.79 | 0.94 / 0.81 | 0.95 / 0.82 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.37 / 0.47 | 0.95 / 0.88 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.85 | 1.00 / 0.78 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.11 | 0.07 / 0.13 | 0.15 / 0.23 | 0.45 / 0.52 | 0.93 / 0.87 | 1.00 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.10 | 0.14 / 0.26 | 0.27 / 0.40 | 0.56 / 0.64 | 0.71 / 0.72 | 0.72 / 0.73 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.10 | 0.06 / 0.13 | 0.04 / 0.11 | 0.03 / 0.04 | 0.03 / 0.05 | 0.03 / 0.05 |
| QAE++ fidelity only [as designed: clean training set] | 0.10 / 0.10 | 0.10 / 0.14 | 0.11 / 0.16 | 0.12 / 0.17 | 0.12 / 0.18 | 0.12 / 0.17 |
| QAE++ full score [poisoned training set] | 0.05 / 0.06 | 0.06 / 0.09 | 0.04 / 0.05 | 0.03 / 0.06 | 0.04 / 0.09 | 0.04 / 0.11 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.07 | 0.07 / 0.10 | 0.07 / 0.10 | 0.06 / 0.09 | 0.07 / 0.12 | 0.07 / 0.11 |
| QAE++ full score [trusted set only] | 0.16 / 0.16 | 0.15 / 0.22 | 0.22 / 0.30 | 0.49 / 0.80 | 0.97 / 0.85 | 1.00 / 0.85 |
| QAE++ fidelity only [trusted set only] | 0.64 / 0.71 | 0.95 / 0.90 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.94 | 1.00 / 0.93 |
| QSentry-ICA (best d,K) | 0.06 / 0.31 | 0.22 / 0.42 | 0.44 / 0.58 | 0.74 / 0.73 | 0.85 / 0.81 | 0.88 / 0.85 |
| QSentry-PCA (best d,K) | 0.05 / 0.25 | 0.18 / 0.39 | 0.49 / 0.60 | 0.73 / 0.72 | 0.81 / 0.79 | 0.83 / 0.80 |
| Spectral signature | 0.04 / 0.20 | 0.08 / 0.25 | 0.27 / 0.41 | 0.47 / 0.53 | 0.57 / 0.58 | 0.64 / 0.60 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.759 ± 0.040 | 0.919 ± 0.019 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.555 ± 0.061 | 0.779 ± 0.064 | 0.916 ± 0.037 | 0.971 ± 0.006 | 0.988 ± 0.004 | 0.989 ± 0.006 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.807 ± 0.027 | 0.986 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.499 ± 0.043 | 0.509 ± 0.072 | 0.656 ± 0.041 | 0.875 ± 0.029 | 0.989 ± 0.000 | 0.999 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.526 ± 0.089 | 0.577 ± 0.089 | 0.790 ± 0.057 | 0.902 ± 0.046 | 0.951 ± 0.025 | 0.956 ± 0.017 |
| QAE++ full score [as designed: clean training set] | 0.609 ± 0.064 | 0.595 ± 0.025 | 0.594 ± 0.026 | 0.647 ± 0.019 | 0.677 ± 0.013 | 0.683 ± 0.010 |
| QAE++ fidelity only [as designed: clean training set] | 0.624 ± 0.045 | 0.691 ± 0.033 | 0.717 ± 0.021 | 0.725 ± 0.014 | 0.723 ± 0.008 | 0.723 ± 0.009 |
| QAE++ full score [poisoned training set] | 0.610 ± 0.028 | 0.603 ± 0.026 | 0.603 ± 0.037 | 0.594 ± 0.033 | 0.658 ± 0.018 | 0.660 ± 0.015 |
| QAE++ fidelity only [poisoned training set] | 0.600 ± 0.030 | 0.652 ± 0.030 | 0.690 ± 0.017 | 0.679 ± 0.022 | 0.681 ± 0.014 | 0.681 ± 0.012 |
| QAE++ full score [trusted set only] | 0.849 ± 0.031 | 0.891 ± 0.015 | 0.907 ± 0.011 | 0.961 ± 0.006 | 0.976 ± 0.004 | 0.983 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.880 ± 0.039 | 0.986 ± 0.006 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.640 ± 0.095 | 0.664 ± 0.046 | 0.787 ± 0.114 | 0.886 ± 0.084 | 0.891 ± 0.045 | 0.902 ± 0.035 |
| QSentry-PCA (best d,K) | 0.594 ± 0.094 | 0.667 ± 0.042 | 0.674 ± 0.132 | 0.856 ± 0.103 | 0.902 ± 0.025 | 0.915 ± 0.014 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -10.95 | +0.848 | -0.025 |
| <Y3> | +9.33 | +0.000 | +0.492 |
| <Y7> | -9.07 | +0.000 | -0.456 |
| <X5Z6> | +6.82 | +0.029 | +0.356 |
| <X2X3> | -6.76 | +0.486 | -0.136 |
| <Z4Y5> | +6.33 | +0.000 | +0.398 |
| <Z3X4> | -4.69 | -0.001 | -0.164 |
| <X2Z3> | -4.48 | +0.009 | -0.338 |
| <X6Z7> | -4.37 | +0.003 | -0.199 |
| <Z2Z3> | -4.19 | +0.165 | -0.182 |
| <Y1> | +3.98 | +0.000 | +0.102 |
| <Y2Y3> | -3.65 | +0.131 | -0.234 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

