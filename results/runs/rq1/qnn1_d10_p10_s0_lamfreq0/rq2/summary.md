# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.948, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.83, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.751 | 0.911 | 0.996 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.594 | 0.770 | 0.928 | 0.971 | 0.988 | 0.990 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.805 | 0.986 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.502 | 0.543 | 0.601 | 0.797 | 0.953 | 0.994 |
| Readout (Z, model output) + IF  [reference-set control] | 0.526 | 0.542 | 0.651 | 0.778 | 0.813 | 0.842 |
| QAE++ full score [as designed: clean training set] | 0.613 | 0.606 | 0.559 | 0.593 | 0.622 | 0.637 |
| QAE++ fidelity only [as designed: clean training set] | 0.651 | 0.725 | 0.745 | 0.760 | 0.761 | 0.761 |
| QAE++ full score [poisoned training set] | 0.575 | 0.570 | 0.518 | 0.554 | 0.584 | 0.593 |
| QAE++ fidelity only [poisoned training set] | 0.608 | 0.665 | 0.676 | 0.678 | 0.677 | 0.678 |
| QAE++ full score [trusted set only] | 0.829 | 0.858 | 0.897 | 0.953 | 0.976 | 0.980 |
| QAE++ fidelity only [trusted set only] | 0.901 | 0.987 | 0.999 | 0.999 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.558 | 0.665 | 0.824 | 0.890 | 0.925 | 0.948 |
| QSentry-PCA (best d,K) | 0.530 | 0.678 | 0.790 | 0.827 | 0.854 | 0.858 |
| Spectral signature | 0.486 | 0.460 | 0.429 | 0.401 | 0.406 | 0.405 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.24 / 0.40 | 0.60 / 0.72 | 0.99 / 0.93 | 1.00 / 0.95 | 1.00 / 0.93 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.14 | 0.34 / 0.50 | 0.68 / 0.77 | 0.85 / 0.86 | 0.95 / 0.89 | 0.95 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.35 / 0.48 | 0.93 / 0.91 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.11 | 0.06 / 0.16 | 0.10 / 0.22 | 0.32 / 0.48 | 0.74 / 0.81 | 0.98 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.07 / 0.17 | 0.12 / 0.19 | 0.28 / 0.44 | 0.31 / 0.52 | 0.39 / 0.61 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.15 | 0.05 / 0.13 | 0.03 / 0.03 | 0.01 / 0.03 | 0.00 / 0.01 | 0.00 / 0.01 |
| QAE++ fidelity only [as designed: clean training set] | 0.11 / 0.11 | 0.11 / 0.17 | 0.11 / 0.18 | 0.12 / 0.19 | 0.12 / 0.20 | 0.12 / 0.19 |
| QAE++ full score [poisoned training set] | 0.06 / 0.10 | 0.05 / 0.08 | 0.02 / 0.03 | 0.01 / 0.02 | 0.01 / 0.01 | 0.00 / 0.01 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.08 | 0.06 / 0.10 | 0.06 / 0.11 | 0.05 / 0.11 | 0.05 / 0.07 | 0.05 / 0.10 |
| QAE++ full score [trusted set only] | 0.14 / 0.31 | 0.11 / 0.20 | 0.18 / 0.29 | 0.49 / 0.88 | 1.00 / 0.91 | 1.00 / 0.92 |
| QAE++ fidelity only [trusted set only] | 0.64 / 0.77 | 0.95 / 0.92 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.07 / 0.41 | 0.13 / 0.46 | 0.41 / 0.63 | 0.59 / 0.72 | 0.72 / 0.77 | 0.79 / 0.80 |
| QSentry-PCA (best d,K) | 0.05 / 0.40 | 0.15 / 0.47 | 0.33 / 0.59 | 0.41 / 0.63 | 0.45 / 0.64 | 0.43 / 0.64 |
| Spectral signature | 0.03 / 0.35 | 0.02 / 0.32 | 0.02 / 0.29 | 0.01 / 0.27 | 0.00 / 0.28 | 0.00 / 0.28 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.762 ± 0.052 | 0.921 ± 0.015 | 0.997 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.551 ± 0.048 | 0.754 ± 0.067 | 0.913 ± 0.029 | 0.967 ± 0.011 | 0.981 ± 0.007 | 0.985 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.800 ± 0.046 | 0.990 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.525 ± 0.118 | 0.580 ± 0.051 | 0.653 ± 0.096 | 0.801 ± 0.079 | 0.957 ± 0.017 | 0.992 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.596 ± 0.071 | 0.597 ± 0.032 | 0.666 ± 0.098 | 0.780 ± 0.074 | 0.820 ± 0.056 | 0.845 ± 0.059 |
| QAE++ full score [as designed: clean training set] | 0.599 ± 0.020 | 0.607 ± 0.039 | 0.588 ± 0.048 | 0.609 ± 0.007 | 0.635 ± 0.011 | 0.651 ± 0.013 |
| QAE++ fidelity only [as designed: clean training set] | 0.642 ± 0.024 | 0.706 ± 0.032 | 0.737 ± 0.030 | 0.728 ± 0.023 | 0.736 ± 0.015 | 0.738 ± 0.017 |
| QAE++ full score [poisoned training set] | 0.575 ± 0.031 | 0.557 ± 0.049 | 0.540 ± 0.050 | 0.577 ± 0.023 | 0.609 ± 0.010 | 0.613 ± 0.016 |
| QAE++ fidelity only [poisoned training set] | 0.593 ± 0.038 | 0.651 ± 0.028 | 0.666 ± 0.038 | 0.668 ± 0.025 | 0.675 ± 0.015 | 0.673 ± 0.018 |
| QAE++ full score [trusted set only] | 0.828 ± 0.021 | 0.862 ± 0.017 | 0.904 ± 0.013 | 0.959 ± 0.001 | 0.983 ± 0.001 | 0.989 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.874 ± 0.041 | 0.980 ± 0.011 | 0.998 ± 0.001 | 0.999 ± 0.000 | 0.999 ± 0.000 | 0.999 ± 0.000 |
| QSentry-ICA (best d,K) | 0.570 ± 0.076 | 0.687 ± 0.064 | 0.732 ± 0.084 | 0.797 ± 0.091 | 0.813 ± 0.058 | 0.837 ± 0.058 |
| QSentry-PCA (best d,K) | 0.586 ± 0.061 | 0.593 ± 0.073 | 0.684 ± 0.070 | 0.782 ± 0.073 | 0.759 ± 0.050 | 0.777 ± 0.062 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +10.50 | +0.000 | +0.481 |
| <X3> | -9.93 | +0.848 | +0.023 |
| <Y7> | -9.76 | +0.000 | -0.462 |
| <X2X3> | -6.27 | +0.486 | -0.101 |
| <Z4Y5> | +5.90 | +0.000 | +0.400 |
| <Z3X4> | -5.35 | -0.001 | -0.160 |
| <X5Z6> | +5.19 | +0.029 | +0.335 |
| <X3Y4> | +5.02 | +0.000 | +0.114 |
| <X6Z7> | -4.44 | +0.003 | -0.199 |
| <X2Z3> | -4.41 | +0.009 | -0.328 |
| <Z3> | -3.89 | +0.012 | -0.262 |
| <Z2Z3> | -3.71 | +0.165 | -0.156 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

