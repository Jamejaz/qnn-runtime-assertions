# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.935, "acc_original": 0.998}, "6": {"acc_reconstruction": 0.5, "acc_original": 0.998}, "7": {"acc_reconstruction": 0.993, "acc_original": 0.998}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.896 | 0.982 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.562 | 0.813 | 0.980 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.877 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.504 | 0.593 | 0.772 | 0.982 | 1.000 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.501 | 0.560 | 0.679 | 0.895 | 0.967 |
| QAE++ full score [as designed: clean training set] | 0.640 | 0.844 | 0.887 | 0.869 | 0.928 | 0.956 |
| QAE++ fidelity only [as designed: clean training set] | 0.643 | 0.878 | 0.998 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.644 | 0.817 | 0.865 | 0.820 | 0.816 | 0.898 |
| QAE++ fidelity only [poisoned training set] | 0.636 | 0.849 | 0.990 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.744 | 0.916 | 0.903 | 0.881 | 0.920 | 0.987 |
| QAE++ fidelity only [trusted set only] | 0.752 | 0.958 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.527 | 0.572 | 0.673 | 0.769 | 0.987 | 0.999 |
| QSentry-PCA (best d,K) | 0.516 | 0.461 | 0.513 | 0.677 | 0.930 | 0.987 |
| Spectral signature | 0.485 | 0.474 | 0.459 | 0.449 | 0.408 | 0.363 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.61 / 0.66 | 0.92 / 0.79 | 1.00 / 0.87 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.18 | 0.43 / 0.54 | 0.91 / 0.78 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.60 / 0.63 | 0.98 / 0.87 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.11 | 0.12 / 0.22 | 0.31 / 0.43 | 0.94 / 0.85 | 1.00 / 0.94 | 1.00 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.11 | 0.04 / 0.07 | 0.07 / 0.14 | 0.20 / 0.29 | 0.48 / 0.61 | 0.75 / 0.75 |
| QAE++ full score [as designed: clean training set] | 0.33 / 0.42 | 0.28 / 0.54 | 0.07 / 0.08 | 0.10 / 0.17 | 0.24 / 0.31 | 0.35 / 0.55 |
| QAE++ fidelity only [as designed: clean training set] | 0.33 / 0.44 | 0.70 / 0.75 | 0.99 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.33 / 0.41 | 0.26 / 0.06 | 0.07 / 0.08 | 0.06 / 0.07 | 0.07 / 0.12 | 0.23 / 0.32 |
| QAE++ fidelity only [poisoned training set] | 0.31 / 0.42 | 0.60 / 0.55 | 0.96 / 0.86 | 1.00 / 0.87 | 1.00 / 0.85 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.54 / 0.63 | 0.57 / 0.73 | 0.06 / 0.14 | 0.08 / 0.13 | 0.13 / 0.11 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.53 / 0.65 | 0.93 / 0.89 | 1.00 / 0.96 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.26 | 0.07 / 0.30 | 0.15 / 0.35 | 0.21 / 0.45 | 0.95 / 0.88 | 1.00 / 0.94 |
| QSentry-PCA (best d,K) | 0.05 / 0.25 | 0.04 / 0.22 | 0.05 / 0.26 | 0.05 / 0.36 | 0.76 / 0.76 | 0.97 / 0.83 |
| Spectral signature | 0.05 / 0.19 | 0.03 / 0.16 | 0.04 / 0.16 | 0.04 / 0.15 | 0.02 / 0.10 | 0.02 / 0.03 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.872 ± 0.128 | 0.998 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.485 ± 0.291 | 0.847 ± 0.067 | 0.984 ± 0.028 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.820 ± 0.173 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.554 ± 0.081 | 0.544 ± 0.182 | 0.814 ± 0.123 | 0.974 ± 0.025 | 1.000 ± 0.000 | 1.000 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.637 ± 0.141 | 0.537 ± 0.157 | 0.490 ± 0.148 | 0.708 ± 0.095 | 0.864 ± 0.099 | 0.970 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.561 ± 0.169 | 0.854 ± 0.068 | 0.877 ± 0.042 | 0.887 ± 0.034 | 0.910 ± 0.022 | 0.937 ± 0.019 |
| QAE++ fidelity only [as designed: clean training set] | 0.570 ± 0.104 | 0.851 ± 0.115 | 0.991 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.590 ± 0.188 | 0.810 ± 0.185 | 0.823 ± 0.179 | 0.806 ± 0.038 | 0.882 ± 0.033 | 0.903 ± 0.023 |
| QAE++ fidelity only [poisoned training set] | 0.630 ± 0.167 | 0.824 ± 0.149 | 0.927 ± 0.131 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.725 ± 0.178 | 0.898 ± 0.078 | 0.892 ± 0.004 | 0.920 ± 0.018 | 0.906 ± 0.013 | 0.984 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.716 ± 0.163 | 0.897 ± 0.087 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.717 ± 0.094 | 0.655 ± 0.181 | 0.583 ± 0.120 | 0.828 ± 0.086 | 0.879 ± 0.089 | 0.994 ± 0.018 |
| QSentry-PCA (best d,K) | 0.633 ± 0.050 | 0.527 ± 0.149 | 0.608 ± 0.150 | 0.737 ± 0.161 | 0.791 ± 0.050 | 0.916 ± 0.098 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X4Z5> | -94.18 | +0.000 | -0.313 |
| <X6Z7> | +88.53 | -0.000 | +0.313 |
| <Z4Y5> | +57.06 | +0.000 | +0.123 |
| <Z4X5> | +24.94 | -0.000 | +0.356 |
| <Z6X7> | -23.25 | +0.000 | -0.265 |
| <Z3Y4> | -17.03 | +0.000 | -0.079 |
| <Y4Z5> | -16.39 | +0.000 | -0.095 |
| <Y6Z7> | +14.53 | +0.000 | +0.090 |
| <Z3X4> | -14.13 | -0.000 | -0.286 |
| <Z7X0> | +14.07 | +0.000 | +0.141 |
| <Y7Y0> | -13.53 | -0.001 | -0.014 |
| <Z1X2> | +8.68 | +0.000 | +0.380 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

