# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.927, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.939, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.599 | 0.768 | 0.965 | 0.998 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.586 | 0.791 | 0.935 | 0.977 | 0.989 | 0.988 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.627 | 0.822 | 0.970 | 0.995 | 0.998 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.510 | 0.546 | 0.673 | 0.849 | 0.950 | 0.989 |
| Readout (Z, model output) + IF  [reference-set control] | 0.500 | 0.579 | 0.687 | 0.809 | 0.861 | 0.877 |
| QAE++ full score [as designed: clean training set] | 0.756 | 0.834 | 0.896 | 0.959 | 0.977 | 0.982 |
| QAE++ fidelity only [as designed: clean training set] | 0.814 | 0.962 | 0.996 | 0.998 | 0.999 | 0.999 |
| QAE++ full score [poisoned training set] | 0.737 | 0.829 | 0.900 | 0.966 | 0.980 | 0.984 |
| QAE++ fidelity only [poisoned training set] | 0.795 | 0.947 | 0.993 | 0.998 | 0.998 | 0.998 |
| QAE++ full score [trusted set only] | 0.717 | 0.792 | 0.848 | 0.918 | 0.940 | 0.951 |
| QAE++ fidelity only [trusted set only] | 0.758 | 0.907 | 0.972 | 0.984 | 0.987 | 0.987 |
| QSentry-ICA (best d,K) | 0.535 | 0.635 | 0.723 | 0.801 | 0.846 | 0.849 |
| QSentry-PCA (best d,K) | 0.542 | 0.626 | 0.748 | 0.824 | 0.855 | 0.864 |
| Spectral signature | 0.490 | 0.503 | 0.558 | 0.616 | 0.574 | 0.553 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.17 | 0.32 / 0.48 | 0.81 / 0.85 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.10 | 0.35 / 0.54 | 0.67 / 0.79 | 0.88 / 0.86 | 0.94 / 0.89 | 0.94 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.13 / 0.25 | 0.39 / 0.53 | 0.82 / 0.86 | 0.99 / 0.92 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.07 / 0.14 | 0.16 / 0.28 | 0.43 / 0.53 | 0.71 / 0.81 | 0.95 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.09 | 0.10 / 0.12 | 0.21 / 0.34 | 0.42 / 0.55 | 0.52 / 0.67 | 0.53 / 0.71 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.19 | 0.11 / 0.19 | 0.18 / 0.24 | 0.54 / 0.91 | 1.00 / 0.86 | 1.00 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.48 / 0.60 | 0.81 / 0.85 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.09 / 0.10 | 0.11 / 0.24 | 0.18 / 0.36 | 0.81 / 0.64 | 1.00 / 0.87 | 1.00 / 0.87 |
| QAE++ fidelity only [poisoned training set] | 0.43 / 0.56 | 0.75 / 0.78 | 0.98 / 0.90 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.89 |
| QAE++ full score [trusted set only] | 0.08 / 0.17 | 0.11 / 0.23 | 0.13 / 0.25 | 0.22 / 0.74 | 0.32 / 0.79 | 0.52 / 0.78 |
| QAE++ fidelity only [trusted set only] | 0.29 / 0.33 | 0.57 / 0.59 | 0.84 / 0.86 | 0.94 / 0.91 | 0.98 / 0.93 | 0.99 / 0.94 |
| QSentry-ICA (best d,K) | 0.05 / 0.39 | 0.11 / 0.47 | 0.24 / 0.53 | 0.48 / 0.63 | 0.62 / 0.71 | 0.64 / 0.71 |
| QSentry-PCA (best d,K) | 0.06 / 0.39 | 0.10 / 0.47 | 0.26 / 0.55 | 0.50 / 0.65 | 0.60 / 0.70 | 0.65 / 0.72 |
| Spectral signature | 0.05 / 0.34 | 0.06 / 0.36 | 0.09 / 0.40 | 0.19 / 0.44 | 0.04 / 0.43 | 0.07 / 0.40 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.613 ± 0.040 | 0.786 ± 0.018 | 0.969 ± 0.017 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.588 ± 0.061 | 0.811 ± 0.069 | 0.948 ± 0.015 | 0.982 ± 0.009 | 0.990 ± 0.007 | 0.989 ± 0.008 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.611 ± 0.074 | 0.819 ± 0.041 | 0.978 ± 0.004 | 0.997 ± 0.003 | 0.998 ± 0.001 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.537 ± 0.051 | 0.530 ± 0.090 | 0.644 ± 0.029 | 0.809 ± 0.031 | 0.939 ± 0.010 | 0.985 ± 0.007 |
| Readout (Z, model output) + IF  [reference-set control] | 0.531 ± 0.050 | 0.520 ± 0.050 | 0.667 ± 0.045 | 0.759 ± 0.019 | 0.839 ± 0.022 | 0.840 ± 0.040 |
| QAE++ full score [as designed: clean training set] | 0.758 ± 0.037 | 0.829 ± 0.019 | 0.903 ± 0.011 | 0.971 ± 0.004 | 0.980 ± 0.002 | 0.979 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.790 ± 0.061 | 0.953 ± 0.025 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.708 ± 0.068 | 0.817 ± 0.024 | 0.899 ± 0.007 | 0.974 ± 0.002 | 0.984 ± 0.002 | 0.982 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.775 ± 0.057 | 0.942 ± 0.025 | 0.995 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.705 ± 0.036 | 0.773 ± 0.023 | 0.839 ± 0.021 | 0.920 ± 0.004 | 0.949 ± 0.006 | 0.961 ± 0.006 |
| QAE++ fidelity only [trusted set only] | 0.744 ± 0.026 | 0.897 ± 0.043 | 0.971 ± 0.017 | 0.988 ± 0.004 | 0.991 ± 0.003 | 0.990 ± 0.004 |
| QSentry-ICA (best d,K) | 0.616 ± 0.077 | 0.598 ± 0.043 | 0.623 ± 0.029 | 0.625 ± 0.033 | 0.677 ± 0.063 | 0.666 ± 0.056 |
| QSentry-PCA (best d,K) | 0.605 ± 0.079 | 0.585 ± 0.105 | 0.605 ± 0.023 | 0.581 ± 0.057 | 0.592 ± 0.040 | 0.588 ± 0.035 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +6.62 | -0.001 | +0.332 |
| <X3> | -5.40 | +0.848 | +0.572 |
| <X5Z6> | +5.05 | +0.029 | +0.315 |
| <Z3> | +4.56 | +0.012 | +0.313 |
| <Z4X5> | -4.17 | -0.031 | -0.436 |
| <X2Z3> | +3.44 | +0.009 | +0.231 |
| <Z7X0> | -2.36 | +0.001 | -0.183 |
| <X7> | -2.33 | +0.818 | +0.624 |
| <X0Z1> | +2.31 | -0.106 | +0.298 |
| <X7Z0> | +1.89 | -0.026 | +0.202 |
| <Z4> | -1.88 | -0.040 | -0.235 |
| <Y4Y5> | -1.87 | +0.388 | +0.106 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

