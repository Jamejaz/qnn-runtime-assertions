# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.937, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.926, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.673 | 0.901 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.548 | 0.679 | 0.814 | 0.923 | 0.960 | 0.971 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.674 | 0.884 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.493 | 0.537 | 0.625 | 0.867 | 0.975 | 0.993 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 | 0.561 | 0.677 | 0.829 | 0.889 | 0.913 |
| QAE++ full score [as designed: clean training set] | 0.698 | 0.760 | 0.829 | 0.914 | 0.946 | 0.956 |
| QAE++ fidelity only [as designed: clean training set] | 0.756 | 0.910 | 0.978 | 0.992 | 0.994 | 0.995 |
| QAE++ full score [poisoned training set] | 0.728 | 0.764 | 0.793 | 0.871 | 0.924 | 0.937 |
| QAE++ fidelity only [poisoned training set] | 0.784 | 0.915 | 0.974 | 0.989 | 0.992 | 0.993 |
| QAE++ full score [trusted set only] | 0.749 | 0.802 | 0.862 | 0.941 | 0.963 | 0.972 |
| QAE++ fidelity only [trusted set only] | 0.810 | 0.954 | 0.995 | 0.998 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.549 | 0.681 | 0.792 | 0.861 | 0.934 | 0.941 |
| QSentry-PCA (best d,K) | 0.503 | 0.512 | 0.725 | 0.869 | 0.899 | 0.919 |
| Spectral signature | 0.480 | 0.514 | 0.592 | 0.641 | 0.657 | 0.669 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.16 / 0.30 | 0.60 / 0.73 | 0.98 / 0.93 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.08 | 0.19 / 0.39 | 0.34 / 0.48 | 0.60 / 0.74 | 0.75 / 0.83 | 0.82 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.20 | 0.53 / 0.62 | 0.98 / 0.91 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.13 | 0.06 / 0.19 | 0.10 / 0.14 | 0.44 / 0.65 | 0.86 / 0.88 | 0.98 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.08 / 0.16 | 0.16 / 0.30 | 0.37 / 0.54 | 0.48 / 0.67 | 0.56 / 0.73 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.12 | 0.07 / 0.17 | 0.08 / 0.12 | 0.07 / 0.53 | 0.40 / 0.77 | 0.79 / 0.90 |
| QAE++ fidelity only [as designed: clean training set] | 0.32 / 0.48 | 0.60 / 0.68 | 0.89 / 0.89 | 0.98 / 0.89 | 0.99 / 0.89 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.09 / 0.11 | 0.09 / 0.16 | 0.06 / 0.13 | 0.04 / 0.10 | 0.11 / 0.83 | 0.26 / 0.86 |
| QAE++ fidelity only [poisoned training set] | 0.30 / 0.33 | 0.61 / 0.71 | 0.86 / 0.87 | 0.96 / 0.91 | 0.98 / 0.92 | 0.99 / 0.90 |
| QAE++ full score [trusted set only] | 0.10 / 0.27 | 0.08 / 0.16 | 0.08 / 0.16 | 0.19 / 0.83 | 0.96 / 0.89 | 1.00 / 0.90 |
| QAE++ fidelity only [trusted set only] | 0.42 / 0.58 | 0.77 / 0.81 | 0.98 / 0.91 | 1.00 / 0.86 | 1.00 / 0.89 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.06 / 0.41 | 0.15 / 0.48 | 0.27 / 0.60 | 0.37 / 0.68 | 0.63 / 0.78 | 0.67 / 0.80 |
| QSentry-PCA (best d,K) | 0.04 / 0.37 | 0.05 / 0.37 | 0.24 / 0.52 | 0.43 / 0.68 | 0.50 / 0.72 | 0.56 / 0.75 |
| Spectral signature | 0.04 / 0.33 | 0.06 / 0.36 | 0.14 / 0.43 | 0.21 / 0.47 | 0.24 / 0.48 | 0.25 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.652 ± 0.028 | 0.905 ± 0.034 | 0.996 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.566 ± 0.051 | 0.692 ± 0.068 | 0.846 ± 0.036 | 0.932 ± 0.013 | 0.966 ± 0.004 | 0.978 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.669 ± 0.065 | 0.896 ± 0.024 | 0.991 ± 0.004 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 ± 0.051 | 0.544 ± 0.057 | 0.608 ± 0.047 | 0.848 ± 0.037 | 0.978 ± 0.011 | 0.993 ± 0.005 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 ± 0.046 | 0.542 ± 0.036 | 0.701 ± 0.036 | 0.820 ± 0.035 | 0.873 ± 0.024 | 0.905 ± 0.024 |
| QAE++ full score [as designed: clean training set] | 0.665 ± 0.055 | 0.731 ± 0.025 | 0.819 ± 0.016 | 0.925 ± 0.004 | 0.963 ± 0.003 | 0.962 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.728 ± 0.050 | 0.902 ± 0.034 | 0.979 ± 0.009 | 0.995 ± 0.003 | 0.998 ± 0.001 | 0.998 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.694 ± 0.041 | 0.756 ± 0.040 | 0.815 ± 0.029 | 0.883 ± 0.006 | 0.934 ± 0.005 | 0.942 ± 0.004 |
| QAE++ fidelity only [poisoned training set] | 0.757 ± 0.055 | 0.901 ± 0.021 | 0.977 ± 0.010 | 0.990 ± 0.003 | 0.994 ± 0.003 | 0.993 ± 0.002 |
| QAE++ full score [trusted set only] | 0.763 ± 0.023 | 0.814 ± 0.030 | 0.865 ± 0.006 | 0.933 ± 0.003 | 0.972 ± 0.001 | 0.971 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.791 ± 0.042 | 0.945 ± 0.026 | 0.997 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.581 ± 0.074 | 0.602 ± 0.045 | 0.691 ± 0.058 | 0.747 ± 0.074 | 0.755 ± 0.026 | 0.765 ± 0.079 |
| QSentry-PCA (best d,K) | 0.562 ± 0.033 | 0.637 ± 0.055 | 0.613 ± 0.060 | 0.741 ± 0.066 | 0.707 ± 0.080 | 0.761 ± 0.091 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.989.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y4Z5> | -11.19 | +0.000 | -0.111 |
| <X5Z6> | +6.05 | +0.029 | +0.263 |
| <X4Z5> | +5.36 | -0.096 | +0.474 |
| <X6X7> | -5.27 | +0.494 | +0.041 |
| <Y5Z6> | +4.94 | +0.000 | +0.303 |
| <X6> | -4.55 | +0.444 | -0.062 |
| <Y5X6> | -4.42 | +0.000 | -0.122 |
| <Y7> | +4.33 | +0.000 | +0.183 |
| <X2> | -3.96 | +0.465 | +0.083 |
| <X7> | -3.95 | +0.818 | +0.500 |
| <Y2X3> | -3.89 | +0.000 | -0.312 |
| <Z3Y4> | -3.28 | +0.000 | -0.026 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

