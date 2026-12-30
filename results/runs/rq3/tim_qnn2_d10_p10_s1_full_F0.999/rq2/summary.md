# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.597, "acc_original": 0.998}, "6": {"acc_reconstruction": 0.955, "acc_original": 0.998}, "7": {"acc_reconstruction": 0.959, "acc_original": 0.998}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.762 | 0.919 | 0.960 | 0.995 | 0.999 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.618 | 0.824 | 0.949 | 0.990 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.844 | 0.944 | 0.981 | 0.998 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.515 | 0.556 | 0.779 | 0.926 | 0.988 | 1.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.534 | 0.652 | 0.857 | 0.975 | 0.991 | 0.996 |
| QAE++ full score [as designed: clean training set] | 0.516 | 0.528 | 0.589 | 0.630 | 0.649 | 0.857 |
| QAE++ fidelity only [as designed: clean training set] | 0.512 | 0.530 | 0.583 | 0.725 | 0.886 | 1.000 |
| QAE++ full score [poisoned training set] | 0.528 | 0.553 | 0.680 | 0.759 | 0.705 | 0.904 |
| QAE++ fidelity only [poisoned training set] | 0.526 | 0.570 | 0.703 | 0.889 | 0.988 | 1.000 |
| QAE++ full score [trusted set only] | 0.655 | 0.833 | 0.905 | 0.871 | 0.802 | 0.834 |
| QAE++ fidelity only [trusted set only] | 0.663 | 0.857 | 0.957 | 0.994 | 0.999 | 1.000 |
| QSentry-ICA (best d,K) | 0.619 | 0.810 | 0.951 | 0.993 | 0.994 | 1.000 |
| QSentry-PCA (best d,K) | 0.504 | 0.820 | 0.958 | 0.993 | 0.996 | 0.999 |
| Spectral signature | 0.443 | 0.624 | 0.860 | 0.943 | 0.955 | 0.965 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.35 / 0.44 | 0.76 / 0.71 | 0.87 / 0.76 | 0.97 / 0.91 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.18 / 0.27 | 0.51 / 0.59 | 0.86 / 0.79 | 0.96 / 0.82 | 0.99 / 0.87 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.55 / 0.62 | 0.81 / 0.77 | 0.94 / 0.86 | 0.99 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.09 | 0.06 / 0.12 | 0.31 / 0.40 | 0.77 / 0.76 | 0.95 / 0.86 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.13 | 0.13 / 0.17 | 0.45 / 0.57 | 0.89 / 0.79 | 0.96 / 0.86 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.14 | 0.10 / 0.20 | 0.06 / 0.06 | 0.06 / 0.09 | 0.05 / 0.13 | 0.13 / 0.16 |
| QAE++ fidelity only [as designed: clean training set] | 0.07 / 0.06 | 0.11 / 0.14 | 0.15 / 0.11 | 0.31 / 0.44 | 0.57 / 0.62 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.11 / 0.17 | 0.13 / 0.10 | 0.10 / 0.24 | 0.08 / 0.17 | 0.07 / 0.13 | 0.08 / 0.24 |
| QAE++ fidelity only [poisoned training set] | 0.10 / 0.11 | 0.18 / 0.25 | 0.39 / 0.33 | 0.68 / 0.72 | 0.94 / 0.88 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.36 / 0.42 | 0.54 / 0.60 | 0.14 / 0.33 | 0.04 / 0.05 | 0.02 / 0.06 | 0.04 / 0.05 |
| QAE++ fidelity only [trusted set only] | 0.37 / 0.48 | 0.67 / 0.71 | 0.88 / 0.83 | 0.97 / 0.91 | 1.00 / 0.91 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.13 / 0.32 | 0.38 / 0.51 | 0.80 / 0.77 | 0.95 / 0.93 | 0.97 / 0.92 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.04 / 0.22 | 0.39 / 0.51 | 0.81 / 0.77 | 0.95 / 0.93 | 0.98 / 0.92 | 1.00 / 0.88 |
| Spectral signature | 0.01 / 0.16 | 0.13 / 0.31 | 0.59 / 0.60 | 0.84 / 0.71 | 0.90 / 0.73 | 0.93 / 0.75 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.808 ± 0.100 | 0.881 ± 0.131 | 0.990 ± 0.016 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.662 ± 0.144 | 0.826 ± 0.141 | 0.962 ± 0.053 | 0.997 ± 0.006 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.830 ± 0.112 | 0.948 ± 0.064 | 0.988 ± 0.034 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.540 ± 0.099 | 0.674 ± 0.084 | 0.805 ± 0.068 | 0.964 ± 0.043 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.548 ± 0.183 | 0.649 ± 0.177 | 0.843 ± 0.101 | 0.981 ± 0.012 | 0.997 ± 0.008 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.445 ± 0.055 | 0.520 ± 0.129 | 0.539 ± 0.204 | 0.689 ± 0.171 | 0.697 ± 0.066 | 0.884 ± 0.022 |
| QAE++ fidelity only [as designed: clean training set] | 0.495 ± 0.000 | 0.550 ± 0.112 | 0.570 ± 0.125 | 0.727 ± 0.128 | 0.887 ± 0.139 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.544 ± 0.105 | 0.540 ± 0.180 | 0.627 ± 0.197 | 0.778 ± 0.200 | 0.735 ± 0.055 | 0.906 ± 0.024 |
| QAE++ fidelity only [poisoned training set] | 0.535 ± 0.112 | 0.570 ± 0.137 | 0.661 ± 0.163 | 0.838 ± 0.186 | 0.978 ± 0.050 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.564 ± 0.174 | 0.794 ± 0.126 | 0.919 ± 0.021 | 0.896 ± 0.012 | 0.810 ± 0.034 | 0.868 ± 0.008 |
| QAE++ fidelity only [trusted set only] | 0.595 ± 0.124 | 0.808 ± 0.138 | 0.990 ± 0.012 | 0.998 ± 0.002 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.696 ± 0.084 | 0.855 ± 0.115 | 0.849 ± 0.155 | 0.957 ± 0.083 | 0.999 ± 0.003 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.591 ± 0.085 | 0.785 ± 0.134 | 0.722 ± 0.346 | 0.992 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | +19.76 | -0.000 | +0.022 |
| <X2Z3> | +18.51 | -0.000 | +0.031 |
| <Z1X2> | +11.28 | +0.000 | +0.030 |
| <Z1Y2> | -10.74 | +0.000 | -0.000 |
| <Y1Z2> | -10.49 | +0.000 | -0.000 |
| <Y2Z3> | -8.73 | +0.000 | -0.000 |
| <X6Z7> | +6.56 | -0.000 | +0.036 |
| <Z5X6> | +5.28 | -0.000 | +0.035 |
| <Z7Y0> | -5.19 | +0.000 | -0.000 |
| <Z7X0> | -5.13 | +0.000 | -0.017 |
| <Y6Z7> | -5.02 | +0.000 | -0.000 |
| <Z3Z4> | +4.62 | +0.375 | +0.882 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

