# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.986, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.87, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.974, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.765 | 0.916 | 0.960 | 0.995 | 0.999 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.614 | 0.810 | 0.953 | 0.988 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.848 | 0.939 | 0.985 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.490 | 0.538 | 0.749 | 0.924 | 0.990 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.532 | 0.644 | 0.848 | 0.955 | 0.990 | 0.996 |
| QAE++ full score [as designed: clean training set] | 0.655 | 0.792 | 0.884 | 0.864 | 0.752 | 0.649 |
| QAE++ fidelity only [as designed: clean training set] | 0.660 | 0.808 | 0.937 | 0.986 | 0.998 | 1.000 |
| QAE++ full score [poisoned training set] | 0.684 | 0.818 | 0.900 | 0.876 | 0.764 | 0.720 |
| QAE++ fidelity only [poisoned training set] | 0.681 | 0.835 | 0.950 | 0.988 | 0.998 | 1.000 |
| QAE++ full score [trusted set only] | 0.843 | 0.929 | 0.947 | 0.915 | 0.855 | 0.980 |
| QAE++ fidelity only [trusted set only] | 0.850 | 0.943 | 0.989 | 0.998 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.630 | 0.814 | 0.943 | 0.992 | 0.995 | 1.000 |
| QSentry-PCA (best d,K) | 0.586 | 0.807 | 0.947 | 0.993 | 0.996 | 1.000 |
| Spectral signature | 0.469 | 0.638 | 0.846 | 0.943 | 0.956 | 0.970 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.32 / 0.42 | 0.74 / 0.70 | 0.87 / 0.76 | 0.97 / 0.91 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.26 | 0.50 / 0.58 | 0.86 / 0.79 | 0.96 / 0.82 | 0.99 / 0.87 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.56 / 0.63 | 0.81 / 0.76 | 0.94 / 0.86 | 0.99 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.13 | 0.07 / 0.15 | 0.23 / 0.31 | 0.75 / 0.71 | 0.95 / 0.85 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.12 | 0.13 / 0.16 | 0.50 / 0.55 | 0.82 / 0.78 | 0.96 / 0.87 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.21 / 0.24 | 0.41 / 0.49 | 0.23 / 0.10 | 0.06 / 0.09 | 0.02 / 0.07 | 0.05 / 0.08 |
| QAE++ fidelity only [as designed: clean training set] | 0.25 / 0.23 | 0.49 / 0.52 | 0.80 / 0.80 | 0.94 / 0.87 | 0.99 / 0.87 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.25 / 0.28 | 0.47 / 0.55 | 0.33 / 0.13 | 0.08 / 0.13 | 0.02 / 0.04 | 0.07 / 0.10 |
| QAE++ fidelity only [poisoned training set] | 0.28 / 0.26 | 0.54 / 0.59 | 0.82 / 0.80 | 0.94 / 0.88 | 0.99 / 0.88 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.65 / 0.63 | 0.83 / 0.78 | 0.72 / 0.70 | 0.12 / 0.54 | 0.03 / 0.04 | 0.87 / 0.82 |
| QAE++ fidelity only [trusted set only] | 0.72 / 0.73 | 0.85 / 0.85 | 0.96 / 0.82 | 0.99 / 0.90 | 1.00 / 0.85 | 1.00 / 0.93 |
| QSentry-ICA (best d,K) | 0.12 / 0.33 | 0.36 / 0.51 | 0.78 / 0.76 | 0.96 / 0.93 | 0.97 / 0.95 | 1.00 / 0.95 |
| QSentry-PCA (best d,K) | 0.07 / 0.31 | 0.31 / 0.49 | 0.77 / 0.72 | 0.96 / 0.93 | 0.97 / 0.95 | 1.00 / 1.00 |
| Spectral signature | 0.03 / 0.17 | 0.13 / 0.35 | 0.55 / 0.58 | 0.84 / 0.70 | 0.89 / 0.74 | 0.94 / 0.75 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.731 ± 0.327 | 0.876 ± 0.114 | 0.977 ± 0.034 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.520 ± 0.264 | 0.742 ± 0.188 | 0.979 ± 0.029 | 0.998 ± 0.007 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.797 ± 0.166 | 0.936 ± 0.068 | 0.993 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.564 ± 0.144 | 0.487 ± 0.150 | 0.663 ± 0.126 | 0.896 ± 0.102 | 0.972 ± 0.074 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.472 ± 0.212 | 0.774 ± 0.055 | 0.804 ± 0.117 | 0.957 ± 0.033 | 0.991 ± 0.025 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.629 ± 0.092 | 0.820 ± 0.073 | 0.826 ± 0.064 | 0.853 ± 0.016 | 0.796 ± 0.031 | 0.666 ± 0.054 |
| QAE++ fidelity only [as designed: clean training set] | 0.653 ± 0.103 | 0.868 ± 0.073 | 0.931 ± 0.064 | 0.991 ± 0.007 | 0.996 ± 0.008 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.668 ± 0.105 | 0.890 ± 0.056 | 0.884 ± 0.043 | 0.862 ± 0.013 | 0.819 ± 0.034 | 0.738 ± 0.042 |
| QAE++ fidelity only [poisoned training set] | 0.653 ± 0.103 | 0.877 ± 0.085 | 0.961 ± 0.041 | 0.998 ± 0.002 | 0.997 ± 0.007 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.844 ± 0.107 | 0.913 ± 0.073 | 0.974 ± 0.009 | 0.874 ± 0.032 | 0.918 ± 0.018 | 0.985 ± 0.011 |
| QAE++ fidelity only [trusted set only] | 0.852 ± 0.069 | 0.968 ± 0.062 | 0.998 ± 0.002 | 0.999 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.614 ± 0.158 | 0.758 ± 0.087 | 0.840 ± 0.113 | 0.990 ± 0.019 | 0.997 ± 0.006 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.555 ± 0.104 | 0.800 ± 0.106 | 0.748 ± 0.444 | 0.993 ± 0.011 | 0.999 ± 0.002 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X2Z3> | +35.28 | -0.000 | +0.033 |
| <Z2X3> | -21.11 | -0.000 | -0.017 |
| <X4Z5> | -10.71 | +0.000 | -0.010 |
| <Z1X2> | +9.19 | +0.000 | +0.028 |
| <Z7X0> | -5.67 | +0.000 | -0.021 |
| <Z4X5> | +5.45 | -0.000 | +0.020 |
| <X6Z7> | +5.27 | -0.000 | +0.032 |
| <Z5X6> | +5.25 | -0.000 | +0.032 |
| <X0Z1> | -5.20 | -0.000 | -0.020 |
| <Z3Z4> | +4.62 | +0.375 | +0.882 |
| <Z4Z5> | +4.56 | +0.374 | +0.880 |
| <Z2Z3> | +4.56 | +0.374 | +0.879 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

