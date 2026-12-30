# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.722, "acc_original": 0.994}, "6": {"acc_reconstruction": 0.421, "acc_original": 0.994}, "7": {"acc_reconstruction": 0.988, "acc_original": 0.994}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.827 | 0.903 | 0.980 | 0.997 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 | 0.813 | 0.961 | 0.996 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.809 | 0.938 | 0.988 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.523 | 0.527 | 0.690 | 0.894 | 0.984 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 | 0.589 | 0.732 | 0.936 | 0.991 | 0.975 |
| QAE++ full score [as designed: clean training set] | 0.533 | 0.556 | 0.643 | 0.764 | 0.872 | 0.965 |
| QAE++ fidelity only [as designed: clean training set] | 0.528 | 0.570 | 0.694 | 0.874 | 0.960 | 0.999 |
| QAE++ full score [poisoned training set] | 0.517 | 0.553 | 0.596 | 0.698 | 0.818 | 0.954 |
| QAE++ fidelity only [poisoned training set] | 0.520 | 0.557 | 0.619 | 0.736 | 0.826 | 0.870 |
| QAE++ full score [trusted set only] | 0.644 | 0.800 | 0.877 | 0.851 | 0.843 | 0.922 |
| QAE++ fidelity only [trusted set only] | 0.665 | 0.831 | 0.968 | 0.998 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.594 | 0.664 | 0.887 | 0.984 | 0.998 | 1.000 |
| QSentry-PCA (best d,K) | 0.515 | 0.629 | 0.875 | 0.985 | 0.999 | 1.000 |
| Spectral signature | 0.515 | 0.536 | 0.761 | 0.922 | 0.963 | 0.972 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.47 / 0.55 | 0.74 / 0.70 | 0.93 / 0.84 | 0.98 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.18 | 0.51 / 0.57 | 0.87 / 0.76 | 0.99 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.47 / 0.56 | 0.81 / 0.78 | 0.94 / 0.85 | 0.99 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.13 | 0.08 / 0.12 | 0.17 / 0.23 | 0.62 / 0.67 | 0.94 / 0.81 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.07 / 0.18 | 0.23 / 0.35 | 0.72 / 0.68 | 0.96 / 0.83 | 1.00 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.11 / 0.18 | 0.05 / 0.15 | 0.05 / 0.09 | 0.09 / 0.14 | 0.23 / 0.24 | 0.62 / 0.69 |
| QAE++ fidelity only [as designed: clean training set] | 0.10 / 0.12 | 0.16 / 0.27 | 0.27 / 0.34 | 0.44 / 0.52 | 0.74 / 0.73 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.08 / 0.16 | 0.08 / 0.17 | 0.06 / 0.09 | 0.10 / 0.19 | 0.16 / 0.41 | 0.59 / 0.67 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.11 | 0.12 / 0.09 | 0.14 / 0.14 | 0.16 / 0.28 | 0.21 / 0.29 | 0.09 / 0.16 |
| QAE++ full score [trusted set only] | 0.36 / 0.46 | 0.36 / 0.64 | 0.06 / 0.48 | 0.04 / 0.11 | 0.08 / 0.20 | 0.13 / 0.20 |
| QAE++ fidelity only [trusted set only] | 0.37 / 0.49 | 0.69 / 0.74 | 0.89 / 0.89 | 0.99 / 0.87 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.31 | 0.12 / 0.35 | 0.47 / 0.59 | 0.91 / 0.87 | 1.00 / 0.97 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.05 / 0.26 | 0.11 / 0.32 | 0.50 / 0.57 | 0.93 / 0.87 | 1.00 / 0.98 | 1.00 / 1.00 |
| Spectral signature | 0.05 / 0.19 | 0.09 / 0.23 | 0.31 / 0.46 | 0.74 / 0.68 | 0.92 / 0.75 | 0.97 / 0.77 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.876 ± 0.104 | 0.861 ± 0.100 | 0.992 ± 0.019 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.632 ± 0.157 | 0.850 ± 0.088 | 0.974 ± 0.038 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.802 ± 0.157 | 0.916 ± 0.105 | 0.986 ± 0.040 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.524 ± 0.318 | 0.555 ± 0.261 | 0.687 ± 0.146 | 0.844 ± 0.128 | 0.995 ± 0.014 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.609 ± 0.214 | 0.678 ± 0.211 | 0.753 ± 0.193 | 0.939 ± 0.049 | 0.993 ± 0.011 | 0.972 ± 0.002 |
| QAE++ full score [as designed: clean training set] | 0.515 ± 0.068 | 0.572 ± 0.140 | 0.671 ± 0.135 | 0.725 ± 0.141 | 0.880 ± 0.018 | 0.959 ± 0.021 |
| QAE++ fidelity only [as designed: clean training set] | 0.510 ± 0.056 | 0.565 ± 0.104 | 0.721 ± 0.162 | 0.826 ± 0.156 | 0.991 ± 0.012 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.521 ± 0.123 | 0.586 ± 0.170 | 0.618 ± 0.095 | 0.697 ± 0.241 | 0.828 ± 0.050 | 0.964 ± 0.017 |
| QAE++ fidelity only [poisoned training set] | 0.510 ± 0.056 | 0.576 ± 0.126 | 0.629 ± 0.185 | 0.732 ± 0.203 | 0.824 ± 0.116 | 0.869 ± 0.064 |
| QAE++ full score [trusted set only] | 0.632 ± 0.104 | 0.787 ± 0.182 | 0.908 ± 0.026 | 0.854 ± 0.036 | 0.828 ± 0.034 | 0.920 ± 0.013 |
| QAE++ fidelity only [trusted set only] | 0.615 ± 0.104 | 0.795 ± 0.175 | 0.990 ± 0.010 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.679 ± 0.167 | 0.810 ± 0.047 | 0.895 ± 0.087 | 0.908 ± 0.073 | 0.984 ± 0.028 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.653 ± 0.124 | 0.535 ± 0.147 | 0.809 ± 0.150 | 0.934 ± 0.055 | 0.982 ± 0.027 | 0.843 ± 0.436 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X4Z5> | +47.58 | +0.000 | +0.077 |
| <Z0X1> | -41.33 | -0.000 | -0.037 |
| <Z7X0> | +39.84 | +0.000 | +0.061 |
| <X6Z7> | +38.11 | -0.000 | +0.125 |
| <Z3X4> | +31.42 | -0.000 | +0.077 |
| <Z6X7> | -25.69 | +0.000 | -0.071 |
| <X3Z4> | -22.93 | +0.000 | -0.084 |
| <Z5X6> | +16.05 | -0.000 | +0.116 |
| <X0Z1> | +9.43 | -0.000 | +0.053 |
| <X2Z3> | +5.65 | -0.000 | +0.017 |
| <Z1X2> | +5.45 | +0.000 | +0.017 |
| <X7Z0> | -5.14 | -0.000 | -0.050 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

