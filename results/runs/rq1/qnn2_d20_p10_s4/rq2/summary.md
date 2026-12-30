# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.699, "acc_original": 0.99}, "6": {"acc_reconstruction": 0.925, "acc_original": 0.99}, "7": {"acc_reconstruction": 0.987, "acc_original": 0.99}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.705 | 0.947 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.584 | 0.746 | 0.872 | 0.954 | 0.970 | 0.981 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.793 | 0.955 | 0.999 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.507 | 0.515 | 0.670 | 0.866 | 0.967 | 0.994 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 | 0.571 | 0.662 | 0.801 | 0.856 | 0.887 |
| QAE++ full score [as designed: clean training set] | 0.741 | 0.812 | 0.857 | 0.922 | 0.945 | 0.953 |
| QAE++ fidelity only [as designed: clean training set] | 0.798 | 0.939 | 0.986 | 0.995 | 0.997 | 0.997 |
| QAE++ full score [poisoned training set] | 0.748 | 0.817 | 0.871 | 0.938 | 0.969 | 0.977 |
| QAE++ fidelity only [poisoned training set] | 0.806 | 0.956 | 0.998 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.765 | 0.837 | 0.873 | 0.933 | 0.961 | 0.969 |
| QAE++ fidelity only [trusted set only] | 0.823 | 0.962 | 0.996 | 0.998 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.526 | 0.621 | 0.760 | 0.855 | 0.884 | 0.894 |
| QSentry-PCA (best d,K) | 0.514 | 0.656 | 0.784 | 0.846 | 0.870 | 0.872 |
| Spectral signature | 0.481 | 0.534 | 0.593 | 0.634 | 0.661 | 0.670 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.22 / 0.26 | 0.74 / 0.81 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.11 | 0.27 / 0.44 | 0.46 / 0.58 | 0.71 / 0.82 | 0.81 / 0.85 | 0.91 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.35 / 0.49 | 0.77 / 0.83 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.09 | 0.06 / 0.18 | 0.14 / 0.21 | 0.45 / 0.55 | 0.80 / 0.85 | 0.99 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.09 / 0.14 | 0.19 / 0.32 | 0.35 / 0.51 | 0.45 / 0.60 | 0.52 / 0.66 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.21 | 0.08 / 0.15 | 0.07 / 0.15 | 0.09 / 0.35 | 0.32 / 0.89 | 0.63 / 0.90 |
| QAE++ fidelity only [as designed: clean training set] | 0.37 / 0.41 | 0.72 / 0.78 | 0.93 / 0.91 | 0.99 / 0.94 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.09 / 0.16 | 0.07 / 0.17 | 0.09 / 0.17 | 0.12 / 0.88 | 1.00 / 0.87 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.41 / 0.34 | 0.80 / 0.83 | 0.99 / 0.94 | 1.00 / 0.90 | 1.00 / 0.92 | 1.00 / 0.92 |
| QAE++ full score [trusted set only] | 0.09 / 0.42 | 0.10 / 0.18 | 0.12 / 0.29 | 0.14 / 0.82 | 0.89 / 0.92 | 0.99 / 0.93 |
| QAE++ fidelity only [trusted set only] | 0.45 / 0.62 | 0.82 / 0.84 | 0.99 / 0.94 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.06 / 0.39 | 0.08 / 0.47 | 0.21 / 0.58 | 0.48 / 0.68 | 0.56 / 0.73 | 0.62 / 0.74 |
| QSentry-PCA (best d,K) | 0.05 / 0.38 | 0.13 / 0.45 | 0.26 / 0.59 | 0.37 / 0.66 | 0.42 / 0.69 | 0.54 / 0.71 |
| Spectral signature | 0.04 / 0.34 | 0.08 / 0.38 | 0.13 / 0.43 | 0.19 / 0.47 | 0.22 / 0.48 | 0.24 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.674 ± 0.042 | 0.950 ± 0.021 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.575 ± 0.050 | 0.790 ± 0.040 | 0.884 ± 0.015 | 0.952 ± 0.010 | 0.957 ± 0.010 | 0.978 ± 0.005 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.798 ± 0.052 | 0.956 ± 0.013 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.559 ± 0.057 | 0.538 ± 0.067 | 0.661 ± 0.074 | 0.861 ± 0.045 | 0.968 ± 0.003 | 0.995 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.535 ± 0.060 | 0.562 ± 0.100 | 0.674 ± 0.043 | 0.785 ± 0.089 | 0.883 ± 0.017 | 0.901 ± 0.032 |
| QAE++ full score [as designed: clean training set] | 0.744 ± 0.051 | 0.815 ± 0.024 | 0.878 ± 0.010 | 0.920 ± 0.007 | 0.961 ± 0.002 | 0.974 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.784 ± 0.038 | 0.923 ± 0.034 | 0.991 ± 0.004 | 0.997 ± 0.002 | 0.998 ± 0.001 | 0.998 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.734 ± 0.047 | 0.824 ± 0.039 | 0.876 ± 0.006 | 0.948 ± 0.003 | 0.977 ± 0.001 | 0.982 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.783 ± 0.038 | 0.952 ± 0.028 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.759 ± 0.041 | 0.825 ± 0.019 | 0.888 ± 0.013 | 0.934 ± 0.004 | 0.976 ± 0.001 | 0.983 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.792 ± 0.036 | 0.953 ± 0.022 | 0.993 ± 0.003 | 0.998 ± 0.002 | 0.999 ± 0.000 | 0.999 ± 0.001 |
| QSentry-ICA (best d,K) | 0.589 ± 0.059 | 0.637 ± 0.031 | 0.662 ± 0.104 | 0.775 ± 0.065 | 0.747 ± 0.068 | 0.776 ± 0.036 |
| QSentry-PCA (best d,K) | 0.534 ± 0.081 | 0.627 ± 0.055 | 0.603 ± 0.157 | 0.768 ± 0.083 | 0.778 ± 0.077 | 0.808 ± 0.058 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | -14.51 | +0.000 | -0.623 |
| <X3> | -7.28 | +0.848 | +0.400 |
| <X4Y5> | -7.27 | +0.000 | -0.336 |
| <X6X7> | -6.77 | +0.494 | -0.132 |
| <X6> | -5.72 | +0.444 | -0.127 |
| <X2Y3> | -5.64 | +0.000 | -0.363 |
| <Y7> | +5.14 | +0.000 | +0.078 |
| <Y6Y7> | -3.70 | +0.176 | -0.101 |
| <Z0X1> | +3.66 | -0.053 | +0.326 |
| <Y5Z6> | -3.54 | +0.000 | -0.539 |
| <Z4Y5> | +3.34 | +0.000 | +0.488 |
| <Z0Y1> | +3.22 | +0.000 | +0.112 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

