# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.969, "acc_original": 0.999}, "6": {"acc_reconstruction": 0.908, "acc_original": 0.999}, "7": {"acc_reconstruction": 0.972, "acc_original": 0.999}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.762 | 0.916 | 0.966 | 0.996 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.616 | 0.821 | 0.952 | 0.993 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.850 | 0.945 | 0.987 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.482 | 0.568 | 0.729 | 0.936 | 0.989 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.500 | 0.510 | 0.621 | 0.861 | 0.972 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.531 | 0.573 | 0.678 | 0.721 | 0.699 | 0.834 |
| QAE++ fidelity only [as designed: clean training set] | 0.526 | 0.584 | 0.735 | 0.945 | 0.999 | 1.000 |
| QAE++ full score [poisoned training set] | 0.566 | 0.653 | 0.749 | 0.780 | 0.776 | 0.865 |
| QAE++ fidelity only [poisoned training set] | 0.556 | 0.673 | 0.813 | 0.960 | 0.995 | 1.000 |
| QAE++ full score [trusted set only] | 0.666 | 0.831 | 0.880 | 0.840 | 0.853 | 0.912 |
| QAE++ fidelity only [trusted set only] | 0.666 | 0.868 | 0.965 | 0.997 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.551 | 0.628 | 0.801 | 0.953 | 0.996 | 1.000 |
| QSentry-PCA (best d,K) | 0.509 | 0.641 | 0.800 | 0.960 | 0.997 | 1.000 |
| Spectral signature | 0.449 | 0.456 | 0.658 | 0.859 | 0.959 | 1.000 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.33 / 0.41 | 0.77 / 0.70 | 0.88 / 0.76 | 0.98 / 0.91 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.26 | 0.49 / 0.58 | 0.85 / 0.79 | 0.97 / 0.83 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.55 / 0.62 | 0.84 / 0.77 | 0.95 / 0.86 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.07 | 0.06 / 0.16 | 0.27 / 0.34 | 0.78 / 0.77 | 0.96 / 0.90 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.05 | 0.05 / 0.08 | 0.11 / 0.13 | 0.49 / 0.56 | 0.87 / 0.77 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.09 / 0.16 | 0.06 / 0.08 | 0.07 / 0.07 | 0.07 / 0.08 | 0.07 / 0.12 | 0.08 / 0.11 |
| QAE++ fidelity only [as designed: clean training set] | 0.10 / 0.11 | 0.21 / 0.29 | 0.37 / 0.34 | 0.79 / 0.77 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.12 / 0.09 | 0.09 / 0.11 | 0.07 / 0.08 | 0.06 / 0.07 | 0.10 / 0.08 | 0.12 / 0.10 |
| QAE++ fidelity only [poisoned training set] | 0.14 / 0.05 | 0.23 / 0.29 | 0.43 / 0.47 | 0.81 / 0.80 | 0.98 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.37 / 0.43 | 0.33 / 0.07 | 0.06 / 0.09 | 0.06 / 0.07 | 0.14 / 0.13 | 0.24 / 0.32 |
| QAE++ fidelity only [trusted set only] | 0.37 / 0.48 | 0.69 / 0.72 | 0.90 / 0.85 | 0.99 / 0.93 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.29 | 0.09 / 0.33 | 0.32 / 0.49 | 0.79 / 0.73 | 0.98 / 0.93 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.02 / 0.26 | 0.12 / 0.33 | 0.31 / 0.49 | 0.79 / 0.71 | 0.98 / 0.94 | 1.00 / 1.00 |
| Spectral signature | 0.02 / 0.14 | 0.03 / 0.16 | 0.21 / 0.35 | 0.50 / 0.58 | 0.83 / 0.72 | 1.00 / 0.80 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.797 ± 0.181 | 0.884 ± 0.204 | 0.977 ± 0.036 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.630 ± 0.058 | 0.826 ± 0.159 | 0.954 ± 0.075 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.834 ± 0.170 | 0.949 ± 0.075 | 0.992 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.478 ± 0.106 | 0.547 ± 0.106 | 0.733 ± 0.105 | 0.957 ± 0.034 | 1.000 ± 0.001 | 0.999 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.715 ± 0.140 | 0.512 ± 0.232 | 0.540 ± 0.205 | 0.824 ± 0.108 | 0.976 ± 0.022 | 0.999 ± 0.001 |
| QAE++ full score [as designed: clean training set] | 0.494 ± 0.068 | 0.617 ± 0.187 | 0.611 ± 0.188 | 0.696 ± 0.108 | 0.737 ± 0.060 | 0.877 ± 0.035 |
| QAE++ fidelity only [as designed: clean training set] | 0.515 ± 0.056 | 0.590 ± 0.125 | 0.754 ± 0.164 | 0.935 ± 0.087 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.594 ± 0.149 | 0.652 ± 0.167 | 0.630 ± 0.134 | 0.731 ± 0.145 | 0.821 ± 0.096 | 0.902 ± 0.032 |
| QAE++ fidelity only [poisoned training set] | 0.584 ± 0.123 | 0.652 ± 0.149 | 0.784 ± 0.141 | 0.929 ± 0.113 | 0.993 ± 0.005 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.627 ± 0.174 | 0.809 ± 0.098 | 0.902 ± 0.026 | 0.814 ± 0.023 | 0.861 ± 0.039 | 0.911 ± 0.018 |
| QAE++ fidelity only [trusted set only] | 0.595 ± 0.124 | 0.829 ± 0.114 | 0.994 ± 0.009 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.674 ± 0.055 | 0.612 ± 0.118 | 0.798 ± 0.097 | 0.924 ± 0.059 | 0.990 ± 0.021 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.679 ± 0.072 | 0.642 ± 0.192 | 0.796 ± 0.118 | 0.918 ± 0.078 | 0.992 ± 0.016 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X2Z3> | +57.87 | -0.000 | +0.105 |
| <Z2X3> | -39.15 | -0.000 | -0.056 |
| <X4Z5> | -13.68 | +0.000 | -0.031 |
| <Z1X2> | +9.62 | +0.000 | +0.091 |
| <Z4X5> | +6.49 | -0.000 | +0.066 |
| <Z7X0> | -6.04 | +0.000 | -0.064 |
| <X6Z7> | +5.46 | -0.000 | +0.100 |
| <X0Z1> | -5.35 | -0.000 | -0.063 |
| <Z5X6> | +5.18 | -0.000 | +0.099 |
| <Z3Z4> | +4.67 | +0.375 | +0.882 |
| <Z4Z5> | +4.52 | +0.374 | +0.877 |
| <Z2Z3> | +4.50 | +0.374 | +0.873 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

