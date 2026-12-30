# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.943, "acc_original": 0.977}, "6": {"acc_reconstruction": 0.904, "acc_original": 0.977}, "7": {"acc_reconstruction": 0.974, "acc_original": 0.977}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.716 | 0.887 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.552 | 0.699 | 0.836 | 0.942 | 0.949 | 0.968 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.758 | 0.981 | 0.999 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.490 | 0.521 | 0.621 | 0.854 | 0.973 | 0.992 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 | 0.577 | 0.730 | 0.840 | 0.872 | 0.894 |
| QAE++ full score [as designed: clean training set] | 0.739 | 0.767 | 0.821 | 0.860 | 0.873 | 0.879 |
| QAE++ fidelity only [as designed: clean training set] | 0.832 | 0.936 | 0.972 | 0.985 | 0.988 | 0.989 |
| QAE++ full score [poisoned training set] | 0.685 | 0.716 | 0.764 | 0.801 | 0.813 | 0.815 |
| QAE++ fidelity only [poisoned training set] | 0.773 | 0.889 | 0.933 | 0.952 | 0.955 | 0.958 |
| QAE++ full score [trusted set only] | 0.850 | 0.905 | 0.956 | 0.970 | 0.974 | 0.974 |
| QAE++ fidelity only [trusted set only] | 0.961 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.563 | 0.744 | 0.907 | 0.973 | 0.989 | 0.992 |
| QSentry-PCA (best d,K) | 0.511 | 0.719 | 0.865 | 0.921 | 0.941 | 0.948 |
| Spectral signature | 0.483 | 0.482 | 0.495 | 0.572 | 0.583 | 0.599 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.20 / 0.33 | 0.51 / 0.67 | 0.99 / 0.93 | 1.00 / 0.95 | 1.00 / 0.93 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.08 | 0.21 / 0.37 | 0.39 / 0.56 | 0.70 / 0.80 | 0.73 / 0.81 | 0.80 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.25 / 0.38 | 0.90 / 0.89 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.09 | 0.05 / 0.07 | 0.12 / 0.25 | 0.40 / 0.63 | 0.85 / 0.86 | 0.99 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.09 / 0.16 | 0.19 / 0.33 | 0.34 / 0.60 | 0.36 / 0.57 | 0.42 / 0.72 |
| QAE++ full score [as designed: clean training set] | 0.15 / 0.22 | 0.16 / 0.26 | 0.12 / 0.26 | 0.10 / 0.16 | 0.10 / 0.20 | 0.10 / 0.17 |
| QAE++ fidelity only [as designed: clean training set] | 0.34 / 0.36 | 0.61 / 0.68 | 0.82 / 0.86 | 0.97 / 0.93 | 0.99 / 0.94 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.12 / 0.23 | 0.11 / 0.20 | 0.08 / 0.12 | 0.05 / 0.10 | 0.04 / 0.08 | 0.03 / 0.07 |
| QAE++ fidelity only [poisoned training set] | 0.24 / 0.22 | 0.37 / 0.42 | 0.49 / 0.67 | 0.62 / 0.57 | 0.65 / 0.73 | 0.69 / 0.73 |
| QAE++ full score [trusted set only] | 0.25 / 0.39 | 0.34 / 0.46 | 0.50 / 0.78 | 0.97 / 0.91 | 1.00 / 0.89 | 1.00 / 0.90 |
| QAE++ fidelity only [trusted set only] | 0.83 / 0.87 | 1.00 / 0.97 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.08 / 0.41 | 0.21 / 0.56 | 0.61 / 0.75 | 0.89 / 0.87 | 0.95 / 0.93 | 0.97 / 0.94 |
| QSentry-PCA (best d,K) | 0.05 / 0.38 | 0.22 / 0.52 | 0.53 / 0.69 | 0.72 / 0.76 | 0.74 / 0.80 | 0.75 / 0.81 |
| Spectral signature | 0.04 / 0.34 | 0.03 / 0.34 | 0.03 / 0.36 | 0.11 / 0.41 | 0.11 / 0.42 | 0.13 / 0.44 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.724 ± 0.080 | 0.897 ± 0.038 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.543 ± 0.064 | 0.729 ± 0.064 | 0.841 ± 0.090 | 0.946 ± 0.033 | 0.948 ± 0.024 | 0.969 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.768 ± 0.044 | 0.991 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.484 ± 0.079 | 0.550 ± 0.033 | 0.662 ± 0.089 | 0.877 ± 0.034 | 0.977 ± 0.008 | 0.997 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.548 ± 0.047 | 0.596 ± 0.073 | 0.751 ± 0.053 | 0.868 ± 0.036 | 0.902 ± 0.031 | 0.914 ± 0.032 |
| QAE++ full score [as designed: clean training set] | 0.706 ± 0.039 | 0.758 ± 0.043 | 0.857 ± 0.028 | 0.878 ± 0.010 | 0.893 ± 0.008 | 0.893 ± 0.008 |
| QAE++ fidelity only [as designed: clean training set] | 0.806 ± 0.030 | 0.926 ± 0.018 | 0.976 ± 0.008 | 0.984 ± 0.003 | 0.985 ± 0.002 | 0.986 ± 0.002 |
| QAE++ full score [poisoned training set] | 0.638 ± 0.019 | 0.733 ± 0.026 | 0.799 ± 0.021 | 0.818 ± 0.010 | 0.826 ± 0.005 | 0.833 ± 0.008 |
| QAE++ fidelity only [poisoned training set] | 0.758 ± 0.059 | 0.876 ± 0.028 | 0.938 ± 0.009 | 0.951 ± 0.006 | 0.953 ± 0.005 | 0.954 ± 0.005 |
| QAE++ full score [trusted set only] | 0.854 ± 0.048 | 0.890 ± 0.021 | 0.961 ± 0.003 | 0.979 ± 0.002 | 0.990 ± 0.000 | 0.991 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.954 ± 0.030 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.595 ± 0.029 | 0.759 ± 0.057 | 0.694 ± 0.097 | 0.801 ± 0.051 | 0.801 ± 0.083 | 0.760 ± 0.082 |
| QSentry-PCA (best d,K) | 0.542 ± 0.079 | 0.665 ± 0.170 | 0.671 ± 0.053 | 0.476 ± 0.079 | 0.643 ± 0.086 | 0.657 ± 0.093 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -12.84 | +0.818 | +0.122 |
| <X3> | -11.84 | +0.848 | +0.326 |
| <Y3> | -10.69 | +0.000 | -0.292 |
| <Z3X4> | +9.81 | -0.001 | +0.511 |
| <Z3Y4> | +9.33 | +0.000 | +0.328 |
| <Y7> | -9.06 | +0.000 | -0.623 |
| <Z4Y5> | +6.19 | +0.000 | +0.166 |
| <X6X7> | -5.51 | +0.494 | +0.021 |
| <Z4X5> | -4.31 | -0.031 | -0.405 |
| <X2X3> | -4.14 | +0.486 | +0.167 |
| <Y2X3> | -4.01 | +0.000 | -0.192 |
| <Y2> | -3.98 | +0.000 | -0.348 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

