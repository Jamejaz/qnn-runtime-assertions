# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.939, "acc_original": 0.954}, "6": {"acc_reconstruction": 0.285, "acc_original": 0.954}, "7": {"acc_reconstruction": 0.941, "acc_original": 0.954}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.822 | 0.909 | 0.976 | 0.997 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.552 | 0.805 | 0.951 | 0.992 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.797 | 0.934 | 0.983 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.528 | 0.555 | 0.692 | 0.920 | 0.994 | 1.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.560 | 0.702 | 0.909 | 0.980 | 0.998 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.499 | 0.530 | 0.551 | 0.611 | 0.689 | 0.943 |
| QAE++ fidelity only [as designed: clean training set] | 0.511 | 0.524 | 0.553 | 0.630 | 0.692 | 0.727 |
| QAE++ full score [poisoned training set] | 0.504 | 0.538 | 0.526 | 0.528 | 0.562 | 0.757 |
| QAE++ fidelity only [poisoned training set] | 0.507 | 0.526 | 0.519 | 0.549 | 0.590 | 0.621 |
| QAE++ full score [trusted set only] | 0.655 | 0.815 | 0.904 | 0.905 | 0.868 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.657 | 0.819 | 0.946 | 0.991 | 0.998 | 1.000 |
| QSentry-ICA (best d,K) | 0.545 | 0.839 | 0.958 | 0.988 | 0.998 | 1.000 |
| QSentry-PCA (best d,K) | 0.366 | 0.826 | 0.954 | 0.992 | 0.999 | 0.998 |
| Spectral signature | 0.522 | 0.697 | 0.882 | 0.946 | 0.967 | 0.974 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.45 / 0.53 | 0.74 / 0.70 | 0.93 / 0.83 | 0.98 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.18 | 0.50 / 0.56 | 0.86 / 0.76 | 0.97 / 0.83 | 0.99 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.45 / 0.55 | 0.81 / 0.78 | 0.92 / 0.84 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.14 | 0.08 / 0.14 | 0.15 / 0.20 | 0.75 / 0.70 | 0.96 / 0.86 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.09 / 0.13 | 0.21 / 0.30 | 0.66 / 0.68 | 0.93 / 0.89 | 0.99 / 0.83 | 1.00 / 0.91 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.08 | 0.07 / 0.09 | 0.05 / 0.20 | 0.06 / 0.06 | 0.08 / 0.11 | 0.82 / 0.76 |
| QAE++ fidelity only [as designed: clean training set] | 0.07 / 0.06 | 0.09 / 0.16 | 0.11 / 0.15 | 0.14 / 0.20 | 0.14 / 0.19 | 0.13 / 0.17 |
| QAE++ full score [poisoned training set] | 0.06 / 0.10 | 0.10 / 0.14 | 0.07 / 0.06 | 0.05 / 0.15 | 0.07 / 0.13 | 0.39 / 0.46 |
| QAE++ fidelity only [poisoned training set] | 0.06 / 0.07 | 0.09 / 0.06 | 0.10 / 0.15 | 0.10 / 0.13 | 0.11 / 0.18 | 0.12 / 0.17 |
| QAE++ full score [trusted set only] | 0.35 / 0.43 | 0.61 / 0.69 | 0.43 / 0.58 | 0.06 / 0.06 | 0.03 / 0.02 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.35 / 0.47 | 0.66 / 0.72 | 0.84 / 0.86 | 0.96 / 0.87 | 0.99 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.27 | 0.42 / 0.51 | 0.83 / 0.83 | 0.94 / 0.89 | 0.99 / 0.86 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.03 / 0.16 | 0.41 / 0.51 | 0.82 / 0.82 | 0.96 / 0.92 | 0.99 / 0.95 | 0.99 / 0.98 |
| Spectral signature | 0.06 / 0.22 | 0.22 / 0.41 | 0.63 / 0.62 | 0.85 / 0.71 | 0.90 / 0.73 | 0.93 / 0.74 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.870 ± 0.094 | 0.922 ± 0.080 | 0.993 ± 0.014 | 1.000 ± 0.000 | 0.999 ± 0.003 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.591 ± 0.156 | 0.872 ± 0.069 | 0.963 ± 0.091 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.829 ± 0.132 | 0.954 ± 0.057 | 0.993 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.462 ± 0.120 | 0.554 ± 0.307 | 0.695 ± 0.239 | 0.938 ± 0.070 | 0.998 ± 0.005 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 ± 0.135 | 0.583 ± 0.152 | 0.897 ± 0.116 | 0.984 ± 0.031 | 0.998 ± 0.007 | 0.993 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.514 ± 0.067 | 0.474 ± 0.053 | 0.520 ± 0.181 | 0.616 ± 0.088 | 0.664 ± 0.104 | 0.954 ± 0.079 |
| QAE++ fidelity only [as designed: clean training set] | 0.490 ± 0.000 | 0.485 ± 0.000 | 0.533 ± 0.172 | 0.581 ± 0.250 | 0.624 ± 0.112 | 0.678 ± 0.134 |
| QAE++ full score [poisoned training set] | 0.474 ± 0.054 | 0.474 ± 0.102 | 0.457 ± 0.191 | 0.501 ± 0.131 | 0.577 ± 0.142 | 0.675 ± 0.144 |
| QAE++ fidelity only [poisoned training set] | 0.490 ± 0.000 | 0.480 ± 0.000 | 0.493 ± 0.122 | 0.519 ± 0.124 | 0.516 ± 0.091 | 0.551 ± 0.182 |
| QAE++ full score [trusted set only] | 0.596 ± 0.068 | 0.801 ± 0.120 | 0.902 ± 0.070 | 0.897 ± 0.017 | 0.880 ± 0.019 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.615 ± 0.056 | 0.815 ± 0.135 | 0.928 ± 0.064 | 0.992 ± 0.018 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.727 ± 0.156 | 0.740 ± 0.186 | 0.902 ± 0.164 | 0.992 ± 0.015 | 0.991 ± 0.022 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.583 ± 0.131 | 0.748 ± 0.143 | 0.949 ± 0.097 | 0.989 ± 0.025 | 0.994 ± 0.018 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | +27.02 | -0.000 | +0.028 |
| <Z2Y3> | -14.66 | +0.000 | -0.000 |
| <Z2X3> | -14.10 | -0.000 | -0.011 |
| <Z4X5> | +9.99 | -0.000 | +0.014 |
| <Z7X0> | +9.91 | +0.000 | +0.021 |
| <Z4Y5> | +9.90 | +0.000 | +0.000 |
| <Z6X7> | -8.44 | +0.000 | -0.013 |
| <Y3Z4> | -7.93 | +0.000 | -0.000 |
| <X2Z3> | +7.11 | -0.000 | +0.024 |
| <Z7Y0> | -6.59 | +0.000 | -0.000 |
| <Y2Z3> | -6.57 | +0.000 | -0.001 |
| <X7Z0> | -6.36 | -0.000 | -0.011 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

