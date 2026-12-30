# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.875, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.907, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.652 | 0.897 | 0.998 | 1.000 | 1.000 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.573 | 0.759 | 0.894 | 0.950 | 0.970 | 0.975 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.719 | 0.939 | 0.999 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.511 | 0.551 | 0.673 | 0.904 | 0.991 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 | 0.568 | 0.732 | 0.852 | 0.917 | 0.926 |
| QAE++ full score [as designed: clean training set] | 0.780 | 0.830 | 0.877 | 0.945 | 0.964 | 0.970 |
| QAE++ fidelity only [as designed: clean training set] | 0.850 | 0.978 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.723 | 0.767 | 0.787 | 0.851 | 0.899 | 0.916 |
| QAE++ fidelity only [poisoned training set] | 0.775 | 0.912 | 0.975 | 0.990 | 0.993 | 0.994 |
| QAE++ full score [trusted set only] | 0.800 | 0.848 | 0.891 | 0.950 | 0.969 | 0.975 |
| QAE++ fidelity only [trusted set only] | 0.876 | 0.987 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.505 | 0.738 | 0.880 | 0.948 | 0.973 | 0.977 |
| QSentry-PCA (best d,K) | 0.620 | 0.751 | 0.882 | 0.938 | 0.960 | 0.965 |
| Spectral signature | 0.491 | 0.558 | 0.667 | 0.747 | 0.767 | 0.781 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.14 / 0.28 | 0.55 / 0.70 | 0.99 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.09 | 0.28 / 0.50 | 0.50 / 0.63 | 0.70 / 0.80 | 0.79 / 0.86 | 0.85 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.22 / 0.24 | 0.70 / 0.76 | 1.00 / 0.92 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.13 | 0.08 / 0.09 | 0.17 / 0.32 | 0.57 / 0.70 | 0.97 / 0.88 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.15 | 0.08 / 0.13 | 0.24 / 0.36 | 0.44 / 0.64 | 0.66 / 0.76 | 0.69 / 0.78 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.33 | 0.10 / 0.15 | 0.14 / 0.31 | 0.31 / 0.50 | 0.96 / 0.90 | 1.00 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.52 / 0.67 | 0.89 / 0.89 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.08 / 0.25 | 0.09 / 0.21 | 0.10 / 0.18 | 0.09 / 0.11 | 0.09 / 0.11 | 0.10 / 0.33 |
| QAE++ fidelity only [poisoned training set] | 0.28 / 0.32 | 0.60 / 0.70 | 0.86 / 0.88 | 0.96 / 0.89 | 0.98 / 0.92 | 0.99 / 0.93 |
| QAE++ full score [trusted set only] | 0.09 / 0.22 | 0.11 / 0.28 | 0.16 / 0.30 | 0.34 / 0.88 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ fidelity only [trusted set only] | 0.58 / 0.72 | 0.93 / 0.92 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.05 / 0.38 | 0.25 / 0.55 | 0.55 / 0.71 | 0.82 / 0.85 | 0.89 / 0.88 | 0.92 / 0.89 |
| QSentry-PCA (best d,K) | 0.09 / 0.46 | 0.25 / 0.56 | 0.57 / 0.71 | 0.77 / 0.82 | 0.83 / 0.85 | 0.86 / 0.86 |
| Spectral signature | 0.03 / 0.34 | 0.09 / 0.40 | 0.22 / 0.49 | 0.39 / 0.55 | 0.46 / 0.57 | 0.52 / 0.58 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.615 ± 0.053 | 0.881 ± 0.034 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.513 ± 0.053 | 0.749 ± 0.034 | 0.896 ± 0.032 | 0.947 ± 0.015 | 0.970 ± 0.014 | 0.973 ± 0.013 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.702 ± 0.062 | 0.952 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.514 ± 0.060 | 0.544 ± 0.060 | 0.644 ± 0.062 | 0.907 ± 0.026 | 0.991 ± 0.003 | 0.998 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.531 ± 0.043 | 0.589 ± 0.060 | 0.735 ± 0.035 | 0.867 ± 0.023 | 0.908 ± 0.036 | 0.930 ± 0.031 |
| QAE++ full score [as designed: clean training set] | 0.769 ± 0.059 | 0.829 ± 0.018 | 0.853 ± 0.010 | 0.951 ± 0.004 | 0.978 ± 0.001 | 0.982 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.829 ± 0.051 | 0.980 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.696 ± 0.047 | 0.752 ± 0.021 | 0.765 ± 0.035 | 0.851 ± 0.015 | 0.896 ± 0.007 | 0.924 ± 0.008 |
| QAE++ fidelity only [poisoned training set] | 0.757 ± 0.054 | 0.896 ± 0.038 | 0.977 ± 0.013 | 0.992 ± 0.005 | 0.993 ± 0.003 | 0.994 ± 0.003 |
| QAE++ full score [trusted set only] | 0.815 ± 0.025 | 0.841 ± 0.033 | 0.906 ± 0.009 | 0.953 ± 0.003 | 0.978 ± 0.001 | 0.980 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.852 ± 0.058 | 0.986 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.588 ± 0.089 | 0.688 ± 0.063 | 0.792 ± 0.060 | 0.801 ± 0.047 | 0.902 ± 0.037 | 0.898 ± 0.011 |
| QSentry-PCA (best d,K) | 0.608 ± 0.052 | 0.590 ± 0.030 | 0.678 ± 0.114 | 0.765 ± 0.078 | 0.937 ± 0.030 | 0.969 ± 0.025 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +10.05 | +0.000 | +0.316 |
| <Y7> | +7.47 | +0.000 | +0.210 |
| <Z3> | -6.41 | +0.012 | -0.392 |
| <X7> | -6.38 | +0.818 | +0.395 |
| <Z3Y4> | -6.12 | +0.000 | -0.153 |
| <X6X7> | -5.53 | +0.494 | +0.061 |
| <X6> | -5.08 | +0.444 | +0.003 |
| <X3> | -4.80 | +0.848 | +0.550 |
| <Z4Y5> | -4.16 | +0.000 | -0.080 |
| <X5Z6> | +4.06 | +0.029 | +0.520 |
| <Z2Y3> | +3.96 | +0.000 | +0.194 |
| <Y2X3> | -3.70 | +0.000 | -0.207 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

