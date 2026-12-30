# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 7161 samples labelled 0, 1238 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.93, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.905, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.657 | 0.903 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.589 | 0.738 | 0.907 | 0.972 | 0.986 | 0.985 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.716 | 0.940 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.533 | 0.552 | 0.702 | 0.932 | 0.989 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.534 | 0.602 | 0.683 | 0.861 | 0.912 | 0.928 |
| QAE++ full score [as designed: clean training set] | 0.834 | 0.881 | 0.917 | 0.963 | 0.977 | 0.981 |
| QAE++ fidelity only [as designed: clean training set] | 0.903 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.818 | 0.861 | 0.920 | 0.964 | 0.979 | 0.981 |
| QAE++ fidelity only [poisoned training set] | 0.883 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.796 | 0.840 | 0.891 | 0.933 | 0.947 | 0.951 |
| QAE++ fidelity only [trusted set only] | 0.848 | 0.966 | 0.993 | 0.997 | 0.997 | 0.997 |
| QSentry-ICA (best d,K) | 0.605 | 0.737 | 0.894 | 0.969 | 0.989 | 0.993 |
| QSentry-PCA (best d,K) | 0.551 | 0.742 | 0.881 | 0.956 | 0.980 | 0.984 |
| Spectral signature | 0.519 | 0.586 | 0.737 | 0.840 | 0.887 | 0.900 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.14 / 0.20 | 0.59 / 0.65 | 0.98 / 0.85 | 1.00 / 0.81 | 1.00 / 0.84 | 1.00 / 0.78 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.10 | 0.27 / 0.40 | 0.58 / 0.65 | 0.83 / 0.77 | 0.92 / 0.81 | 0.93 / 0.77 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.31 | 0.71 / 0.73 | 0.99 / 0.86 | 1.00 / 0.86 | 1.00 / 0.87 | 1.00 / 0.84 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.08 / 0.14 | 0.19 / 0.21 | 0.67 / 0.70 | 0.94 / 0.86 | 1.00 / 0.81 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.19 | 0.11 / 0.13 | 0.18 / 0.27 | 0.46 / 0.54 | 0.62 / 0.67 | 0.67 / 0.69 |
| QAE++ full score [as designed: clean training set] | 0.13 / 0.18 | 0.15 / 0.25 | 0.22 / 0.39 | 0.61 / 0.84 | 1.00 / 0.78 | 1.00 / 0.74 |
| QAE++ fidelity only [as designed: clean training set] | 0.69 / 0.72 | 0.98 / 0.84 | 1.00 / 0.80 | 1.00 / 0.80 | 1.00 / 0.80 | 1.00 / 0.78 |
| QAE++ full score [poisoned training set] | 0.10 / 0.25 | 0.12 / 0.22 | 0.23 / 0.33 | 0.82 / 0.83 | 1.00 / 0.84 | 1.00 / 0.77 |
| QAE++ fidelity only [poisoned training set] | 0.63 / 0.53 | 0.95 / 0.90 | 1.00 / 0.85 | 1.00 / 0.83 | 1.00 / 0.78 | 1.00 / 0.80 |
| QAE++ full score [trusted set only] | 0.11 / 0.22 | 0.12 / 0.18 | 0.19 / 0.23 | 0.27 / 0.29 | 0.38 / 0.64 | 0.42 / 0.50 |
| QAE++ fidelity only [trusted set only] | 0.48 / 0.53 | 0.83 / 0.80 | 0.97 / 0.87 | 0.99 / 0.89 | 1.00 / 0.89 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.09 / 0.33 | 0.18 / 0.42 | 0.56 / 0.61 | 0.84 / 0.78 | 0.94 / 0.89 | 0.96 / 0.92 |
| QSentry-PCA (best d,K) | 0.06 / 0.27 | 0.21 / 0.43 | 0.53 / 0.59 | 0.78 / 0.74 | 0.89 / 0.85 | 0.91 / 0.88 |
| Spectral signature | 0.06 / 0.23 | 0.12 / 0.29 | 0.27 / 0.45 | 0.44 / 0.55 | 0.55 / 0.61 | 0.59 / 0.63 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.628 ± 0.077 | 0.919 ± 0.023 | 0.997 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.555 ± 0.083 | 0.752 ± 0.061 | 0.887 ± 0.017 | 0.969 ± 0.014 | 0.984 ± 0.004 | 0.982 ± 0.006 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.703 ± 0.060 | 0.942 ± 0.013 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.529 ± 0.056 | 0.558 ± 0.067 | 0.659 ± 0.030 | 0.887 ± 0.033 | 0.990 ± 0.004 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.531 ± 0.029 | 0.599 ± 0.081 | 0.685 ± 0.063 | 0.851 ± 0.044 | 0.922 ± 0.030 | 0.926 ± 0.028 |
| QAE++ full score [as designed: clean training set] | 0.821 ± 0.042 | 0.856 ± 0.023 | 0.907 ± 0.004 | 0.979 ± 0.004 | 0.983 ± 0.001 | 0.985 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.896 ± 0.046 | 0.995 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.814 ± 0.028 | 0.846 ± 0.014 | 0.908 ± 0.010 | 0.972 ± 0.004 | 0.978 ± 0.001 | 0.986 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.872 ± 0.046 | 0.992 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.784 ± 0.033 | 0.841 ± 0.009 | 0.881 ± 0.009 | 0.928 ± 0.006 | 0.955 ± 0.004 | 0.970 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.824 ± 0.026 | 0.960 ± 0.015 | 0.993 ± 0.007 | 0.998 ± 0.001 | 0.998 ± 0.001 | 0.999 ± 0.000 |
| QSentry-ICA (best d,K) | 0.613 ± 0.068 | 0.647 ± 0.081 | 0.767 ± 0.090 | 0.911 ± 0.053 | 0.906 ± 0.050 | 0.901 ± 0.062 |
| QSentry-PCA (best d,K) | 0.555 ± 0.073 | 0.561 ± 0.090 | 0.822 ± 0.067 | 0.894 ± 0.085 | 0.911 ± 0.049 | 0.910 ± 0.054 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +12.64 | +0.000 | +0.650 |
| <Z4Y5> | -10.72 | +0.000 | -0.089 |
| <X3> | -9.72 | +0.848 | +0.429 |
| <Z4X5> | -5.65 | -0.031 | -0.755 |
| <Y7> | -4.79 | +0.000 | -0.132 |
| <Y6Z7> | +4.66 | +0.000 | +0.265 |
| <X2Y3> | +4.29 | +0.000 | +0.358 |
| <Y2Y3> | -4.20 | +0.131 | -0.140 |
| <Y5Z6> | +4.17 | +0.000 | +0.047 |
| <X2X3> | -3.98 | +0.486 | +0.155 |
| <Y2> | -3.71 | +0.000 | -0.195 |
| <Z3X4> | -3.64 | -0.001 | -0.076 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

