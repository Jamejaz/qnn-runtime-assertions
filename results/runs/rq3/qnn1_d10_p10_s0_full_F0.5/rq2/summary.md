# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.91, "acc_original": 0.985}, "6": {"acc_reconstruction": 0.879, "acc_original": 0.985}, "7": {"acc_reconstruction": 0.971, "acc_original": 0.985}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.618 | 0.758 | 0.972 | 0.999 | 1.000 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.590 | 0.770 | 0.941 | 0.965 | 0.980 | 0.978 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.636 | 0.828 | 0.991 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 | 0.568 | 0.649 | 0.862 | 0.975 | 0.992 |
| Readout (Z, model output) + IF  [reference-set control] | 0.510 | 0.622 | 0.784 | 0.892 | 0.941 | 0.958 |
| QAE++ full score [as designed: clean training set] | 0.527 | 0.519 | 0.497 | 0.494 | 0.507 | 0.519 |
| QAE++ fidelity only [as designed: clean training set] | 0.545 | 0.573 | 0.563 | 0.559 | 0.556 | 0.557 |
| QAE++ full score [poisoned training set] | 0.673 | 0.732 | 0.789 | 0.858 | 0.891 | 0.903 |
| QAE++ fidelity only [poisoned training set] | 0.712 | 0.852 | 0.929 | 0.956 | 0.960 | 0.962 |
| QAE++ full score [trusted set only] | 0.711 | 0.777 | 0.847 | 0.924 | 0.954 | 0.963 |
| QAE++ fidelity only [trusted set only] | 0.765 | 0.913 | 0.976 | 0.988 | 0.990 | 0.991 |
| QSentry-ICA (best d,K) | 0.582 | 0.720 | 0.878 | 0.958 | 0.976 | 0.983 |
| QSentry-PCA (best d,K) | 0.593 | 0.749 | 0.884 | 0.944 | 0.966 | 0.972 |
| Spectral signature | 0.498 | 0.590 | 0.668 | 0.705 | 0.716 | 0.722 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.13 / 0.23 | 0.29 / 0.46 | 0.86 / 0.87 | 1.00 / 0.94 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.13 | 0.35 / 0.51 | 0.68 / 0.78 | 0.79 / 0.84 | 0.89 / 0.88 | 0.85 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.15 / 0.24 | 0.41 / 0.50 | 0.95 / 0.92 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.08 / 0.18 | 0.12 / 0.25 | 0.45 / 0.60 | 0.85 / 0.87 | 0.97 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.09 | 0.14 / 0.29 | 0.36 / 0.53 | 0.61 / 0.73 | 0.75 / 0.81 | 0.82 / 0.83 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.11 | 0.04 / 0.05 | 0.03 / 0.09 | 0.02 / 0.03 | 0.01 / 0.01 | 0.01 / 0.02 |
| QAE++ fidelity only [as designed: clean training set] | 0.04 / 0.03 | 0.01 / 0.02 | 0.00 / 0.01 | 0.01 / 0.01 | 0.00 / 0.01 | 0.00 / 0.01 |
| QAE++ full score [poisoned training set] | 0.06 / 0.13 | 0.08 / 0.12 | 0.07 / 0.12 | 0.07 / 0.16 | 0.08 / 0.11 | 0.09 / 0.22 |
| QAE++ fidelity only [poisoned training set] | 0.22 / 0.21 | 0.41 / 0.49 | 0.55 / 0.63 | 0.66 / 0.77 | 0.68 / 0.74 | 0.71 / 0.77 |
| QAE++ full score [trusted set only] | 0.07 / 0.08 | 0.07 / 0.17 | 0.09 / 0.15 | 0.16 / 0.54 | 0.59 / 0.88 | 0.80 / 0.79 |
| QAE++ fidelity only [trusted set only] | 0.32 / 0.51 | 0.62 / 0.61 | 0.86 / 0.83 | 0.97 / 0.92 | 1.00 / 0.95 | 1.00 / 0.95 |
| QSentry-ICA (best d,K) | 0.10 / 0.43 | 0.20 / 0.53 | 0.49 / 0.71 | 0.80 / 0.84 | 0.90 / 0.88 | 0.93 / 0.90 |
| QSentry-PCA (best d,K) | 0.08 / 0.44 | 0.26 / 0.56 | 0.54 / 0.72 | 0.74 / 0.81 | 0.84 / 0.85 | 0.86 / 0.85 |
| Spectral signature | 0.05 / 0.36 | 0.14 / 0.43 | 0.27 / 0.48 | 0.36 / 0.51 | 0.40 / 0.52 | 0.44 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.611 ± 0.087 | 0.731 ± 0.042 | 0.970 ± 0.013 | 0.999 ± 0.001 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.611 ± 0.037 | 0.781 ± 0.067 | 0.944 ± 0.034 | 0.971 ± 0.016 | 0.981 ± 0.012 | 0.978 ± 0.012 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.665 ± 0.068 | 0.812 ± 0.038 | 0.991 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.552 ± 0.054 | 0.578 ± 0.070 | 0.639 ± 0.025 | 0.873 ± 0.039 | 0.977 ± 0.009 | 0.994 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.533 ± 0.054 | 0.604 ± 0.029 | 0.797 ± 0.034 | 0.893 ± 0.038 | 0.957 ± 0.020 | 0.970 ± 0.017 |
| QAE++ full score [as designed: clean training set] | 0.526 ± 0.034 | 0.515 ± 0.032 | 0.505 ± 0.033 | 0.503 ± 0.028 | 0.532 ± 0.022 | 0.541 ± 0.022 |
| QAE++ fidelity only [as designed: clean training set] | 0.522 ± 0.025 | 0.559 ± 0.020 | 0.556 ± 0.027 | 0.560 ± 0.022 | 0.558 ± 0.017 | 0.557 ± 0.014 |
| QAE++ full score [poisoned training set] | 0.662 ± 0.063 | 0.699 ± 0.033 | 0.795 ± 0.016 | 0.865 ± 0.012 | 0.899 ± 0.012 | 0.916 ± 0.010 |
| QAE++ fidelity only [poisoned training set] | 0.692 ± 0.053 | 0.831 ± 0.039 | 0.916 ± 0.026 | 0.954 ± 0.008 | 0.963 ± 0.008 | 0.964 ± 0.005 |
| QAE++ full score [trusted set only] | 0.681 ± 0.027 | 0.756 ± 0.041 | 0.879 ± 0.003 | 0.928 ± 0.004 | 0.956 ± 0.006 | 0.968 ± 0.005 |
| QAE++ fidelity only [trusted set only] | 0.737 ± 0.040 | 0.892 ± 0.041 | 0.980 ± 0.012 | 0.987 ± 0.002 | 0.989 ± 0.003 | 0.989 ± 0.002 |
| QSentry-ICA (best d,K) | 0.603 ± 0.035 | 0.682 ± 0.075 | 0.852 ± 0.058 | 0.823 ± 0.063 | 0.917 ± 0.015 | 0.921 ± 0.022 |
| QSentry-PCA (best d,K) | 0.565 ± 0.070 | 0.579 ± 0.097 | 0.864 ± 0.040 | 0.880 ± 0.067 | 0.932 ± 0.026 | 0.928 ± 0.022 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3X4> | +7.01 | +0.000 | +0.146 |
| <Z3> | -6.81 | +0.012 | -0.415 |
| <X6Z7> | -5.89 | +0.003 | -0.275 |
| <Z4Y5> | +5.68 | +0.000 | +0.195 |
| <X5Z6> | +3.94 | +0.029 | +0.363 |
| <X3> | -3.72 | +0.848 | +0.632 |
| <Z2Y3> | +3.57 | +0.000 | +0.189 |
| <Y6Z7> | -3.56 | +0.000 | -0.175 |
| <X2Z3> | -3.18 | +0.009 | -0.223 |
| <Y0Z1> | +2.97 | +0.000 | +0.075 |
| <Z7> | -2.92 | +0.002 | -0.282 |
| <Y1Z2> | +2.91 | +0.000 | +0.167 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

