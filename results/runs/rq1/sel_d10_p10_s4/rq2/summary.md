# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.816, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.753, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.979, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.750 | 0.971 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.602 | 0.819 | 0.978 | 0.993 | 0.995 | 0.997 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.813 | 0.988 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 | 0.551 | 0.665 | 0.893 | 0.991 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 | 0.517 | 0.580 | 0.659 | 0.713 | 0.736 |
| QAE++ full score [as designed: clean training set] | 0.793 | 0.828 | 0.880 | 0.944 | 0.965 | 0.971 |
| QAE++ fidelity only [as designed: clean training set] | 0.857 | 0.975 | 0.998 | 0.999 | 0.999 | 1.000 |
| QAE++ full score [poisoned training set] | 0.667 | 0.730 | 0.769 | 0.866 | 0.913 | 0.929 |
| QAE++ fidelity only [poisoned training set] | 0.728 | 0.890 | 0.967 | 0.989 | 0.993 | 0.994 |
| QAE++ full score [trusted set only] | 0.802 | 0.839 | 0.887 | 0.957 | 0.969 | 0.974 |
| QAE++ fidelity only [trusted set only] | 0.870 | 0.980 | 0.998 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.514 | 0.594 | 0.631 | 0.695 | 0.693 | 0.711 |
| QSentry-PCA (best d,K) | 0.517 | 0.555 | 0.580 | 0.512 | 0.613 | 0.623 |
| Spectral signature | 0.505 | 0.471 | 0.442 | 0.398 | 0.381 | 0.370 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.27 / 0.34 | 0.85 / 0.85 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.16 | 0.39 / 0.57 | 0.89 / 0.88 | 0.97 / 0.89 | 0.98 / 0.90 | 1.00 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.40 / 0.54 | 0.95 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.08 | 0.06 / 0.12 | 0.15 / 0.32 | 0.54 / 0.66 | 0.97 / 0.92 | 1.00 / 0.92 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.05 | 0.06 / 0.12 | 0.07 / 0.18 | 0.12 / 0.23 | 0.18 / 0.36 | 0.19 / 0.41 |
| QAE++ full score [as designed: clean training set] | 0.12 / 0.14 | 0.11 / 0.16 | 0.20 / 0.42 | 0.41 / 0.35 | 0.67 / 0.83 | 0.82 / 0.91 |
| QAE++ fidelity only [as designed: clean training set] | 0.49 / 0.54 | 0.89 / 0.89 | 1.00 / 0.93 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.07 / 0.14 | 0.08 / 0.14 | 0.07 / 0.14 | 0.10 / 0.23 | 0.11 / 0.19 | 0.17 / 0.47 |
| QAE++ fidelity only [poisoned training set] | 0.30 / 0.18 | 0.53 / 0.58 | 0.80 / 0.84 | 0.95 / 0.91 | 1.00 / 0.94 | 1.00 / 0.95 |
| QAE++ full score [trusted set only] | 0.10 / 0.24 | 0.11 / 0.18 | 0.15 / 0.28 | 0.68 / 0.50 | 1.00 / 0.94 | 1.00 / 0.93 |
| QAE++ fidelity only [trusted set only] | 0.56 / 0.70 | 0.91 / 0.90 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.06 / 0.38 | 0.09 / 0.40 | 0.07 / 0.48 | 0.08 / 0.53 | 0.09 / 0.52 | 0.10 / 0.54 |
| QSentry-PCA (best d,K) | 0.06 / 0.38 | 0.05 / 0.41 | 0.04 / 0.44 | 0.05 / 0.32 | 0.04 / 0.48 | 0.01 / 0.49 |
| Spectral signature | 0.05 / 0.35 | 0.03 / 0.33 | 0.02 / 0.30 | 0.01 / 0.27 | 0.01 / 0.26 | 0.01 / 0.25 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.740 ± 0.031 | 0.979 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.622 ± 0.051 | 0.808 ± 0.064 | 0.982 ± 0.008 | 0.995 ± 0.002 | 0.995 ± 0.002 | 0.996 ± 0.001 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.806 ± 0.034 | 0.989 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.541 ± 0.046 | 0.527 ± 0.103 | 0.679 ± 0.113 | 0.897 ± 0.033 | 0.991 ± 0.007 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.482 ± 0.069 | 0.469 ± 0.034 | 0.575 ± 0.064 | 0.691 ± 0.068 | 0.759 ± 0.084 | 0.782 ± 0.055 |
| QAE++ full score [as designed: clean training set] | 0.770 ± 0.044 | 0.832 ± 0.022 | 0.857 ± 0.015 | 0.947 ± 0.009 | 0.965 ± 0.003 | 0.974 ± 0.005 |
| QAE++ fidelity only [as designed: clean training set] | 0.843 ± 0.038 | 0.969 ± 0.021 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.670 ± 0.047 | 0.722 ± 0.015 | 0.781 ± 0.027 | 0.870 ± 0.016 | 0.914 ± 0.006 | 0.935 ± 0.005 |
| QAE++ fidelity only [poisoned training set] | 0.719 ± 0.046 | 0.871 ± 0.027 | 0.971 ± 0.007 | 0.992 ± 0.006 | 0.996 ± 0.002 | 0.997 ± 0.002 |
| QAE++ full score [trusted set only] | 0.791 ± 0.018 | 0.843 ± 0.017 | 0.902 ± 0.003 | 0.964 ± 0.002 | 0.977 ± 0.002 | 0.989 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.853 ± 0.038 | 0.975 ± 0.017 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.575 ± 0.052 | 0.598 ± 0.065 | 0.616 ± 0.053 | 0.666 ± 0.051 | 0.712 ± 0.047 | 0.716 ± 0.056 |
| QSentry-PCA (best d,K) | 0.561 ± 0.083 | 0.574 ± 0.057 | 0.602 ± 0.013 | 0.610 ± 0.040 | 0.623 ± 0.039 | 0.639 ± 0.031 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +13.53 | +0.000 | +0.551 |
| <Z3Y4> | +12.12 | +0.000 | +0.250 |
| <X3> | -9.94 | +0.848 | +0.346 |
| <Z3X4> | -9.18 | -0.001 | -0.283 |
| <Z4X5> | -7.57 | -0.031 | -0.431 |
| <Z3> | -5.67 | +0.012 | -0.374 |
| <X7> | -5.10 | +0.818 | +0.419 |
| <X4X5> | -5.06 | +0.390 | -0.063 |
| <Y1Y2> | -5.03 | +0.285 | -0.224 |
| <Y7> | -4.87 | +0.000 | -0.143 |
| <Z4Y5> | -4.86 | +0.000 | -0.155 |
| <X2> | -4.83 | +0.465 | +0.100 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

