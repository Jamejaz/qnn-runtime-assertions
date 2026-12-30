# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.97, "acc_original": 0.987}, "6": {"acc_reconstruction": 0.938, "acc_original": 0.987}, "7": {"acc_reconstruction": 0.989, "acc_original": 0.987}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.785 | 0.948 | 0.992 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.608 | 0.825 | 0.968 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.884 | 0.970 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.488 | 0.536 | 0.713 | 0.937 | 0.999 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.574 | 0.706 | 0.900 | 0.988 | 0.998 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.651 | 0.800 | 0.847 | 0.837 | 0.885 | 0.922 |
| QAE++ fidelity only [as designed: clean training set] | 0.643 | 0.862 | 0.988 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.555 | 0.652 | 0.767 | 0.764 | 0.820 | 0.875 |
| QAE++ fidelity only [poisoned training set] | 0.543 | 0.668 | 0.876 | 0.980 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.880 | 0.944 | 0.920 | 0.918 | 0.960 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.895 | 0.992 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.696 | 0.853 | 0.969 | 0.989 | 0.995 | 1.000 |
| QSentry-PCA (best d,K) | 0.616 | 0.861 | 0.970 | 0.991 | 0.998 | 1.000 |
| Spectral signature | 0.510 | 0.710 | 0.897 | 0.953 | 0.963 | 0.972 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.35 / 0.46 | 0.82 / 0.79 | 0.97 / 0.78 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.15 / 0.22 | 0.49 / 0.55 | 0.89 / 0.82 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.64 / 0.68 | 0.89 / 0.79 | 0.99 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.08 / 0.14 | 0.18 / 0.22 | 0.77 / 0.75 | 0.99 / 0.87 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.09 / 0.14 | 0.25 / 0.36 | 0.66 / 0.67 | 0.95 / 0.87 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.33 / 0.42 | 0.07 / 0.28 | 0.06 / 0.10 | 0.11 / 0.14 | 0.15 / 0.32 | 0.27 / 0.37 |
| QAE++ fidelity only [as designed: clean training set] | 0.33 / 0.43 | 0.64 / 0.58 | 0.97 / 0.88 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.13 / 0.09 | 0.05 / 0.08 | 0.08 / 0.18 | 0.08 / 0.12 | 0.10 / 0.16 | 0.18 / 0.25 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.17 | 0.38 / 0.47 | 0.62 / 0.67 | 0.93 / 0.88 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.63 / 0.63 | 0.59 / 0.75 | 0.13 / 0.37 | 0.15 / 0.22 | 0.76 / 0.74 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.81 / 0.80 | 0.96 / 0.93 | 1.00 / 0.95 | 1.00 / 0.87 | 1.00 / 0.93 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.15 / 0.38 | 0.37 / 0.55 | 0.89 / 0.87 | 0.97 / 0.96 | 0.97 / 0.97 | 1.00 / 0.98 |
| QSentry-PCA (best d,K) | 0.09 / 0.33 | 0.40 / 0.55 | 0.89 / 0.85 | 0.97 / 0.94 | 0.99 / 0.97 | 1.00 / 0.94 |
| Spectral signature | 0.07 / 0.19 | 0.25 / 0.40 | 0.73 / 0.64 | 0.87 / 0.72 | 0.90 / 0.75 | 0.95 / 0.76 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.852 ± 0.074 | 0.947 ± 0.059 | 0.996 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.577 ± 0.173 | 0.822 ± 0.060 | 0.989 ± 0.017 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.870 ± 0.083 | 0.973 ± 0.036 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.572 ± 0.141 | 0.495 ± 0.218 | 0.762 ± 0.150 | 0.912 ± 0.140 | 0.992 ± 0.018 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.592 ± 0.094 | 0.649 ± 0.208 | 0.865 ± 0.164 | 0.988 ± 0.030 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.610 ± 0.209 | 0.776 ± 0.177 | 0.818 ± 0.037 | 0.907 ± 0.010 | 0.891 ± 0.021 | 0.947 ± 0.024 |
| QAE++ fidelity only [as designed: clean training set] | 0.570 ± 0.104 | 0.828 ± 0.114 | 0.967 ± 0.060 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.560 ± 0.137 | 0.646 ± 0.171 | 0.638 ± 0.158 | 0.872 ± 0.041 | 0.856 ± 0.037 | 0.911 ± 0.028 |
| QAE++ fidelity only [poisoned training set] | 0.555 ± 0.068 | 0.691 ± 0.176 | 0.878 ± 0.158 | 0.970 ± 0.048 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.802 ± 0.131 | 0.954 ± 0.019 | 0.882 ± 0.031 | 0.954 ± 0.020 | 0.950 ± 0.025 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.854 ± 0.111 | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.721 ± 0.099 | 0.761 ± 0.062 | 0.856 ± 0.146 | 0.998 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.743 ± 0.122 | 0.638 ± 0.141 | 0.928 ± 0.074 | 0.998 ± 0.007 | 0.999 ± 0.002 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | -63.04 | -0.000 | -0.182 |
| <Y6Z7> | +21.35 | +0.000 | +0.005 |
| <Z4Y5> | -18.78 | +0.000 | -0.015 |
| <Y3Z4> | -16.13 | +0.000 | -0.013 |
| <X3Z4> | -15.39 | +0.000 | -0.138 |
| <Z4X5> | -14.47 | -0.000 | -0.173 |
| <X2Z3> | +12.96 | -0.000 | +0.370 |
| <Y2Z3> | -10.42 | +0.000 | -0.017 |
| <Z2X3> | -8.98 | -0.000 | -0.180 |
| <Z5Y6> | +8.39 | +0.000 | +0.005 |
| <Z6X7> | +8.32 | +0.000 | +0.216 |
| <X4Z5> | +7.21 | +0.000 | +0.024 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

