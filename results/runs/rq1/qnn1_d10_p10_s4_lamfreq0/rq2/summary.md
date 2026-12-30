# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.822, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.866, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.744 | 0.965 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.542 | 0.660 | 0.832 | 0.919 | 0.949 | 0.962 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.851 | 0.986 | 0.999 | 1.000 | 1.000 | 0.998 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.524 | 0.580 | 0.679 | 0.891 | 0.991 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.544 | 0.615 | 0.765 | 0.905 | 0.941 | 0.960 |
| QAE++ full score [as designed: clean training set] | 0.921 | 0.929 | 0.958 | 0.986 | 0.991 | 0.993 |
| QAE++ fidelity only [as designed: clean training set] | 0.980 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.669 | 0.713 | 0.755 | 0.830 | 0.856 | 0.864 |
| QAE++ fidelity only [poisoned training set] | 0.718 | 0.835 | 0.891 | 0.907 | 0.914 | 0.916 |
| QAE++ full score [trusted set only] | 0.926 | 0.926 | 0.949 | 0.977 | 0.983 | 0.987 |
| QAE++ fidelity only [trusted set only] | 0.982 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.632 | 0.769 | 0.911 | 0.974 | 0.986 | 0.990 |
| QSentry-PCA (best d,K) | 0.621 | 0.771 | 0.904 | 0.976 | 0.988 | 0.992 |
| Spectral signature | 0.488 | 0.574 | 0.693 | 0.784 | 0.814 | 0.829 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.25 / 0.30 | 0.81 / 0.84 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.10 | 0.17 / 0.32 | 0.39 / 0.52 | 0.61 / 0.76 | 0.71 / 0.81 | 0.78 / 0.84 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.46 / 0.59 | 0.93 / 0.90 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.09 / 0.27 | 0.17 / 0.23 | 0.53 / 0.55 | 0.96 / 0.90 | 1.00 / 0.84 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.08 | 0.12 / 0.20 | 0.32 / 0.47 | 0.60 / 0.67 | 0.72 / 0.81 | 0.79 / 0.83 |
| QAE++ full score [as designed: clean training set] | 0.38 / 0.80 | 0.28 / 0.55 | 0.50 / 0.87 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.92 |
| QAE++ fidelity only [as designed: clean training set] | 0.91 / 0.91 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.96 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.05 / 0.13 | 0.07 / 0.11 | 0.07 / 0.12 | 0.07 / 0.13 | 0.05 / 0.13 | 0.04 / 0.21 |
| QAE++ fidelity only [poisoned training set] | 0.19 / 0.14 | 0.25 / 0.33 | 0.26 / 0.45 | 0.26 / 0.48 | 0.23 / 0.39 | 0.23 / 0.41 |
| QAE++ full score [trusted set only] | 0.36 / 0.46 | 0.26 / 0.31 | 0.41 / 0.57 | 0.98 / 0.69 | 1.00 / 0.93 | 1.00 / 0.90 |
| QAE++ fidelity only [trusted set only] | 0.93 / 0.91 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.11 / 0.47 | 0.26 / 0.58 | 0.64 / 0.73 | 0.89 / 0.88 | 0.94 / 0.92 | 0.96 / 0.94 |
| QSentry-PCA (best d,K) | 0.12 / 0.43 | 0.26 / 0.58 | 0.61 / 0.74 | 0.89 / 0.88 | 0.94 / 0.92 | 0.96 / 0.94 |
| Spectral signature | 0.03 / 0.35 | 0.11 / 0.41 | 0.23 / 0.51 | 0.35 / 0.59 | 0.41 / 0.62 | 0.46 / 0.63 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.726 ± 0.023 | 0.968 ± 0.013 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 ± 0.039 | 0.711 ± 0.056 | 0.863 ± 0.020 | 0.928 ± 0.037 | 0.943 ± 0.015 | 0.958 ± 0.006 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.813 ± 0.029 | 0.990 ± 0.008 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.504 ± 0.064 | 0.582 ± 0.031 | 0.665 ± 0.057 | 0.888 ± 0.012 | 0.994 ± 0.003 | 0.999 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 ± 0.046 | 0.625 ± 0.086 | 0.787 ± 0.063 | 0.906 ± 0.067 | 0.950 ± 0.026 | 0.966 ± 0.015 |
| QAE++ full score [as designed: clean training set] | 0.920 ± 0.019 | 0.925 ± 0.011 | 0.958 ± 0.004 | 0.989 ± 0.002 | 0.997 ± 0.001 | 0.998 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.975 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.648 ± 0.047 | 0.708 ± 0.020 | 0.767 ± 0.024 | 0.835 ± 0.016 | 0.860 ± 0.015 | 0.870 ± 0.013 |
| QAE++ fidelity only [poisoned training set] | 0.701 ± 0.047 | 0.834 ± 0.035 | 0.884 ± 0.010 | 0.904 ± 0.007 | 0.906 ± 0.007 | 0.909 ± 0.006 |
| QAE++ full score [trusted set only] | 0.928 ± 0.026 | 0.924 ± 0.015 | 0.949 ± 0.005 | 0.983 ± 0.003 | 0.989 ± 0.001 | 0.994 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.977 ± 0.020 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.636 ± 0.053 | 0.656 ± 0.088 | 0.757 ± 0.129 | 0.848 ± 0.134 | 0.914 ± 0.095 | 0.948 ± 0.065 |
| QSentry-PCA (best d,K) | 0.594 ± 0.117 | 0.573 ± 0.076 | 0.690 ± 0.051 | 0.781 ± 0.142 | 0.738 ± 0.144 | 0.766 ± 0.215 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.990.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -17.48 | +0.818 | -0.273 |
| <X3> | -12.55 | +0.848 | +0.219 |
| <Y3> | +11.94 | +0.000 | +0.586 |
| <Z3X4> | -8.74 | -0.001 | -0.270 |
| <Y7> | -6.75 | +0.000 | -0.604 |
| <Z3Y4> | -6.32 | +0.000 | -0.071 |
| <Z4Y5> | -5.93 | +0.000 | -0.266 |
| <X2Y3> | +4.96 | +0.000 | +0.396 |
| <Z4X5> | -4.42 | -0.031 | -0.564 |
| <X6X7> | -4.39 | +0.494 | +0.063 |
| <X2X3> | -4.30 | +0.486 | +0.164 |
| <X7X0> | -4.07 | +0.323 | -0.084 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

