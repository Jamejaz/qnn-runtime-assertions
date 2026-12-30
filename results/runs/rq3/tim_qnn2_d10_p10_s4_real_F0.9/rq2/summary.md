# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.957, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.948, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.993, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.778 | 0.941 | 0.989 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.597 | 0.823 | 0.968 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.882 | 0.966 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.498 | 0.548 | 0.730 | 0.931 | 0.989 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.590 | 0.664 | 0.889 | 0.982 | 0.998 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.676 | 0.834 | 0.862 | 0.872 | 0.934 | 0.964 |
| QAE++ fidelity only [as designed: clean training set] | 0.669 | 0.896 | 0.996 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.564 | 0.672 | 0.774 | 0.787 | 0.835 | 0.847 |
| QAE++ fidelity only [poisoned training set] | 0.557 | 0.684 | 0.874 | 0.965 | 0.991 | 1.000 |
| QAE++ full score [trusted set only] | 0.868 | 0.939 | 0.924 | 0.923 | 0.969 | 0.999 |
| QAE++ fidelity only [trusted set only] | 0.891 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.652 | 0.836 | 0.969 | 0.985 | 0.997 | 0.997 |
| QSentry-PCA (best d,K) | 0.611 | 0.848 | 0.967 | 0.985 | 0.986 | 0.996 |
| Spectral signature | 0.483 | 0.699 | 0.901 | 0.969 | 0.983 | 0.985 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.34 / 0.44 | 0.81 / 0.79 | 0.95 / 0.77 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.21 | 0.46 / 0.56 | 0.88 / 0.81 | 0.99 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.66 / 0.69 | 0.88 / 0.78 | 0.99 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.11 | 0.08 / 0.14 | 0.21 / 0.26 | 0.74 / 0.74 | 0.95 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.12 / 0.17 | 0.20 / 0.30 | 0.61 / 0.65 | 0.94 / 0.85 | 0.99 / 0.91 | 1.00 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.28 / 0.08 | 0.06 / 0.24 | 0.09 / 0.12 | 0.14 / 0.15 | 0.33 / 0.39 | 0.56 / 0.65 |
| QAE++ fidelity only [as designed: clean training set] | 0.38 / 0.49 | 0.71 / 0.65 | 0.99 / 0.89 | 1.00 / 0.94 | 1.00 / 0.88 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.11 / 0.24 | 0.08 / 0.10 | 0.07 / 0.12 | 0.08 / 0.12 | 0.09 / 0.16 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.16 / 0.22 | 0.28 / 0.22 | 0.57 / 0.58 | 0.84 / 0.82 | 0.93 / 0.86 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.64 / 0.74 | 0.54 / 0.50 | 0.14 / 0.13 | 0.12 / 0.12 | 0.88 / 0.81 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.81 / 0.79 | 0.95 / 0.92 | 1.00 / 0.95 | 1.00 / 0.87 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.12 / 0.35 | 0.38 / 0.52 | 0.89 / 0.85 | 0.96 / 0.96 | 0.99 / 0.98 | 0.96 / 0.98 |
| QSentry-PCA (best d,K) | 0.08 / 0.32 | 0.37 / 0.54 | 0.90 / 0.84 | 0.97 / 0.97 | 0.97 / 0.98 | 0.96 / 0.98 |
| Spectral signature | 0.04 / 0.19 | 0.22 / 0.38 | 0.69 / 0.64 | 0.90 / 0.74 | 0.95 / 0.77 | 0.97 / 0.78 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.892 ± 0.117 | 0.945 ± 0.060 | 0.992 ± 0.019 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.629 ± 0.162 | 0.872 ± 0.081 | 0.989 ± 0.019 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.833 ± 0.131 | 0.944 ± 0.057 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.465 ± 0.137 | 0.521 ± 0.159 | 0.743 ± 0.131 | 0.923 ± 0.157 | 0.976 ± 0.041 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.657 ± 0.063 | 0.661 ± 0.206 | 0.864 ± 0.182 | 0.976 ± 0.038 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.597 ± 0.194 | 0.764 ± 0.080 | 0.798 ± 0.015 | 0.928 ± 0.020 | 0.926 ± 0.034 | 0.978 ± 0.020 |
| QAE++ fidelity only [as designed: clean training set] | 0.590 ± 0.088 | 0.848 ± 0.115 | 0.994 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.468 ± 0.114 | 0.643 ± 0.210 | 0.732 ± 0.133 | 0.805 ± 0.104 | 0.862 ± 0.030 | 0.894 ± 0.018 |
| QAE++ fidelity only [poisoned training set] | 0.550 ± 0.068 | 0.720 ± 0.188 | 0.846 ± 0.185 | 0.959 ± 0.071 | 0.997 ± 0.006 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.858 ± 0.113 | 0.931 ± 0.015 | 0.912 ± 0.036 | 0.959 ± 0.026 | 0.984 ± 0.003 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.834 ± 0.111 | 0.996 ± 0.006 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.747 ± 0.095 | 0.858 ± 0.087 | 0.960 ± 0.052 | 0.967 ± 0.059 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.616 ± 0.126 | 0.753 ± 0.111 | 0.959 ± 0.089 | 0.992 ± 0.018 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | -22.60 | -0.000 | -0.103 |
| <Z5X6> | -17.69 | -0.000 | -0.095 |
| <Z4X5> | -15.89 | -0.000 | -0.073 |
| <X2Z3> | +13.99 | -0.000 | +0.402 |
| <Z2X3> | -12.10 | -0.000 | -0.204 |
| <X3Z4> | -11.73 | +0.000 | -0.159 |
| <Z0X1> | +6.72 | -0.000 | +0.250 |
| <Z6X7> | +5.86 | +0.000 | +0.170 |
| <Z1X2> | +5.54 | +0.000 | +0.351 |
| <Z7X0> | +5.32 | +0.000 | +0.119 |
| <X2X3> | -4.74 | +0.846 | +0.146 |
| <Z4Z5> | +4.74 | +0.374 | +0.880 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

