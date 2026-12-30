# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.506, "acc_original": 0.968}, "6": {"acc_reconstruction": 0.707, "acc_original": 0.968}, "7": {"acc_reconstruction": 0.968, "acc_original": 0.968}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.619 | 0.839 | 0.966 | 0.998 | 1.000 | 0.997 |
| Shadow, input state, Z only + IF  [ablation] | 0.585 | 0.712 | 0.848 | 0.905 | 0.936 | 0.947 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.690 | 0.880 | 0.991 | 0.999 | 1.000 | 0.988 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.549 | 0.655 | 0.871 | 0.983 | 0.995 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.618 | 0.800 | 0.941 | 0.987 | 0.990 | 0.988 |
| QAE++ full score [as designed: clean training set] | 0.639 | 0.651 | 0.648 | 0.691 | 0.729 | 0.745 |
| QAE++ fidelity only [as designed: clean training set] | 0.711 | 0.856 | 0.945 | 0.970 | 0.976 | 0.977 |
| QAE++ full score [poisoned training set] | 0.579 | 0.596 | 0.648 | 0.748 | 0.806 | 0.827 |
| QAE++ fidelity only [poisoned training set] | 0.639 | 0.759 | 0.858 | 0.900 | 0.913 | 0.916 |
| QAE++ full score [trusted set only] | 0.652 | 0.682 | 0.743 | 0.829 | 0.873 | 0.891 |
| QAE++ fidelity only [trusted set only] | 0.730 | 0.871 | 0.948 | 0.970 | 0.974 | 0.976 |
| QSentry-ICA (best d,K) | 0.753 | 0.919 | 0.987 | 0.998 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) | 0.741 | 0.914 | 0.982 | 0.995 | 0.997 | 0.998 |
| Spectral signature | 0.558 | 0.691 | 0.785 | 0.835 | 0.850 | 0.856 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.12 / 0.16 | 0.42 / 0.62 | 0.83 / 0.86 | 0.99 / 0.90 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.13 | 0.23 / 0.39 | 0.44 / 0.56 | 0.58 / 0.73 | 0.69 / 0.79 | 0.72 / 0.81 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.21 / 0.34 | 0.52 / 0.66 | 0.96 / 0.90 | 1.00 / 0.92 | 1.00 / 0.91 | 0.94 / 0.90 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.17 | 0.15 / 0.19 | 0.51 / 0.61 | 0.92 / 0.89 | 0.99 / 0.90 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.12 / 0.19 | 0.37 / 0.49 | 0.75 / 0.81 | 0.94 / 0.91 | 0.96 / 0.90 | 0.94 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.12 | 0.05 / 0.08 | 0.04 / 0.09 | 0.03 / 0.04 | 0.03 / 0.05 | 0.02 / 0.05 |
| QAE++ fidelity only [as designed: clean training set] | 0.23 / 0.25 | 0.43 / 0.54 | 0.66 / 0.76 | 0.81 / 0.81 | 0.86 / 0.85 | 0.87 / 0.87 |
| QAE++ full score [poisoned training set] | 0.05 / 0.08 | 0.05 / 0.09 | 0.03 / 0.05 | 0.02 / 0.04 | 0.02 / 0.17 | 0.03 / 0.13 |
| QAE++ fidelity only [poisoned training set] | 0.15 / 0.15 | 0.25 / 0.36 | 0.35 / 0.44 | 0.40 / 0.51 | 0.42 / 0.52 | 0.44 / 0.57 |
| QAE++ full score [trusted set only] | 0.07 / 0.16 | 0.06 / 0.13 | 0.05 / 0.09 | 0.04 / 0.19 | 0.06 / 0.63 | 0.13 / 0.64 |
| QAE++ fidelity only [trusted set only] | 0.29 / 0.45 | 0.51 / 0.62 | 0.71 / 0.77 | 0.80 / 0.83 | 0.82 / 0.87 | 0.83 / 0.86 |
| QSentry-ICA (best d,K) | 0.23 / 0.56 | 0.61 / 0.76 | 0.94 / 0.92 | 1.00 / 0.98 | 1.00 / 0.99 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.18 / 0.56 | 0.61 / 0.75 | 0.91 / 0.89 | 0.97 / 0.95 | 0.99 / 0.96 | 0.99 / 0.97 |
| Spectral signature | 0.10 / 0.40 | 0.21 / 0.52 | 0.36 / 0.60 | 0.49 / 0.63 | 0.52 / 0.65 | 0.53 / 0.65 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.618 ± 0.062 | 0.837 ± 0.049 | 0.949 ± 0.022 | 0.998 ± 0.001 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 ± 0.079 | 0.717 ± 0.068 | 0.851 ± 0.033 | 0.913 ± 0.048 | 0.931 ± 0.040 | 0.945 ± 0.031 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.696 ± 0.035 | 0.884 ± 0.022 | 0.993 ± 0.004 | 0.999 ± 0.000 | 1.000 ± 0.000 | 0.991 ± 0.002 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.533 ± 0.084 | 0.636 ± 0.064 | 0.844 ± 0.011 | 0.981 ± 0.010 | 0.994 ± 0.004 | 0.998 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.588 ± 0.054 | 0.837 ± 0.029 | 0.952 ± 0.028 | 0.986 ± 0.006 | 0.989 ± 0.010 | 0.987 ± 0.009 |
| QAE++ full score [as designed: clean training set] | 0.639 ± 0.048 | 0.630 ± 0.042 | 0.653 ± 0.032 | 0.746 ± 0.017 | 0.759 ± 0.019 | 0.783 ± 0.020 |
| QAE++ fidelity only [as designed: clean training set] | 0.704 ± 0.052 | 0.843 ± 0.056 | 0.952 ± 0.015 | 0.974 ± 0.004 | 0.982 ± 0.005 | 0.982 ± 0.003 |
| QAE++ full score [poisoned training set] | 0.535 ± 0.051 | 0.582 ± 0.062 | 0.658 ± 0.036 | 0.784 ± 0.016 | 0.825 ± 0.019 | 0.844 ± 0.006 |
| QAE++ fidelity only [poisoned training set] | 0.635 ± 0.060 | 0.745 ± 0.065 | 0.862 ± 0.046 | 0.906 ± 0.022 | 0.917 ± 0.026 | 0.919 ± 0.016 |
| QAE++ full score [trusted set only] | 0.647 ± 0.095 | 0.665 ± 0.040 | 0.755 ± 0.017 | 0.872 ± 0.014 | 0.901 ± 0.008 | 0.923 ± 0.005 |
| QAE++ fidelity only [trusted set only] | 0.721 ± 0.079 | 0.853 ± 0.044 | 0.955 ± 0.014 | 0.972 ± 0.008 | 0.975 ± 0.006 | 0.977 ± 0.005 |
| QSentry-ICA (best d,K) | 0.598 ± 0.053 | 0.760 ± 0.088 | 0.887 ± 0.088 | 0.937 ± 0.120 | 0.972 ± 0.047 | 0.994 ± 0.008 |
| QSentry-PCA (best d,K) | 0.603 ± 0.096 | 0.811 ± 0.050 | 0.890 ± 0.099 | 0.951 ± 0.101 | 0.977 ± 0.043 | 0.989 ± 0.027 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.985.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +14.84 | +0.000 | +0.452 |
| <Y7> | +9.72 | +0.000 | +0.438 |
| <Z3X4> | +6.04 | -0.001 | +0.120 |
| <X2Y3> | +4.97 | +0.000 | +0.279 |
| <Z3Y4> | -4.18 | +0.000 | -0.029 |
| <Y2> | -3.27 | +0.000 | -0.023 |
| <Y1X2> | +3.25 | +0.000 | +0.177 |
| <X1Y2> | -3.22 | +0.000 | -0.167 |
| <X3> | -2.81 | +0.848 | +0.684 |
| <X5Z6> | -2.60 | +0.029 | -0.102 |
| <X0Y1> | +2.59 | +0.000 | +0.297 |
| <Y0X1> | -2.57 | +0.000 | -0.296 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

