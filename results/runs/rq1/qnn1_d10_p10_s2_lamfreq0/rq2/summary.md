# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.658, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.835, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.926, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.666 | 0.879 | 0.992 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.581 | 0.760 | 0.917 | 0.985 | 0.990 | 0.991 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.680 | 0.917 | 0.998 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.496 | 0.541 | 0.639 | 0.794 | 0.967 | 0.995 |
| Readout (Z, model output) + IF  [reference-set control] | 0.517 | 0.534 | 0.619 | 0.754 | 0.789 | 0.830 |
| QAE++ full score [as designed: clean training set] | 0.868 | 0.896 | 0.924 | 0.971 | 0.984 | 0.989 |
| QAE++ fidelity only [as designed: clean training set] | 0.931 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.800 | 0.824 | 0.827 | 0.880 | 0.918 | 0.935 |
| QAE++ fidelity only [poisoned training set] | 0.871 | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.853 | 0.882 | 0.921 | 0.970 | 0.981 | 0.984 |
| QAE++ fidelity only [trusted set only] | 0.927 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.518 | 0.566 | 0.764 | 0.882 | 0.900 | 0.926 |
| QSentry-PCA (best d,K) | 0.517 | 0.629 | 0.765 | 0.868 | 0.889 | 0.906 |
| Spectral signature | 0.472 | 0.462 | 0.423 | 0.361 | 0.327 | 0.314 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.14 / 0.23 | 0.49 / 0.68 | 0.96 / 0.86 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.29 / 0.52 | 0.61 / 0.72 | 0.92 / 0.88 | 0.97 / 0.88 | 0.98 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.26 | 0.64 / 0.73 | 0.99 / 0.93 | 1.00 / 0.97 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.13 | 0.07 / 0.13 | 0.13 / 0.19 | 0.29 / 0.40 | 0.81 / 0.85 | 0.99 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.07 / 0.11 | 0.12 / 0.20 | 0.26 / 0.38 | 0.29 / 0.39 | 0.34 / 0.59 |
| QAE++ full score [as designed: clean training set] | 0.21 / 0.32 | 0.20 / 0.59 | 0.32 / 0.56 | 0.80 / 0.91 | 1.00 / 0.93 | 1.00 / 0.92 |
| QAE++ fidelity only [as designed: clean training set] | 0.68 / 0.74 | 0.98 / 0.94 | 1.00 / 0.96 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.12 / 0.28 | 0.09 / 0.20 | 0.10 / 0.20 | 0.09 / 0.14 | 0.08 / 0.15 | 0.08 / 0.87 |
| QAE++ fidelity only [poisoned training set] | 0.54 / 0.53 | 0.93 / 0.91 | 1.00 / 0.94 | 1.00 / 0.88 | 1.00 / 0.91 | 1.00 / 0.91 |
| QAE++ full score [trusted set only] | 0.14 / 0.32 | 0.13 / 0.28 | 0.24 / 0.51 | 0.99 / 0.90 | 1.00 / 0.89 | 1.00 / 0.85 |
| QAE++ fidelity only [trusted set only] | 0.76 / 0.81 | 0.99 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.38 | 0.08 / 0.42 | 0.24 / 0.58 | 0.49 / 0.71 | 0.51 / 0.74 | 0.63 / 0.77 |
| QSentry-PCA (best d,K) | 0.04 / 0.39 | 0.11 / 0.43 | 0.27 / 0.56 | 0.46 / 0.68 | 0.52 / 0.71 | 0.56 / 0.73 |
| Spectral signature | 0.03 / 0.32 | 0.03 / 0.31 | 0.02 / 0.28 | 0.01 / 0.23 | 0.01 / 0.20 | 0.00 / 0.19 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.688 ± 0.026 | 0.894 ± 0.029 | 0.991 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 ± 0.046 | 0.777 ± 0.048 | 0.916 ± 0.043 | 0.989 ± 0.005 | 0.992 ± 0.002 | 0.992 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.668 ± 0.044 | 0.925 ± 0.024 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.493 ± 0.069 | 0.532 ± 0.098 | 0.634 ± 0.087 | 0.814 ± 0.053 | 0.973 ± 0.012 | 0.998 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.546 ± 0.093 | 0.520 ± 0.039 | 0.617 ± 0.041 | 0.760 ± 0.070 | 0.826 ± 0.034 | 0.860 ± 0.036 |
| QAE++ full score [as designed: clean training set] | 0.874 ± 0.034 | 0.897 ± 0.013 | 0.941 ± 0.011 | 0.973 ± 0.003 | 0.991 ± 0.001 | 0.995 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.917 ± 0.030 | 0.994 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.787 ± 0.051 | 0.808 ± 0.026 | 0.854 ± 0.021 | 0.915 ± 0.007 | 0.946 ± 0.007 | 0.957 ± 0.004 |
| QAE++ fidelity only [poisoned training set] | 0.849 ± 0.044 | 0.978 ± 0.018 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.843 ± 0.020 | 0.884 ± 0.016 | 0.918 ± 0.009 | 0.977 ± 0.004 | 0.995 ± 0.001 | 0.997 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.895 ± 0.035 | 0.995 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.584 ± 0.057 | 0.583 ± 0.045 | 0.651 ± 0.021 | 0.750 ± 0.088 | 0.760 ± 0.078 | 0.834 ± 0.078 |
| QSentry-PCA (best d,K) | 0.595 ± 0.072 | 0.556 ± 0.058 | 0.615 ± 0.063 | 0.745 ± 0.076 | 0.772 ± 0.058 | 0.793 ± 0.047 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.994.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +11.02 | +0.000 | +0.279 |
| <X3> | -9.33 | +0.848 | +0.405 |
| <Z3Z4> | -7.40 | +0.016 | -0.510 |
| <Z3X4> | +5.92 | -0.001 | +0.266 |
| <X2X3> | -5.03 | +0.486 | +0.081 |
| <Y2Z3> | -4.90 | +0.000 | -0.135 |
| <X5Z6> | +4.52 | +0.029 | +0.340 |
| <Y6X7> | +4.36 | +0.000 | +0.163 |
| <Y2> | -4.17 | +0.000 | -0.254 |
| <X4X5> | -4.06 | +0.390 | -0.112 |
| <Y7> | -4.00 | +0.000 | -0.074 |
| <X4Z5> | -3.72 | -0.096 | -0.459 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

