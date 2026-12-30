# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.874, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.932, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.987, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.627 | 0.857 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.580 | 0.747 | 0.909 | 0.971 | 0.986 | 0.982 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.645 | 0.842 | 0.992 | 0.999 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 | 0.557 | 0.628 | 0.872 | 0.983 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.544 | 0.645 | 0.799 | 0.919 | 0.968 | 0.978 |
| QAE++ full score [as designed: clean training set] | 0.761 | 0.820 | 0.855 | 0.931 | 0.960 | 0.970 |
| QAE++ fidelity only [as designed: clean training set] | 0.822 | 0.968 | 0.997 | 0.999 | 0.999 | 0.999 |
| QAE++ full score [poisoned training set] | 0.728 | 0.796 | 0.876 | 0.952 | 0.970 | 0.976 |
| QAE++ fidelity only [poisoned training set] | 0.779 | 0.937 | 0.991 | 0.997 | 0.998 | 0.998 |
| QAE++ full score [trusted set only] | 0.736 | 0.785 | 0.825 | 0.904 | 0.939 | 0.951 |
| QAE++ fidelity only [trusted set only] | 0.790 | 0.930 | 0.979 | 0.988 | 0.991 | 0.991 |
| QSentry-ICA (best d,K) | 0.617 | 0.803 | 0.948 | 0.992 | 0.997 | 0.997 |
| QSentry-PCA (best d,K) | 0.618 | 0.798 | 0.943 | 0.989 | 0.997 | 0.998 |
| Spectral signature | 0.497 | 0.590 | 0.729 | 0.831 | 0.870 | 0.884 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.11 / 0.18 | 0.48 / 0.63 | 0.98 / 0.91 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.28 / 0.48 | 0.57 / 0.73 | 0.84 / 0.86 | 0.92 / 0.89 | 0.90 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.14 / 0.27 | 0.45 / 0.58 | 0.96 / 0.91 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.06 | 0.07 / 0.17 | 0.13 / 0.22 | 0.48 / 0.69 | 0.92 / 0.84 | 1.00 / 0.93 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.21 | 0.15 / 0.23 | 0.37 / 0.54 | 0.63 / 0.74 | 0.82 / 0.86 | 0.88 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.26 | 0.09 / 0.13 | 0.08 / 0.20 | 0.14 / 0.87 | 0.92 / 0.88 | 1.00 / 0.93 |
| QAE++ fidelity only [as designed: clean training set] | 0.50 / 0.62 | 0.83 / 0.86 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.08 / 0.11 | 0.08 / 0.20 | 0.09 / 0.18 | 0.54 / 0.88 | 0.99 / 0.89 | 1.00 / 0.87 |
| QAE++ fidelity only [poisoned training set] | 0.39 / 0.28 | 0.71 / 0.76 | 0.96 / 0.90 | 1.00 / 0.88 | 1.00 / 0.88 | 1.00 / 0.89 |
| QAE++ full score [trusted set only] | 0.09 / 0.30 | 0.07 / 0.16 | 0.09 / 0.14 | 0.08 / 0.54 | 0.32 / 0.45 | 0.59 / 0.87 |
| QAE++ fidelity only [trusted set only] | 0.35 / 0.40 | 0.67 / 0.69 | 0.89 / 0.89 | 0.96 / 0.92 | 0.97 / 0.93 | 0.97 / 0.93 |
| QSentry-ICA (best d,K) | 0.08 / 0.47 | 0.34 / 0.61 | 0.77 / 0.81 | 0.96 / 0.94 | 0.99 / 0.96 | 0.99 / 0.97 |
| QSentry-PCA (best d,K) | 0.08 / 0.47 | 0.33 / 0.60 | 0.75 / 0.81 | 0.95 / 0.93 | 0.98 / 0.96 | 0.99 / 0.97 |
| Spectral signature | 0.05 / 0.35 | 0.11 / 0.43 | 0.29 / 0.54 | 0.48 / 0.63 | 0.58 / 0.67 | 0.63 / 0.69 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.604 ± 0.081 | 0.865 ± 0.040 | 0.994 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.528 ± 0.050 | 0.727 ± 0.012 | 0.920 ± 0.019 | 0.970 ± 0.010 | 0.983 ± 0.006 | 0.981 ± 0.005 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.619 ± 0.085 | 0.832 ± 0.057 | 0.990 ± 0.005 | 0.999 ± 0.001 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.506 ± 0.046 | 0.487 ± 0.025 | 0.654 ± 0.042 | 0.868 ± 0.018 | 0.986 ± 0.013 | 0.998 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.563 ± 0.049 | 0.640 ± 0.074 | 0.756 ± 0.050 | 0.920 ± 0.034 | 0.971 ± 0.011 | 0.979 ± 0.009 |
| QAE++ full score [as designed: clean training set] | 0.743 ± 0.070 | 0.804 ± 0.028 | 0.857 ± 0.008 | 0.939 ± 0.003 | 0.971 ± 0.002 | 0.981 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.792 ± 0.054 | 0.959 ± 0.019 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.699 ± 0.067 | 0.804 ± 0.018 | 0.880 ± 0.011 | 0.955 ± 0.003 | 0.980 ± 0.001 | 0.987 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.762 ± 0.043 | 0.934 ± 0.026 | 0.991 ± 0.004 | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.732 ± 0.029 | 0.788 ± 0.038 | 0.828 ± 0.013 | 0.920 ± 0.002 | 0.941 ± 0.005 | 0.958 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.776 ± 0.050 | 0.936 ± 0.039 | 0.982 ± 0.009 | 0.992 ± 0.002 | 0.993 ± 0.004 | 0.994 ± 0.003 |
| QSentry-ICA (best d,K) | 0.635 ± 0.054 | 0.663 ± 0.058 | 0.739 ± 0.086 | 0.942 ± 0.061 | 0.988 ± 0.024 | 0.996 ± 0.006 |
| QSentry-PCA (best d,K) | 0.523 ± 0.071 | 0.525 ± 0.152 | 0.586 ± 0.224 | 0.947 ± 0.047 | 0.944 ± 0.091 | 0.998 ± 0.003 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +9.18 | +0.000 | +0.364 |
| <Y6Z7> | +6.03 | +0.000 | +0.193 |
| <Z4X5> | -5.63 | -0.031 | -0.764 |
| <X6Z7> | -4.61 | +0.003 | -0.160 |
| <Z4Y5> | +4.56 | +0.000 | +0.046 |
| <X3> | -4.20 | +0.848 | +0.614 |
| <Z3X4> | -4.14 | -0.001 | -0.082 |
| <X4X5> | -4.05 | +0.390 | +0.016 |
| <X2Y3> | +3.89 | +0.000 | +0.247 |
| <X1Z2> | -3.56 | +0.051 | -0.345 |
| <Y7> | -3.34 | +0.000 | -0.061 |
| <Y2> | -3.24 | +0.000 | -0.147 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

