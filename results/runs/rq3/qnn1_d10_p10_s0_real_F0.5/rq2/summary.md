# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.886, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.853, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.611 | 0.792 | 0.969 | 0.996 | 0.999 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.570 | 0.751 | 0.928 | 0.982 | 0.992 | 0.992 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.651 | 0.844 | 0.984 | 0.998 | 0.999 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.574 | 0.720 | 0.915 | 0.987 | 0.995 |
| Readout (Z, model output) + IF  [reference-set control] | 0.529 | 0.581 | 0.743 | 0.892 | 0.936 | 0.937 |
| QAE++ full score [as designed: clean training set] | 0.703 | 0.738 | 0.771 | 0.844 | 0.878 | 0.890 |
| QAE++ fidelity only [as designed: clean training set] | 0.753 | 0.857 | 0.903 | 0.923 | 0.926 | 0.929 |
| QAE++ full score [poisoned training set] | 0.703 | 0.748 | 0.793 | 0.874 | 0.901 | 0.909 |
| QAE++ fidelity only [poisoned training set] | 0.753 | 0.863 | 0.903 | 0.919 | 0.922 | 0.924 |
| QAE++ full score [trusted set only] | 0.731 | 0.780 | 0.841 | 0.931 | 0.953 | 0.963 |
| QAE++ fidelity only [trusted set only] | 0.784 | 0.930 | 0.982 | 0.991 | 0.993 | 0.994 |
| QSentry-ICA (best d,K) | 0.560 | 0.701 | 0.867 | 0.964 | 0.983 | 0.988 |
| QSentry-PCA (best d,K) | 0.563 | 0.717 | 0.867 | 0.947 | 0.970 | 0.977 |
| Spectral signature | 0.492 | 0.544 | 0.639 | 0.722 | 0.739 | 0.754 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.11 / 0.21 | 0.33 / 0.51 | 0.83 / 0.86 | 0.99 / 0.94 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.10 | 0.27 / 0.44 | 0.64 / 0.75 | 0.90 / 0.88 | 0.98 / 0.90 | 0.99 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.16 / 0.26 | 0.42 / 0.50 | 0.91 / 0.90 | 1.00 / 0.94 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.08 | 0.09 / 0.23 | 0.22 / 0.40 | 0.61 / 0.71 | 0.93 / 0.88 | 0.99 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.20 | 0.09 / 0.17 | 0.28 / 0.32 | 0.57 / 0.65 | 0.68 / 0.79 | 0.68 / 0.78 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.17 | 0.08 / 0.21 | 0.11 / 0.17 | 0.15 / 0.20 | 0.19 / 0.29 | 0.19 / 0.46 |
| QAE++ fidelity only [as designed: clean training set] | 0.19 / 0.21 | 0.27 / 0.40 | 0.32 / 0.40 | 0.33 / 0.56 | 0.35 / 0.57 | 0.34 / 0.57 |
| QAE++ full score [poisoned training set] | 0.07 / 0.14 | 0.08 / 0.18 | 0.11 / 0.17 | 0.16 / 0.26 | 0.23 / 0.30 | 0.23 / 0.25 |
| QAE++ fidelity only [poisoned training set] | 0.21 / 0.17 | 0.26 / 0.41 | 0.28 / 0.39 | 0.31 / 0.45 | 0.28 / 0.29 | 0.26 / 0.23 |
| QAE++ full score [trusted set only] | 0.07 / 0.23 | 0.08 / 0.16 | 0.12 / 0.32 | 0.25 / 0.36 | 0.50 / 0.84 | 0.81 / 0.89 |
| QAE++ fidelity only [trusted set only] | 0.36 / 0.55 | 0.68 / 0.68 | 0.91 / 0.87 | 0.98 / 0.94 | 1.00 / 0.95 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.08 / 0.41 | 0.21 / 0.50 | 0.53 / 0.69 | 0.85 / 0.86 | 0.93 / 0.91 | 0.95 / 0.93 |
| QSentry-PCA (best d,K) | 0.06 / 0.42 | 0.17 / 0.54 | 0.45 / 0.68 | 0.77 / 0.82 | 0.85 / 0.83 | 0.89 / 0.86 |
| Spectral signature | 0.05 / 0.35 | 0.09 / 0.39 | 0.21 / 0.47 | 0.36 / 0.53 | 0.41 / 0.54 | 0.44 / 0.56 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.652 ± 0.056 | 0.837 ± 0.041 | 0.965 ± 0.014 | 0.997 ± 0.001 | 0.999 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.555 ± 0.025 | 0.786 ± 0.026 | 0.946 ± 0.019 | 0.987 ± 0.003 | 0.995 ± 0.002 | 0.995 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.666 ± 0.088 | 0.878 ± 0.044 | 0.986 ± 0.007 | 0.997 ± 0.001 | 0.999 ± 0.001 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 ± 0.029 | 0.614 ± 0.080 | 0.711 ± 0.071 | 0.923 ± 0.039 | 0.990 ± 0.008 | 0.997 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.517 ± 0.083 | 0.599 ± 0.084 | 0.717 ± 0.044 | 0.895 ± 0.044 | 0.946 ± 0.020 | 0.942 ± 0.023 |
| QAE++ full score [as designed: clean training set] | 0.682 ± 0.032 | 0.738 ± 0.022 | 0.805 ± 0.013 | 0.864 ± 0.018 | 0.902 ± 0.008 | 0.909 ± 0.009 |
| QAE++ fidelity only [as designed: clean training set] | 0.733 ± 0.055 | 0.843 ± 0.025 | 0.904 ± 0.018 | 0.918 ± 0.012 | 0.921 ± 0.007 | 0.920 ± 0.008 |
| QAE++ full score [poisoned training set] | 0.702 ± 0.050 | 0.738 ± 0.022 | 0.810 ± 0.017 | 0.894 ± 0.008 | 0.920 ± 0.011 | 0.922 ± 0.006 |
| QAE++ fidelity only [poisoned training set] | 0.732 ± 0.055 | 0.848 ± 0.031 | 0.905 ± 0.009 | 0.913 ± 0.011 | 0.924 ± 0.007 | 0.920 ± 0.008 |
| QAE++ full score [trusted set only] | 0.724 ± 0.033 | 0.775 ± 0.027 | 0.845 ± 0.023 | 0.953 ± 0.005 | 0.970 ± 0.003 | 0.975 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.763 ± 0.039 | 0.914 ± 0.027 | 0.983 ± 0.006 | 0.991 ± 0.002 | 0.993 ± 0.002 | 0.993 ± 0.002 |
| QSentry-ICA (best d,K) | 0.558 ± 0.046 | 0.606 ± 0.039 | 0.745 ± 0.069 | 0.829 ± 0.054 | 0.870 ± 0.027 | 0.899 ± 0.041 |
| QSentry-PCA (best d,K) | 0.573 ± 0.044 | 0.681 ± 0.045 | 0.581 ± 0.191 | 0.869 ± 0.043 | 0.876 ± 0.032 | 0.884 ± 0.042 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X5Z6> | +5.32 | +0.029 | +0.354 |
| <X3> | -4.94 | +0.848 | +0.546 |
| <X5X6> | -3.72 | +0.173 | -0.337 |
| <Z4X5> | -3.25 | -0.031 | -0.414 |
| <Z3X4> | -3.23 | -0.001 | -0.213 |
| <X3X4> | -3.17 | +0.222 | -0.196 |
| <Z3Z4> | +3.15 | +0.016 | +0.260 |
| <Z3> | -2.97 | +0.012 | -0.209 |
| <Z7> | -2.81 | +0.002 | -0.343 |
| <X2Z3> | -2.80 | +0.009 | -0.158 |
| <X6Z7> | -2.73 | +0.003 | -0.205 |
| <X4> | -2.55 | +0.224 | -0.101 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

