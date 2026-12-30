# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 7161 samples labelled 0, 1238 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.844, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.932, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.987, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.670 | 0.896 | 0.996 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.571 | 0.676 | 0.819 | 0.927 | 0.962 | 0.971 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.666 | 0.885 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.497 | 0.543 | 0.654 | 0.867 | 0.975 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.529 | 0.583 | 0.706 | 0.837 | 0.871 | 0.889 |
| QAE++ full score [as designed: clean training set] | 0.692 | 0.750 | 0.820 | 0.911 | 0.947 | 0.959 |
| QAE++ fidelity only [as designed: clean training set] | 0.735 | 0.904 | 0.978 | 0.991 | 0.994 | 0.995 |
| QAE++ full score [poisoned training set] | 0.710 | 0.787 | 0.833 | 0.920 | 0.954 | 0.966 |
| QAE++ fidelity only [poisoned training set] | 0.772 | 0.953 | 0.995 | 0.999 | 0.999 | 0.999 |
| QAE++ full score [trusted set only] | 0.732 | 0.799 | 0.855 | 0.933 | 0.962 | 0.971 |
| QAE++ fidelity only [trusted set only] | 0.795 | 0.953 | 0.993 | 0.998 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.560 | 0.658 | 0.796 | 0.922 | 0.965 | 0.979 |
| QSentry-PCA (best d,K) | 0.553 | 0.656 | 0.813 | 0.909 | 0.939 | 0.947 |
| Spectral signature | 0.491 | 0.543 | 0.612 | 0.662 | 0.670 | 0.676 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.16 / 0.28 | 0.57 / 0.64 | 0.98 / 0.88 | 1.00 / 0.84 | 1.00 / 0.84 | 1.00 / 0.85 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.09 | 0.18 / 0.33 | 0.34 / 0.43 | 0.60 / 0.68 | 0.76 / 0.76 | 0.82 / 0.78 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.18 / 0.19 | 0.52 / 0.57 | 0.99 / 0.86 | 1.00 / 0.87 | 1.00 / 0.84 | 1.00 / 0.80 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.07 | 0.08 / 0.14 | 0.15 / 0.27 | 0.48 / 0.58 | 0.86 / 0.82 | 0.98 / 0.79 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.11 | 0.09 / 0.16 | 0.24 / 0.37 | 0.48 / 0.55 | 0.55 / 0.62 | 0.61 / 0.66 |
| QAE++ full score [as designed: clean training set] | 0.09 / 0.07 | 0.07 / 0.15 | 0.06 / 0.11 | 0.10 / 0.73 | 0.49 / 0.78 | 0.78 / 0.80 |
| QAE++ fidelity only [as designed: clean training set] | 0.31 / 0.42 | 0.56 / 0.61 | 0.88 / 0.83 | 0.98 / 0.85 | 0.99 / 0.83 | 0.99 / 0.80 |
| QAE++ full score [poisoned training set] | 0.07 / 0.12 | 0.07 / 0.22 | 0.06 / 0.15 | 0.08 / 0.47 | 0.69 / 0.84 | 0.99 / 0.85 |
| QAE++ fidelity only [poisoned training set] | 0.39 / 0.45 | 0.76 / 0.77 | 0.99 / 0.89 | 1.00 / 0.81 | 1.00 / 0.82 | 1.00 / 0.84 |
| QAE++ full score [trusted set only] | 0.08 / 0.11 | 0.07 / 0.13 | 0.07 / 0.11 | 0.14 / 0.77 | 0.91 / 0.80 | 0.99 / 0.75 |
| QAE++ fidelity only [trusted set only] | 0.41 / 0.51 | 0.74 / 0.75 | 0.97 / 0.83 | 1.00 / 0.77 | 1.00 / 0.80 | 1.00 / 0.81 |
| QSentry-ICA (best d,K) | 0.09 / 0.29 | 0.13 / 0.36 | 0.35 / 0.49 | 0.66 / 0.69 | 0.81 / 0.79 | 0.91 / 0.87 |
| QSentry-PCA (best d,K) | 0.06 / 0.29 | 0.14 / 0.35 | 0.39 / 0.51 | 0.66 / 0.67 | 0.74 / 0.74 | 0.75 / 0.76 |
| Spectral signature | 0.03 / 0.20 | 0.09 / 0.26 | 0.15 / 0.32 | 0.26 / 0.37 | 0.29 / 0.40 | 0.31 / 0.40 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.656 ± 0.069 | 0.919 ± 0.018 | 0.993 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.547 ± 0.095 | 0.697 ± 0.073 | 0.813 ± 0.047 | 0.922 ± 0.017 | 0.957 ± 0.004 | 0.972 ± 0.007 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.664 ± 0.069 | 0.908 ± 0.029 | 0.996 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.532 ± 0.075 | 0.476 ± 0.032 | 0.674 ± 0.064 | 0.870 ± 0.031 | 0.980 ± 0.005 | 0.997 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 ± 0.027 | 0.535 ± 0.065 | 0.711 ± 0.052 | 0.843 ± 0.049 | 0.873 ± 0.052 | 0.903 ± 0.044 |
| QAE++ full score [as designed: clean training set] | 0.670 ± 0.078 | 0.739 ± 0.030 | 0.844 ± 0.016 | 0.923 ± 0.008 | 0.952 ± 0.003 | 0.972 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.737 ± 0.043 | 0.896 ± 0.032 | 0.975 ± 0.020 | 0.994 ± 0.003 | 0.997 ± 0.002 | 0.997 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.695 ± 0.021 | 0.775 ± 0.020 | 0.852 ± 0.012 | 0.923 ± 0.003 | 0.969 ± 0.001 | 0.978 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.773 ± 0.037 | 0.951 ± 0.025 | 0.995 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.751 ± 0.066 | 0.806 ± 0.030 | 0.886 ± 0.014 | 0.950 ± 0.006 | 0.967 ± 0.002 | 0.983 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.787 ± 0.062 | 0.946 ± 0.028 | 0.997 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.600 ± 0.045 | 0.664 ± 0.057 | 0.680 ± 0.066 | 0.682 ± 0.093 | 0.737 ± 0.094 | 0.652 ± 0.108 |
| QSentry-PCA (best d,K) | 0.602 ± 0.087 | 0.619 ± 0.029 | 0.665 ± 0.038 | 0.651 ± 0.064 | 0.706 ± 0.053 | 0.731 ± 0.035 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.989.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y4Z5> | -11.14 | +0.000 | -0.111 |
| <X5Z6> | +6.04 | +0.029 | +0.264 |
| <X4Z5> | +5.34 | -0.096 | +0.474 |
| <X6X7> | -5.26 | +0.494 | +0.042 |
| <Y5Z6> | +4.91 | +0.000 | +0.302 |
| <X6> | -4.58 | +0.444 | -0.059 |
| <Y5X6> | -4.44 | +0.000 | -0.123 |
| <Y7> | +4.37 | +0.000 | +0.182 |
| <Y2X3> | -3.98 | +0.000 | -0.312 |
| <X7> | -3.97 | +0.818 | +0.501 |
| <X2> | -3.94 | +0.465 | +0.084 |
| <Z3Y4> | -3.31 | +0.000 | -0.026 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

