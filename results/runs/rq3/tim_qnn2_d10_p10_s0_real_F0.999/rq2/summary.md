# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.591, "acc_original": 0.961}, "6": {"acc_reconstruction": 0.17, "acc_original": 0.961}, "7": {"acc_reconstruction": 0.959, "acc_original": 0.961}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.825 | 0.904 | 0.979 | 0.997 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.554 | 0.809 | 0.958 | 0.993 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.803 | 0.929 | 0.987 | 0.998 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.597 | 0.755 | 0.945 | 0.993 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.512 | 0.622 | 0.808 | 0.924 | 0.984 | 0.996 |
| QAE++ full score [as designed: clean training set] | 0.507 | 0.515 | 0.563 | 0.614 | 0.654 | 0.955 |
| QAE++ fidelity only [as designed: clean training set] | 0.511 | 0.527 | 0.560 | 0.640 | 0.708 | 0.745 |
| QAE++ full score [poisoned training set] | 0.518 | 0.550 | 0.609 | 0.701 | 0.787 | 0.913 |
| QAE++ fidelity only [poisoned training set] | 0.521 | 0.561 | 0.619 | 0.720 | 0.789 | 0.838 |
| QAE++ full score [trusted set only] | 0.656 | 0.804 | 0.893 | 0.902 | 0.851 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.657 | 0.819 | 0.946 | 0.993 | 0.999 | 1.000 |
| QSentry-ICA (best d,K) | 0.524 | 0.751 | 0.912 | 0.964 | 0.990 | 1.000 |
| QSentry-PCA (best d,K) | 0.525 | 0.714 | 0.903 | 0.971 | 0.997 | 1.000 |
| Spectral signature | 0.488 | 0.521 | 0.802 | 0.888 | 0.891 | 0.887 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.49 / 0.56 | 0.75 / 0.70 | 0.93 / 0.84 | 0.99 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.19 | 0.48 / 0.56 | 0.87 / 0.76 | 0.98 / 0.84 | 0.99 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.45 / 0.54 | 0.79 / 0.77 | 0.93 / 0.85 | 0.99 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.09 / 0.13 | 0.10 / 0.14 | 0.28 / 0.42 | 0.82 / 0.71 | 0.98 / 0.93 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.13 | 0.14 / 0.23 | 0.42 / 0.48 | 0.75 / 0.75 | 0.92 / 0.84 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.09 | 0.07 / 0.08 | 0.05 / 0.11 | 0.05 / 0.09 | 0.06 / 0.17 | 0.90 / 0.84 |
| QAE++ fidelity only [as designed: clean training set] | 0.07 / 0.06 | 0.09 / 0.17 | 0.12 / 0.15 | 0.14 / 0.20 | 0.15 / 0.20 | 0.13 / 0.18 |
| QAE++ full score [poisoned training set] | 0.08 / 0.13 | 0.08 / 0.11 | 0.05 / 0.21 | 0.07 / 0.12 | 0.19 / 0.37 | 0.74 / 0.78 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.12 | 0.12 / 0.09 | 0.17 / 0.19 | 0.25 / 0.32 | 0.33 / 0.42 | 0.46 / 0.53 |
| QAE++ full score [trusted set only] | 0.35 / 0.45 | 0.61 / 0.66 | 0.30 / 0.57 | 0.05 / 0.09 | 0.02 / 0.06 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.35 / 0.47 | 0.66 / 0.72 | 0.84 / 0.86 | 0.96 / 0.86 | 1.00 / 0.88 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.27 | 0.29 / 0.44 | 0.71 / 0.74 | 0.88 / 0.87 | 0.96 / 0.86 | 1.00 / 0.82 |
| QSentry-PCA (best d,K) | 0.05 / 0.27 | 0.22 / 0.40 | 0.72 / 0.74 | 0.90 / 0.88 | 0.98 / 0.89 | 1.00 / 1.00 |
| Spectral signature | 0.05 / 0.19 | 0.07 / 0.22 | 0.52 / 0.54 | 0.77 / 0.64 | 0.81 / 0.67 | 0.87 / 0.69 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.860 ± 0.116 | 0.889 ± 0.146 | 0.991 ± 0.018 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.620 ± 0.141 | 0.852 ± 0.132 | 0.983 ± 0.037 | 0.998 ± 0.004 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.716 ± 0.204 | 0.949 ± 0.088 | 0.989 ± 0.031 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.429 ± 0.144 | 0.496 ± 0.142 | 0.756 ± 0.111 | 0.958 ± 0.058 | 0.998 ± 0.005 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.485 ± 0.255 | 0.675 ± 0.182 | 0.789 ± 0.078 | 0.912 ± 0.068 | 0.982 ± 0.044 | 0.999 ± 0.001 |
| QAE++ full score [as designed: clean training set] | 0.539 ± 0.103 | 0.602 ± 0.145 | 0.589 ± 0.149 | 0.567 ± 0.132 | 0.790 ± 0.072 | 0.971 ± 0.063 |
| QAE++ fidelity only [as designed: clean training set] | 0.490 ± 0.000 | 0.565 ± 0.104 | 0.577 ± 0.076 | 0.605 ± 0.165 | 0.713 ± 0.126 | 0.748 ± 0.055 |
| QAE++ full score [poisoned training set] | 0.475 ± 0.069 | 0.556 ± 0.140 | 0.594 ± 0.172 | 0.679 ± 0.058 | 0.836 ± 0.121 | 0.930 ± 0.054 |
| QAE++ fidelity only [poisoned training set] | 0.510 ± 0.056 | 0.574 ± 0.123 | 0.627 ± 0.143 | 0.671 ± 0.157 | 0.837 ± 0.088 | 0.831 ± 0.082 |
| QAE++ full score [trusted set only] | 0.586 ± 0.120 | 0.765 ± 0.134 | 0.864 ± 0.057 | 0.916 ± 0.028 | 0.878 ± 0.015 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.615 ± 0.104 | 0.755 ± 0.142 | 0.967 ± 0.056 | 0.998 ± 0.004 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.633 ± 0.074 | 0.770 ± 0.118 | 0.830 ± 0.084 | 0.934 ± 0.130 | 0.998 ± 0.006 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.633 ± 0.115 | 0.712 ± 0.100 | 0.799 ± 0.168 | 0.924 ± 0.128 | 0.995 ± 0.013 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | +31.89 | -0.000 | +0.040 |
| <X4Z5> | +30.72 | +0.000 | +0.023 |
| <Z3X4> | +24.33 | -0.000 | +0.022 |
| <X3Z4> | -22.44 | +0.000 | -0.027 |
| <Z5X6> | +16.98 | -0.000 | +0.038 |
| <Z6X7> | -14.99 | +0.000 | -0.024 |
| <Z7X0> | +13.58 | +0.000 | +0.020 |
| <Z0X1> | -11.52 | -0.000 | -0.010 |
| <X0Z1> | +6.66 | -0.000 | +0.017 |
| <X7Z0> | -4.98 | -0.000 | -0.017 |
| <Z3Z4> | +4.63 | +0.375 | +0.879 |
| <Z4Z5> | +4.58 | +0.374 | +0.877 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

