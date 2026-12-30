# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 6171 samples labelled 0, 248 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.888, "acc_original": 0.987}, "6": {"acc_reconstruction": 0.879, "acc_original": 0.987}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.987}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.669 | 0.898 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.600 | 0.745 | 0.910 | 0.975 | 0.986 | 0.985 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.721 | 0.941 | 0.999 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.532 | 0.550 | 0.719 | 0.932 | 0.996 | 1.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 | 0.543 | 0.668 | 0.791 | 0.865 | 0.890 |
| QAE++ full score [as designed: clean training set] | 0.852 | 0.879 | 0.912 | 0.965 | 0.979 | 0.982 |
| QAE++ fidelity only [as designed: clean training set] | 0.927 | 0.993 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.855 | 0.869 | 0.914 | 0.969 | 0.981 | 0.984 |
| QAE++ fidelity only [poisoned training set] | 0.921 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.807 | 0.856 | 0.891 | 0.944 | 0.960 | 0.962 |
| QAE++ fidelity only [trusted set only] | 0.867 | 0.962 | 0.992 | 0.996 | 0.996 | 0.996 |
| QSentry-ICA (best d,K) | 0.575 | 0.630 | 0.770 | 0.769 | 0.781 | 0.791 |
| QSentry-PCA (best d,K) | 0.542 | 0.586 | 0.472 | 0.330 | 0.338 | 0.337 |
| Spectral signature | 0.517 | 0.470 | 0.451 | 0.507 | 0.527 | 0.539 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.09 | 0.60 / 0.39 | 0.98 / 0.52 | 1.00 / 0.47 | 1.00 / 0.49 | 1.00 / 0.42 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.04 | 0.28 / 0.21 | 0.59 / 0.37 | 0.87 / 0.44 | 0.91 / 0.49 | 0.92 / 0.41 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.23 / 0.18 | 0.71 / 0.48 | 1.00 / 0.54 | 1.00 / 0.53 | 1.00 / 0.58 | 1.00 / 0.52 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.04 | 0.06 / 0.07 | 0.23 / 0.18 | 0.64 / 0.42 | 0.98 / 0.49 | 1.00 / 0.45 |
| Readout (Z, model output) + IF  [reference-set control] | 0.04 / 0.04 | 0.07 / 0.06 | 0.17 / 0.14 | 0.29 / 0.24 | 0.51 / 0.35 | 0.50 / 0.34 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.13 | 0.14 / 0.21 | 0.22 / 0.20 | 0.73 / 0.43 | 1.00 / 0.34 | 1.00 / 0.36 |
| QAE++ fidelity only [as designed: clean training set] | 0.76 / 0.51 | 0.97 / 0.51 | 1.00 / 0.47 | 1.00 / 0.44 | 1.00 / 0.44 | 1.00 / 0.42 |
| QAE++ full score [poisoned training set] | 0.16 / 0.10 | 0.14 / 0.12 | 0.23 / 0.20 | 0.90 / 0.42 | 1.00 / 0.35 | 1.00 / 0.37 |
| QAE++ fidelity only [poisoned training set] | 0.75 / 0.51 | 0.97 / 0.51 | 1.00 / 0.46 | 1.00 / 0.50 | 1.00 / 0.42 | 1.00 / 0.42 |
| QAE++ full score [trusted set only] | 0.09 / 0.19 | 0.16 / 0.14 | 0.20 / 0.17 | 0.37 / 0.28 | 0.69 / 0.52 | 0.75 / 0.55 |
| QAE++ fidelity only [trusted set only] | 0.55 / 0.45 | 0.86 / 0.66 | 0.96 / 0.61 | 0.99 / 0.63 | 1.00 / 0.61 | 1.00 / 0.63 |
| QSentry-ICA (best d,K) | 0.08 / 0.10 | 0.08 / 0.11 | 0.18 / 0.17 | 0.15 / 0.14 | 0.10 / 0.15 | 0.14 / 0.15 |
| QSentry-PCA (best d,K) | 0.08 / 0.09 | 0.08 / 0.09 | 0.02 / 0.05 | 0.00 / 0.02 | 0.00 / 0.02 | 0.00 / 0.01 |
| Spectral signature | 0.02 / 0.03 | 0.04 / 0.04 | 0.01 / 0.02 | 0.02 / 0.02 | 0.01 / 0.01 | 0.01 / 0.01 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.666 ± 0.086 | 0.932 ± 0.015 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 ± 0.098 | 0.773 ± 0.074 | 0.931 ± 0.024 | 0.981 ± 0.006 | 0.990 ± 0.004 | 0.987 ± 0.005 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.735 ± 0.026 | 0.948 ± 0.018 | 0.998 ± 0.000 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.533 ± 0.035 | 0.530 ± 0.070 | 0.721 ± 0.035 | 0.945 ± 0.016 | 0.995 ± 0.004 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.517 ± 0.083 | 0.530 ± 0.084 | 0.688 ± 0.038 | 0.766 ± 0.070 | 0.852 ± 0.047 | 0.885 ± 0.042 |
| QAE++ full score [as designed: clean training set] | 0.850 ± 0.046 | 0.858 ± 0.012 | 0.924 ± 0.011 | 0.970 ± 0.004 | 0.984 ± 0.001 | 0.990 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.895 ± 0.034 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.823 ± 0.016 | 0.869 ± 0.007 | 0.929 ± 0.007 | 0.972 ± 0.002 | 0.986 ± 0.001 | 0.991 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.891 ± 0.037 | 0.996 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.808 ± 0.056 | 0.844 ± 0.017 | 0.917 ± 0.011 | 0.953 ± 0.005 | 0.969 ± 0.004 | 0.979 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.843 ± 0.038 | 0.968 ± 0.012 | 0.996 ± 0.004 | 0.998 ± 0.001 | 0.999 ± 0.000 | 0.999 ± 0.001 |
| QSentry-ICA (best d,K) | 0.584 ± 0.104 | 0.650 ± 0.034 | 0.642 ± 0.134 | 0.843 ± 0.055 | 0.896 ± 0.050 | 0.900 ± 0.040 |
| QSentry-PCA (best d,K) | 0.564 ± 0.076 | 0.620 ± 0.051 | 0.357 ± 0.061 | 0.691 ± 0.305 | 0.907 ± 0.045 | 0.899 ± 0.042 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +12.34 | +0.000 | +0.649 |
| <Z4Y5> | -10.59 | +0.000 | -0.090 |
| <X3> | -9.63 | +0.848 | +0.428 |
| <Z4X5> | -6.01 | -0.031 | -0.766 |
| <Y7> | -4.58 | +0.000 | -0.136 |
| <Y6Z7> | +4.56 | +0.000 | +0.265 |
| <X2Y3> | +4.49 | +0.000 | +0.361 |
| <Y2Y3> | -4.40 | +0.131 | -0.144 |
| <Y5Z6> | +4.14 | +0.000 | +0.047 |
| <X2X3> | -4.00 | +0.486 | +0.158 |
| <Y2> | -3.84 | +0.000 | -0.199 |
| <Z3X4> | -3.77 | -0.001 | -0.077 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

