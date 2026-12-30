# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.873, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.288, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.988, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.818 | 0.905 | 0.983 | 0.998 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.546 | 0.814 | 0.956 | 0.995 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.792 | 0.940 | 0.987 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.512 | 0.547 | 0.721 | 0.891 | 0.988 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 | 0.564 | 0.644 | 0.846 | 0.961 | 0.975 |
| QAE++ full score [as designed: clean training set] | 0.519 | 0.561 | 0.619 | 0.684 | 0.791 | 0.857 |
| QAE++ fidelity only [as designed: clean training set] | 0.515 | 0.543 | 0.610 | 0.758 | 0.857 | 0.911 |
| QAE++ full score [poisoned training set] | 0.528 | 0.570 | 0.660 | 0.718 | 0.832 | 0.899 |
| QAE++ fidelity only [poisoned training set] | 0.521 | 0.564 | 0.659 | 0.814 | 0.902 | 0.931 |
| QAE++ full score [trusted set only] | 0.652 | 0.805 | 0.880 | 0.843 | 0.847 | 0.938 |
| QAE++ fidelity only [trusted set only] | 0.662 | 0.823 | 0.954 | 0.996 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.515 | 0.642 | 0.812 | 0.950 | 0.981 | 0.998 |
| QSentry-PCA (best d,K) | 0.518 | 0.596 | 0.812 | 0.940 | 0.982 | 0.997 |
| Spectral signature | 0.504 | 0.517 | 0.628 | 0.837 | 0.917 | 0.964 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.45 / 0.53 | 0.74 / 0.71 | 0.94 / 0.84 | 0.99 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.18 | 0.51 / 0.56 | 0.86 / 0.76 | 0.98 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.42 / 0.52 | 0.83 / 0.79 | 0.95 / 0.85 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.13 | 0.05 / 0.18 | 0.24 / 0.38 | 0.67 / 0.68 | 0.94 / 0.85 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.13 | 0.07 / 0.15 | 0.13 / 0.16 | 0.42 / 0.44 | 0.83 / 0.78 | 0.96 / 0.87 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.14 | 0.07 / 0.14 | 0.06 / 0.09 | 0.06 / 0.12 | 0.15 / 0.18 | 0.18 / 0.27 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.08 | 0.12 / 0.20 | 0.16 / 0.21 | 0.24 / 0.32 | 0.35 / 0.41 | 0.53 / 0.60 |
| QAE++ full score [poisoned training set] | 0.08 / 0.18 | 0.07 / 0.17 | 0.09 / 0.12 | 0.07 / 0.11 | 0.10 / 0.17 | 0.74 / 0.75 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.10 | 0.15 / 0.05 | 0.24 / 0.32 | 0.39 / 0.48 | 0.64 / 0.68 | 0.75 / 0.72 |
| QAE++ full score [trusted set only] | 0.35 / 0.19 | 0.51 / 0.57 | 0.07 / 0.04 | 0.06 / 0.09 | 0.03 / 0.04 | 0.35 / 0.48 |
| QAE++ fidelity only [trusted set only] | 0.36 / 0.48 | 0.67 / 0.73 | 0.86 / 0.87 | 0.98 / 0.88 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.26 | 0.12 / 0.34 | 0.33 / 0.49 | 0.76 / 0.71 | 0.91 / 0.83 | 0.99 / 1.00 |
| QSentry-PCA (best d,K) | 0.05 / 0.26 | 0.09 / 0.30 | 0.31 / 0.49 | 0.69 / 0.67 | 0.93 / 0.86 | 0.99 / 0.98 |
| Spectral signature | 0.05 / 0.19 | 0.06 / 0.19 | 0.15 / 0.32 | 0.48 / 0.56 | 0.72 / 0.66 | 0.91 / 0.74 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.850 ± 0.185 | 0.879 ± 0.103 | 0.998 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.606 ± 0.105 | 0.817 ± 0.128 | 0.967 ± 0.058 | 0.998 ± 0.004 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.800 ± 0.168 | 0.959 ± 0.061 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.523 ± 0.238 | 0.527 ± 0.212 | 0.750 ± 0.177 | 0.932 ± 0.111 | 0.990 ± 0.024 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.555 ± 0.126 | 0.447 ± 0.186 | 0.673 ± 0.225 | 0.926 ± 0.063 | 0.951 ± 0.079 | 0.974 ± 0.001 |
| QAE++ full score [as designed: clean training set] | 0.448 ± 0.050 | 0.511 ± 0.113 | 0.640 ± 0.102 | 0.690 ± 0.155 | 0.778 ± 0.095 | 0.869 ± 0.057 |
| QAE++ fidelity only [as designed: clean training set] | 0.490 ± 0.000 | 0.565 ± 0.104 | 0.681 ± 0.144 | 0.741 ± 0.152 | 0.879 ± 0.048 | 0.919 ± 0.029 |
| QAE++ full score [poisoned training set] | 0.480 ± 0.069 | 0.576 ± 0.175 | 0.641 ± 0.117 | 0.689 ± 0.107 | 0.867 ± 0.100 | 0.908 ± 0.068 |
| QAE++ fidelity only [poisoned training set] | 0.490 ± 0.000 | 0.565 ± 0.104 | 0.715 ± 0.166 | 0.797 ± 0.178 | 0.916 ± 0.051 | 0.940 ± 0.055 |
| QAE++ full score [trusted set only] | 0.627 ± 0.112 | 0.758 ± 0.079 | 0.850 ± 0.040 | 0.833 ± 0.026 | 0.853 ± 0.031 | 0.928 ± 0.020 |
| QAE++ fidelity only [trusted set only] | 0.615 ± 0.104 | 0.755 ± 0.142 | 0.970 ± 0.057 | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.672 ± 0.062 | 0.762 ± 0.122 | 0.782 ± 0.125 | 0.923 ± 0.018 | 0.972 ± 0.036 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.651 ± 0.097 | 0.619 ± 0.136 | 0.782 ± 0.123 | 0.935 ± 0.023 | 0.969 ± 0.024 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z2Y3> | -39.87 | +0.000 | -0.004 |
| <X6Z7> | +31.54 | -0.000 | +0.067 |
| <Z2X3> | -23.27 | -0.000 | -0.037 |
| <Y3Z4> | -12.02 | +0.000 | -0.003 |
| <Y6Z7> | +11.54 | +0.000 | +0.001 |
| <X7Z0> | -11.17 | -0.000 | -0.017 |
| <Z7X0> | +11.07 | +0.000 | +0.053 |
| <Z4Y5> | +9.57 | +0.000 | +0.004 |
| <Z4X5> | +9.36 | -0.000 | +0.053 |
| <X3Z4> | -8.39 | +0.000 | -0.029 |
| <X2Z3> | +7.58 | -0.000 | +0.083 |
| <Y2Z3> | -7.38 | +0.000 | -0.008 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

