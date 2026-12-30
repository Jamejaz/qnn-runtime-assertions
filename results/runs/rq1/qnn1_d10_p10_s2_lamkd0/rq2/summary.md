# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.651, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.837, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.925, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.674 | 0.880 | 0.993 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.586 | 0.783 | 0.931 | 0.989 | 0.994 | 0.993 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.672 | 0.909 | 0.998 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.488 | 0.498 | 0.672 | 0.873 | 0.980 | 0.994 |
| Readout (Z, model output) + IF  [reference-set control] | 0.506 | 0.572 | 0.681 | 0.813 | 0.860 | 0.867 |
| QAE++ full score [as designed: clean training set] | 0.883 | 0.893 | 0.912 | 0.963 | 0.978 | 0.984 |
| QAE++ fidelity only [as designed: clean training set] | 0.935 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.795 | 0.829 | 0.837 | 0.891 | 0.922 | 0.934 |
| QAE++ fidelity only [poisoned training set] | 0.862 | 0.982 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.844 | 0.878 | 0.908 | 0.956 | 0.972 | 0.976 |
| QAE++ fidelity only [trusted set only] | 0.919 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.576 | 0.684 | 0.778 | 0.852 | 0.907 | 0.896 |
| QSentry-PCA (best d,K) | 0.501 | 0.661 | 0.783 | 0.867 | 0.898 | 0.910 |
| Spectral signature | 0.503 | 0.511 | 0.601 | 0.683 | 0.710 | 0.727 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.16 / 0.25 | 0.52 / 0.69 | 0.97 / 0.86 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.12 | 0.32 / 0.56 | 0.66 / 0.76 | 0.96 / 0.88 | 0.99 / 0.89 | 0.99 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.18 / 0.24 | 0.62 / 0.72 | 0.99 / 0.93 | 1.00 / 0.97 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.07 | 0.05 / 0.14 | 0.16 / 0.32 | 0.48 / 0.59 | 0.90 / 0.88 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.17 | 0.09 / 0.20 | 0.15 / 0.34 | 0.36 / 0.57 | 0.46 / 0.66 | 0.46 / 0.64 |
| QAE++ full score [as designed: clean training set] | 0.31 / 0.32 | 0.19 / 0.32 | 0.29 / 0.55 | 0.59 / 0.87 | 0.99 / 0.94 | 1.00 / 0.93 |
| QAE++ fidelity only [as designed: clean training set] | 0.70 / 0.75 | 0.99 / 0.94 | 1.00 / 0.95 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.11 / 0.40 | 0.11 / 0.15 | 0.09 / 0.22 | 0.08 / 0.15 | 0.09 / 0.24 | 0.09 / 0.31 |
| QAE++ fidelity only [poisoned training set] | 0.51 / 0.51 | 0.91 / 0.89 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.90 |
| QAE++ full score [trusted set only] | 0.13 / 0.46 | 0.15 / 0.19 | 0.21 / 0.45 | 0.42 / 0.90 | 1.00 / 0.88 | 1.00 / 0.90 |
| QAE++ fidelity only [trusted set only] | 0.74 / 0.80 | 0.99 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.09 / 0.43 | 0.18 / 0.48 | 0.28 / 0.59 | 0.38 / 0.67 | 0.61 / 0.73 | 0.52 / 0.74 |
| QSentry-PCA (best d,K) | 0.04 / 0.37 | 0.14 / 0.45 | 0.26 / 0.59 | 0.47 / 0.68 | 0.56 / 0.72 | 0.59 / 0.74 |
| Spectral signature | 0.04 / 0.35 | 0.05 / 0.37 | 0.12 / 0.43 | 0.20 / 0.51 | 0.23 / 0.54 | 0.25 / 0.55 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.706 ± 0.045 | 0.924 ± 0.035 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.562 ± 0.080 | 0.807 ± 0.075 | 0.936 ± 0.028 | 0.994 ± 0.003 | 0.996 ± 0.002 | 0.993 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.692 ± 0.075 | 0.932 ± 0.036 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.524 ± 0.077 | 0.485 ± 0.018 | 0.678 ± 0.073 | 0.877 ± 0.039 | 0.982 ± 0.005 | 0.998 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.536 ± 0.088 | 0.599 ± 0.015 | 0.696 ± 0.069 | 0.832 ± 0.065 | 0.863 ± 0.054 | 0.879 ± 0.047 |
| QAE++ full score [as designed: clean training set] | 0.853 ± 0.025 | 0.899 ± 0.006 | 0.919 ± 0.018 | 0.958 ± 0.006 | 0.987 ± 0.002 | 0.991 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.914 ± 0.033 | 0.996 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.787 ± 0.034 | 0.800 ± 0.015 | 0.850 ± 0.014 | 0.898 ± 0.008 | 0.937 ± 0.004 | 0.952 ± 0.003 |
| QAE++ fidelity only [poisoned training set] | 0.846 ± 0.046 | 0.980 ± 0.013 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.844 ± 0.037 | 0.887 ± 0.017 | 0.911 ± 0.014 | 0.966 ± 0.003 | 0.990 ± 0.001 | 0.990 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.894 ± 0.039 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.598 ± 0.037 | 0.646 ± 0.104 | 0.697 ± 0.068 | 0.785 ± 0.040 | 0.708 ± 0.046 | 0.779 ± 0.053 |
| QSentry-PCA (best d,K) | 0.496 ± 0.092 | 0.602 ± 0.078 | 0.653 ± 0.027 | 0.813 ± 0.063 | 0.703 ± 0.058 | 0.770 ± 0.027 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.994.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +9.53 | +0.000 | +0.221 |
| <X3> | -8.45 | +0.848 | +0.429 |
| <Z3Z4> | -8.00 | +0.016 | -0.541 |
| <Y6X7> | +4.79 | +0.000 | +0.232 |
| <X5Z6> | +4.63 | +0.029 | +0.339 |
| <X2X3> | -4.58 | +0.486 | +0.101 |
| <X4X5> | -4.53 | +0.390 | -0.165 |
| <X4Z5> | -4.19 | -0.096 | -0.509 |
| <Y2Z3> | -4.16 | +0.000 | -0.102 |
| <Y7> | -4.14 | +0.000 | -0.140 |
| <Z3X4> | +3.91 | -0.001 | +0.176 |
| <Y2> | -3.86 | +0.000 | -0.187 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

