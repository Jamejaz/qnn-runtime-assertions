# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.723, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.87, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.989, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.585 | 0.753 | 0.907 | 0.989 | 0.996 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.547 | 0.680 | 0.847 | 0.941 | 0.971 | 0.980 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.630 | 0.743 | 0.926 | 0.993 | 0.993 | 0.998 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.528 | 0.540 | 0.668 | 0.795 | 0.920 | 0.978 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.593 | 0.702 | 0.826 | 0.874 | 0.900 |
| QAE++ full score [as designed: clean training set] | 0.808 | 0.866 | 0.920 | 0.968 | 0.984 | 0.988 |
| QAE++ fidelity only [as designed: clean training set] | 0.855 | 0.976 | 0.998 | 0.999 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.787 | 0.858 | 0.902 | 0.958 | 0.978 | 0.981 |
| QAE++ fidelity only [poisoned training set] | 0.847 | 0.972 | 0.998 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.839 | 0.877 | 0.916 | 0.964 | 0.977 | 0.980 |
| QAE++ fidelity only [trusted set only] | 0.905 | 0.993 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.560 | 0.754 | 0.887 | 0.964 | 0.984 | 0.988 |
| QSentry-PCA (best d,K) | 0.544 | 0.674 | 0.863 | 0.951 | 0.972 | 0.980 |
| Spectral signature | 0.480 | 0.550 | 0.616 | 0.680 | 0.702 | 0.708 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.09 / 0.12 | 0.27 / 0.47 | 0.60 / 0.73 | 0.95 / 0.89 | 0.99 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.10 | 0.19 / 0.34 | 0.40 / 0.53 | 0.67 / 0.79 | 0.81 / 0.86 | 0.88 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.15 / 0.25 | 0.25 / 0.41 | 0.62 / 0.75 | 0.97 / 0.91 | 0.98 / 0.90 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.15 | 0.07 / 0.13 | 0.15 / 0.22 | 0.33 / 0.52 | 0.59 / 0.73 | 0.88 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.10 / 0.22 | 0.22 / 0.31 | 0.41 / 0.58 | 0.48 / 0.65 | 0.52 / 0.72 |
| QAE++ full score [as designed: clean training set] | 0.13 / 0.39 | 0.13 / 0.19 | 0.26 / 0.40 | 0.75 / 0.87 | 1.00 / 0.94 | 1.00 / 0.95 |
| QAE++ fidelity only [as designed: clean training set] | 0.50 / 0.55 | 0.89 / 0.88 | 1.00 / 0.93 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.11 / 0.13 | 0.14 / 0.26 | 0.22 / 0.44 | 0.53 / 0.67 | 1.00 / 0.94 | 1.00 / 0.92 |
| QAE++ fidelity only [poisoned training set] | 0.47 / 0.52 | 0.86 / 0.87 | 1.00 / 0.93 | 1.00 / 0.96 | 1.00 / 0.96 | 1.00 / 0.95 |
| QAE++ full score [trusted set only] | 0.15 / 0.30 | 0.15 / 0.31 | 0.25 / 0.37 | 0.66 / 0.91 | 0.96 / 0.93 | 1.00 / 0.94 |
| QAE++ fidelity only [trusted set only] | 0.67 / 0.78 | 0.97 / 0.93 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.07 / 0.42 | 0.27 / 0.56 | 0.56 / 0.71 | 0.84 / 0.85 | 0.92 / 0.91 | 0.95 / 0.92 |
| QSentry-PCA (best d,K) | 0.06 / 0.40 | 0.14 / 0.50 | 0.48 / 0.68 | 0.78 / 0.81 | 0.87 / 0.86 | 0.91 / 0.90 |
| Spectral signature | 0.04 / 0.33 | 0.08 / 0.40 | 0.19 / 0.44 | 0.31 / 0.49 | 0.35 / 0.50 | 0.39 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.591 ± 0.099 | 0.768 ± 0.030 | 0.884 ± 0.020 | 0.993 ± 0.003 | 0.995 ± 0.004 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.552 ± 0.075 | 0.684 ± 0.056 | 0.861 ± 0.044 | 0.955 ± 0.023 | 0.975 ± 0.015 | 0.980 ± 0.007 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.657 ± 0.071 | 0.768 ± 0.041 | 0.932 ± 0.028 | 0.992 ± 0.003 | 0.990 ± 0.005 | 0.998 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.534 ± 0.039 | 0.525 ± 0.074 | 0.660 ± 0.044 | 0.805 ± 0.065 | 0.930 ± 0.020 | 0.983 ± 0.006 |
| Readout (Z, model output) + IF  [reference-set control] | 0.490 ± 0.077 | 0.595 ± 0.057 | 0.679 ± 0.012 | 0.846 ± 0.020 | 0.894 ± 0.023 | 0.922 ± 0.011 |
| QAE++ full score [as designed: clean training set] | 0.811 ± 0.025 | 0.876 ± 0.021 | 0.926 ± 0.012 | 0.971 ± 0.003 | 0.987 ± 0.003 | 0.992 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.850 ± 0.036 | 0.972 ± 0.021 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.791 ± 0.036 | 0.849 ± 0.025 | 0.909 ± 0.012 | 0.969 ± 0.004 | 0.985 ± 0.002 | 0.990 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.837 ± 0.039 | 0.968 ± 0.020 | 0.997 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.827 ± 0.042 | 0.901 ± 0.013 | 0.928 ± 0.004 | 0.964 ± 0.003 | 0.982 ± 0.003 | 0.991 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.889 ± 0.044 | 0.990 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.594 ± 0.024 | 0.653 ± 0.077 | 0.726 ± 0.063 | 0.824 ± 0.103 | 0.882 ± 0.074 | 0.812 ± 0.098 |
| QSentry-PCA (best d,K) | 0.562 ± 0.045 | 0.617 ± 0.062 | 0.588 ± 0.079 | 0.585 ± 0.071 | 0.574 ± 0.055 | 0.670 ± 0.050 |

Transparency check: a detector given the classical amplitude files reaches AUC 1.000.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -11.03 | -0.001 | -0.403 |
| <X3> | -3.76 | +0.848 | +0.624 |
| <X7> | -3.64 | +0.818 | +0.397 |
| <X2Z3> | -2.61 | +0.009 | -0.162 |
| <X1Z2> | -2.31 | +0.051 | -0.181 |
| <Y4Y5> | -2.22 | +0.388 | +0.141 |
| <Z4X5> | +2.13 | -0.031 | +0.089 |
| <X7X0> | -2.11 | +0.323 | +0.011 |
| <Z3> | -1.92 | +0.012 | -0.124 |
| <X6> | -1.64 | +0.444 | +0.237 |
| <Z5Z6> | +1.61 | -0.216 | +0.226 |
| <Z6X7> | -1.56 | +0.043 | -0.173 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

