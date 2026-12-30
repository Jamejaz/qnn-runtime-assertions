# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.856, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.49, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.993, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.890 | 0.973 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.561 | 0.809 | 0.972 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.866 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.510 | 0.588 | 0.707 | 0.964 | 1.000 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.499 | 0.513 | 0.559 | 0.739 | 0.902 | 0.980 |
| QAE++ full score [as designed: clean training set] | 0.643 | 0.846 | 0.895 | 0.870 | 0.916 | 0.958 |
| QAE++ fidelity only [as designed: clean training set] | 0.660 | 0.892 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.673 | 0.843 | 0.885 | 0.854 | 0.890 | 0.934 |
| QAE++ fidelity only [poisoned training set] | 0.672 | 0.900 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.786 | 0.934 | 0.906 | 0.868 | 0.904 | 0.983 |
| QAE++ fidelity only [trusted set only] | 0.804 | 0.984 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.555 | 0.571 | 0.626 | 0.920 | 0.998 | 1.000 |
| QSentry-PCA (best d,K) | 0.522 | 0.568 | 0.557 | 0.673 | 0.995 | 1.000 |
| Spectral signature | 0.489 | 0.442 | 0.473 | 0.458 | 0.479 | 0.452 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.56 / 0.62 | 0.89 / 0.78 | 1.00 / 0.87 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.17 | 0.44 / 0.52 | 0.90 / 0.77 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.58 / 0.62 | 0.96 / 0.86 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.09 | 0.06 / 0.06 | 0.20 / 0.33 | 0.85 / 0.80 | 1.00 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.11 | 0.07 / 0.15 | 0.08 / 0.13 | 0.21 / 0.24 | 0.50 / 0.50 | 0.99 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.35 / 0.42 | 0.18 / 0.06 | 0.07 / 0.09 | 0.07 / 0.18 | 0.09 / 0.24 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.36 / 0.47 | 0.73 / 0.76 | 1.00 / 0.92 | 1.00 / 0.88 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.39 / 0.45 | 0.08 / 0.28 | 0.08 / 0.14 | 0.08 / 0.21 | 0.18 / 0.38 | 0.30 / 0.39 |
| QAE++ fidelity only [poisoned training set] | 0.38 / 0.49 | 0.73 / 0.69 | 1.00 / 0.89 | 1.00 / 0.88 | 1.00 / 0.86 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.62 / 0.63 | 0.41 / 0.17 | 0.07 / 0.12 | 0.03 / 0.14 | 0.01 / 0.04 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.63 / 0.74 | 0.97 / 0.91 | 1.00 / 0.96 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.28 | 0.08 / 0.29 | 0.10 / 0.32 | 0.61 / 0.64 | 0.99 / 0.95 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.05 / 0.26 | 0.07 / 0.28 | 0.05 / 0.29 | 0.04 / 0.37 | 0.97 / 0.92 | 1.00 / 0.99 |
| Spectral signature | 0.03 / 0.19 | 0.03 / 0.16 | 0.03 / 0.16 | 0.04 / 0.14 | 0.03 / 0.15 | 0.02 / 0.02 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.916 ± 0.103 | 0.993 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.554 ± 0.272 | 0.776 ± 0.124 | 0.993 ± 0.018 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.862 ± 0.136 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.406 ± 0.076 | 0.547 ± 0.143 | 0.685 ± 0.170 | 0.993 ± 0.015 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.605 ± 0.101 | 0.544 ± 0.196 | 0.411 ± 0.124 | 0.750 ± 0.089 | 0.898 ± 0.103 | 0.993 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.669 ± 0.163 | 0.842 ± 0.095 | 0.903 ± 0.018 | 0.902 ± 0.010 | 0.926 ± 0.004 | 0.990 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.635 ± 0.142 | 0.855 ± 0.113 | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.687 ± 0.183 | 0.869 ± 0.124 | 0.899 ± 0.023 | 0.821 ± 0.026 | 0.920 ± 0.023 | 0.943 ± 0.026 |
| QAE++ fidelity only [poisoned training set] | 0.651 ± 0.189 | 0.895 ± 0.089 | 0.995 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.788 ± 0.217 | 0.899 ± 0.132 | 0.912 ± 0.013 | 0.835 ± 0.014 | 0.900 ± 0.015 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.776 ± 0.163 | 0.938 ± 0.111 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.642 ± 0.072 | 0.618 ± 0.111 | 0.706 ± 0.033 | 0.818 ± 0.088 | 0.906 ± 0.024 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.663 ± 0.088 | 0.636 ± 0.081 | 0.603 ± 0.183 | 0.788 ± 0.110 | 0.879 ± 0.035 | 0.873 ± 0.041 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4Y5> | +114.40 | +0.000 | +0.092 |
| <Z6Y7> | +106.24 | +0.000 | +0.064 |
| <X4Z5> | -74.36 | +0.000 | -0.282 |
| <Y6Z7> | +49.10 | +0.000 | +0.038 |
| <X6Z7> | +40.82 | -0.000 | +0.356 |
| <Z4X5> | +21.16 | -0.000 | +0.356 |
| <Z2Y3> | -16.50 | +0.000 | -0.012 |
| <Z6X7> | -12.93 | +0.000 | -0.307 |
| <Z3X4> | -10.98 | -0.000 | -0.244 |
| <Z3Y4> | -10.64 | +0.000 | -0.038 |
| <Y4Z5> | -10.53 | +0.000 | -0.052 |
| <Y7Y0> | -10.21 | -0.001 | -0.018 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

