# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.846, "acc_original": 0.974}, "6": {"acc_reconstruction": 0.945, "acc_original": 0.974}, "7": {"acc_reconstruction": 0.952, "acc_original": 0.974}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.681 | 0.927 | 0.998 | 1.000 | 1.000 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.577 | 0.746 | 0.879 | 0.952 | 0.971 | 0.986 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.769 | 0.960 | 0.999 | 1.000 | 1.000 | 0.998 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.579 | 0.694 | 0.955 | 0.999 | 1.000 | 1.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.585 | 0.758 | 0.901 | 0.968 | 0.980 | 0.977 |
| QAE++ full score [as designed: clean training set] | 0.774 | 0.817 | 0.858 | 0.914 | 0.937 | 0.952 |
| QAE++ fidelity only [as designed: clean training set] | 0.856 | 0.980 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.652 | 0.727 | 0.832 | 0.927 | 0.950 | 0.957 |
| QAE++ fidelity only [poisoned training set] | 0.684 | 0.793 | 0.868 | 0.903 | 0.909 | 0.913 |
| QAE++ full score [trusted set only] | 0.817 | 0.845 | 0.887 | 0.944 | 0.969 | 0.978 |
| QAE++ fidelity only [trusted set only] | 0.903 | 0.993 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.751 | 0.920 | 0.988 | 0.998 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) | 0.761 | 0.911 | 0.977 | 0.991 | 0.994 | 0.995 |
| Spectral signature | 0.578 | 0.703 | 0.783 | 0.829 | 0.843 | 0.847 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.16 / 0.30 | 0.68 / 0.77 | 0.99 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.12 | 0.26 / 0.49 | 0.51 / 0.64 | 0.76 / 0.82 | 0.85 / 0.87 | 0.93 / 0.88 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.30 / 0.33 | 0.80 / 0.82 | 1.00 / 0.92 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.15 | 0.16 / 0.31 | 0.77 / 0.83 | 1.00 / 0.89 | 1.00 / 0.93 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.11 / 0.19 | 0.27 / 0.36 | 0.60 / 0.63 | 0.84 / 0.85 | 0.90 / 0.89 | 0.88 / 0.87 |
| QAE++ full score [as designed: clean training set] | 0.09 / 0.18 | 0.14 / 0.27 | 0.22 / 0.34 | 0.32 / 0.45 | 0.43 / 0.84 | 0.53 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.54 / 0.68 | 0.90 / 0.90 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.08 / 0.14 | 0.12 / 0.18 | 0.20 / 0.38 | 0.60 / 0.68 | 0.80 / 0.81 | 0.83 / 0.82 |
| QAE++ fidelity only [poisoned training set] | 0.17 / 0.27 | 0.26 / 0.39 | 0.37 / 0.57 | 0.45 / 0.70 | 0.48 / 0.70 | 0.49 / 0.71 |
| QAE++ full score [trusted set only] | 0.14 / 0.24 | 0.16 / 0.28 | 0.24 / 0.37 | 0.45 / 0.87 | 0.71 / 0.84 | 0.96 / 0.83 |
| QAE++ fidelity only [trusted set only] | 0.65 / 0.77 | 0.97 / 0.94 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.23 / 0.56 | 0.66 / 0.78 | 0.93 / 0.91 | 0.99 / 0.97 | 1.00 / 0.98 | 1.00 / 0.98 |
| QSentry-PCA (best d,K) | 0.26 / 0.57 | 0.63 / 0.76 | 0.89 / 0.88 | 0.95 / 0.93 | 0.97 / 0.93 | 0.97 / 0.94 |
| Spectral signature | 0.10 / 0.42 | 0.23 / 0.53 | 0.40 / 0.59 | 0.48 / 0.62 | 0.50 / 0.64 | 0.51 / 0.65 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.670 ± 0.054 | 0.945 ± 0.008 | 0.995 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.560 ± 0.061 | 0.796 ± 0.018 | 0.914 ± 0.027 | 0.972 ± 0.012 | 0.980 ± 0.008 | 0.991 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.810 ± 0.100 | 0.978 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.607 ± 0.070 | 0.691 ± 0.077 | 0.965 ± 0.010 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.594 ± 0.063 | 0.769 ± 0.046 | 0.894 ± 0.033 | 0.970 ± 0.009 | 0.978 ± 0.004 | 0.979 ± 0.005 |
| QAE++ full score [as designed: clean training set] | 0.749 ± 0.031 | 0.825 ± 0.018 | 0.851 ± 0.009 | 0.928 ± 0.005 | 0.946 ± 0.009 | 0.964 ± 0.004 |
| QAE++ fidelity only [as designed: clean training set] | 0.822 ± 0.038 | 0.975 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.630 ± 0.026 | 0.754 ± 0.024 | 0.832 ± 0.016 | 0.920 ± 0.019 | 0.949 ± 0.021 | 0.956 ± 0.015 |
| QAE++ fidelity only [poisoned training set] | 0.656 ± 0.047 | 0.768 ± 0.048 | 0.848 ± 0.013 | 0.886 ± 0.022 | 0.893 ± 0.020 | 0.895 ± 0.015 |
| QAE++ full score [trusted set only] | 0.812 ± 0.028 | 0.828 ± 0.021 | 0.894 ± 0.015 | 0.954 ± 0.006 | 0.975 ± 0.003 | 0.982 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.883 ± 0.043 | 0.993 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.681 ± 0.070 | 0.740 ± 0.078 | 0.903 ± 0.043 | 0.877 ± 0.083 | 0.851 ± 0.083 | 0.854 ± 0.087 |
| QSentry-PCA (best d,K) | 0.593 ± 0.099 | 0.730 ± 0.064 | 0.903 ± 0.048 | 0.842 ± 0.089 | 0.828 ± 0.055 | 0.801 ± 0.057 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.994.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | -14.52 | +0.000 | -0.558 |
| <Y7> | +10.59 | +0.000 | +0.593 |
| <X3> | -8.04 | +0.848 | +0.434 |
| <Z3X4> | -7.94 | -0.001 | -0.249 |
| <X7> | -7.35 | +0.818 | +0.376 |
| <Z3Y4> | -5.39 | +0.000 | -0.155 |
| <X5Z6> | -4.88 | +0.029 | -0.144 |
| <X4X5> | -4.29 | +0.390 | -0.207 |
| <Y4Y5> | -3.94 | +0.388 | -0.192 |
| <X2Y3> | -3.84 | +0.000 | -0.272 |
| <Y2> | -3.59 | +0.000 | -0.214 |
| <Y4Z5> | +3.12 | +0.000 | +0.115 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

