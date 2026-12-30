# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.895, "acc_original": 0.987}, "6": {"acc_reconstruction": 0.948, "acc_original": 0.987}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.987}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.721 | 0.915 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.608 | 0.803 | 0.963 | 0.989 | 0.996 | 0.994 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.704 | 0.932 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.536 | 0.547 | 0.765 | 0.912 | 0.993 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 | 0.548 | 0.641 | 0.743 | 0.762 | 0.802 |
| QAE++ full score [as designed: clean training set] | 0.778 | 0.834 | 0.873 | 0.941 | 0.969 | 0.977 |
| QAE++ fidelity only [as designed: clean training set] | 0.838 | 0.973 | 0.998 | 0.999 | 0.999 | 0.999 |
| QAE++ full score [poisoned training set] | 0.714 | 0.770 | 0.820 | 0.894 | 0.926 | 0.937 |
| QAE++ fidelity only [poisoned training set] | 0.757 | 0.911 | 0.976 | 0.987 | 0.989 | 0.990 |
| QAE++ full score [trusted set only] | 0.777 | 0.834 | 0.882 | 0.944 | 0.963 | 0.970 |
| QAE++ fidelity only [trusted set only] | 0.826 | 0.959 | 0.992 | 0.996 | 0.997 | 0.997 |
| QSentry-ICA (best d,K) | 0.523 | 0.671 | 0.837 | 0.931 | 0.948 | 0.960 |
| QSentry-PCA (best d,K) | 0.571 | 0.681 | 0.488 | 0.900 | 0.940 | 0.954 |
| Spectral signature | 0.495 | 0.485 | 0.508 | 0.578 | 0.591 | 0.603 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.21 / 0.31 | 0.67 / 0.75 | 0.99 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.14 | 0.36 / 0.55 | 0.80 / 0.85 | 0.96 / 0.89 | 0.99 / 0.90 | 0.99 / 0.88 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.21 / 0.37 | 0.70 / 0.78 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.18 | 0.06 / 0.15 | 0.25 / 0.47 | 0.59 / 0.74 | 0.98 / 0.91 | 1.00 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.07 / 0.12 | 0.14 / 0.15 | 0.23 / 0.35 | 0.22 / 0.43 | 0.27 / 0.44 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.12 | 0.08 / 0.18 | 0.11 / 0.18 | 0.19 / 0.23 | 1.00 / 0.92 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.53 / 0.65 | 0.87 / 0.88 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.09 / 0.16 | 0.07 / 0.17 | 0.05 / 0.10 | 0.04 / 0.05 | 0.05 / 0.06 | 0.22 / 0.09 |
| QAE++ fidelity only [poisoned training set] | 0.29 / 0.34 | 0.58 / 0.70 | 0.87 / 0.87 | 0.97 / 0.93 | 0.99 / 0.93 | 1.00 / 0.94 |
| QAE++ full score [trusted set only] | 0.13 / 0.14 | 0.09 / 0.10 | 0.11 / 0.22 | 0.28 / 0.51 | 0.91 / 0.85 | 1.00 / 0.92 |
| QAE++ fidelity only [trusted set only] | 0.42 / 0.47 | 0.78 / 0.78 | 0.99 / 0.94 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.95 |
| QSentry-ICA (best d,K) | 0.05 / 0.39 | 0.12 / 0.50 | 0.44 / 0.66 | 0.76 / 0.81 | 0.83 / 0.85 | 0.86 / 0.87 |
| QSentry-PCA (best d,K) | 0.08 / 0.38 | 0.17 / 0.48 | 0.02 / 0.26 | 0.59 / 0.74 | 0.78 / 0.82 | 0.84 / 0.86 |
| Spectral signature | 0.03 / 0.36 | 0.03 / 0.35 | 0.04 / 0.36 | 0.04 / 0.43 | 0.03 / 0.44 | 0.03 / 0.45 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.718 ± 0.048 | 0.901 ± 0.032 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.576 ± 0.042 | 0.788 ± 0.062 | 0.946 ± 0.016 | 0.990 ± 0.001 | 0.995 ± 0.002 | 0.994 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.704 ± 0.039 | 0.948 ± 0.011 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.623 ± 0.034 | 0.528 ± 0.042 | 0.743 ± 0.081 | 0.880 ± 0.026 | 0.994 ± 0.007 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.579 ± 0.088 | 0.540 ± 0.080 | 0.613 ± 0.036 | 0.725 ± 0.048 | 0.768 ± 0.055 | 0.800 ± 0.036 |
| QAE++ full score [as designed: clean training set] | 0.787 ± 0.045 | 0.844 ± 0.036 | 0.876 ± 0.008 | 0.953 ± 0.003 | 0.984 ± 0.000 | 0.990 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.819 ± 0.049 | 0.967 ± 0.024 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.675 ± 0.044 | 0.762 ± 0.033 | 0.834 ± 0.007 | 0.919 ± 0.007 | 0.954 ± 0.001 | 0.960 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.736 ± 0.041 | 0.889 ± 0.027 | 0.974 ± 0.010 | 0.990 ± 0.002 | 0.991 ± 0.001 | 0.991 ± 0.001 |
| QAE++ full score [trusted set only] | 0.770 ± 0.034 | 0.831 ± 0.021 | 0.883 ± 0.014 | 0.960 ± 0.002 | 0.982 ± 0.001 | 0.989 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.803 ± 0.042 | 0.944 ± 0.021 | 0.993 ± 0.002 | 0.998 ± 0.000 | 0.998 ± 0.000 | 0.998 ± 0.000 |
| QSentry-ICA (best d,K) | 0.587 ± 0.066 | 0.585 ± 0.029 | 0.709 ± 0.077 | 0.779 ± 0.095 | 0.862 ± 0.059 | 0.790 ± 0.134 |
| QSentry-PCA (best d,K) | 0.514 ± 0.107 | 0.596 ± 0.100 | 0.628 ± 0.077 | 0.706 ± 0.034 | 0.661 ± 0.071 | 0.739 ± 0.055 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | -7.55 | -0.031 | -0.605 |
| <Z3Y4> | +6.74 | +0.000 | +0.341 |
| <Y7> | -5.87 | +0.000 | -0.232 |
| <Y4Z5> | +4.92 | +0.000 | +0.141 |
| <X2Z3> | +4.77 | +0.009 | +0.291 |
| <X0X1> | -4.63 | +0.358 | -0.096 |
| <Z3> | +4.40 | +0.012 | +0.341 |
| <X4X5> | -4.34 | +0.390 | -0.154 |
| <Y0Y1> | -4.19 | +0.355 | +0.001 |
| <Y2> | -4.09 | +0.000 | -0.159 |
| <X6X7> | -4.05 | +0.494 | +0.057 |
| <X3> | -4.04 | +0.848 | +0.589 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

