# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.992, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.997, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.994, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.771 | 0.928 | 0.978 | 0.997 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.606 | 0.815 | 0.956 | 0.993 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.874 | 0.955 | 0.991 | 0.998 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.510 | 0.561 | 0.700 | 0.939 | 0.991 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.590 | 0.721 | 0.935 | 0.985 | 0.998 | 0.996 |
| QAE++ full score [as designed: clean training set] | 0.799 | 0.893 | 0.897 | 0.847 | 0.831 | 0.946 |
| QAE++ fidelity only [as designed: clean training set] | 0.806 | 0.934 | 0.978 | 0.996 | 0.998 | 1.000 |
| QAE++ full score [poisoned training set] | 0.793 | 0.893 | 0.892 | 0.858 | 0.835 | 0.952 |
| QAE++ fidelity only [poisoned training set] | 0.807 | 0.935 | 0.977 | 0.995 | 0.999 | 1.000 |
| QAE++ full score [trusted set only] | 0.945 | 0.975 | 0.958 | 0.936 | 0.960 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.954 | 0.996 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.704 | 0.856 | 0.977 | 0.995 | 0.998 | 1.000 |
| QSentry-PCA (best d,K) | 0.648 | 0.873 | 0.971 | 0.993 | 0.999 | 1.000 |
| Spectral signature | 0.516 | 0.735 | 0.909 | 0.948 | 0.965 | 0.969 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.36 / 0.46 | 0.78 / 0.77 | 0.92 / 0.76 | 0.99 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.24 | 0.49 / 0.56 | 0.86 / 0.80 | 0.97 / 0.89 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.63 / 0.67 | 0.83 / 0.76 | 0.96 / 0.90 | 0.99 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.12 | 0.06 / 0.09 | 0.18 / 0.31 | 0.80 / 0.78 | 0.97 / 0.81 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.11 / 0.10 | 0.25 / 0.36 | 0.74 / 0.75 | 0.95 / 0.86 | 0.99 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.38 / 0.44 | 0.48 / 0.59 | 0.10 / 0.19 | 0.10 / 0.10 | 0.04 / 0.05 | 0.42 / 0.59 |
| QAE++ fidelity only [as designed: clean training set] | 0.43 / 0.54 | 0.74 / 0.76 | 0.91 / 0.84 | 0.97 / 0.82 | 0.99 / 0.87 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.37 / 0.44 | 0.46 / 0.60 | 0.10 / 0.32 | 0.10 / 0.11 | 0.03 / 0.04 | 0.61 / 0.69 |
| QAE++ fidelity only [poisoned training set] | 0.43 / 0.55 | 0.74 / 0.76 | 0.91 / 0.80 | 0.97 / 0.88 | 0.99 / 0.87 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.83 / 0.80 | 0.91 / 0.79 | 0.71 / 0.52 | 0.55 / 0.68 | 0.73 / 0.49 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.86 / 0.86 | 0.98 / 0.91 | 0.99 / 0.91 | 1.00 / 0.94 | 1.00 / 0.88 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.17 / 0.40 | 0.50 / 0.57 | 0.89 / 0.86 | 0.97 / 0.94 | 0.99 / 0.97 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.10 / 0.34 | 0.52 / 0.59 | 0.88 / 0.83 | 0.96 / 0.93 | 0.99 / 0.96 | 1.00 / 0.99 |
| Spectral signature | 0.06 / 0.22 | 0.28 / 0.44 | 0.70 / 0.67 | 0.87 / 0.72 | 0.91 / 0.73 | 0.93 / 0.75 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.875 ± 0.133 | 0.946 ± 0.084 | 0.989 ± 0.028 | 0.998 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.600 ± 0.094 | 0.805 ± 0.109 | 0.984 ± 0.026 | 0.996 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.828 ± 0.182 | 0.955 ± 0.038 | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.602 ± 0.166 | 0.532 ± 0.069 | 0.702 ± 0.144 | 0.951 ± 0.086 | 0.997 ± 0.009 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.616 ± 0.184 | 0.695 ± 0.234 | 0.892 ± 0.149 | 0.998 ± 0.003 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.787 ± 0.138 | 0.884 ± 0.066 | 0.877 ± 0.030 | 0.824 ± 0.009 | 0.887 ± 0.027 | 0.960 ± 0.016 |
| QAE++ fidelity only [as designed: clean training set] | 0.779 ± 0.130 | 0.929 ± 0.070 | 0.991 ± 0.016 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.789 ± 0.188 | 0.906 ± 0.088 | 0.891 ± 0.024 | 0.857 ± 0.026 | 0.857 ± 0.034 | 0.972 ± 0.017 |
| QAE++ fidelity only [poisoned training set] | 0.779 ± 0.130 | 0.930 ± 0.069 | 0.992 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.977 ± 0.025 | 0.986 ± 0.008 | 0.948 ± 0.019 | 0.932 ± 0.023 | 0.958 ± 0.036 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.953 ± 0.070 | 0.998 ± 0.003 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.706 ± 0.129 | 0.799 ± 0.193 | 0.791 ± 0.187 | 0.991 ± 0.009 | 0.998 ± 0.006 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.601 ± 0.211 | 0.815 ± 0.143 | 0.816 ± 0.137 | 0.993 ± 0.009 | 0.999 ± 0.003 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | -48.95 | -0.000 | -0.050 |
| <Z4X5> | -18.07 | -0.000 | -0.032 |
| <X3Z4> | -13.81 | +0.000 | -0.045 |
| <Z2X3> | -13.31 | -0.000 | -0.056 |
| <X2Z3> | +11.95 | -0.000 | +0.121 |
| <Z5X6> | -10.22 | -0.000 | -0.041 |
| <Z0X1> | +6.32 | -0.000 | +0.072 |
| <Z6X7> | +5.80 | +0.000 | +0.078 |
| <Z1X2> | +5.54 | +0.000 | +0.107 |
| <Z3Z4> | +4.75 | +0.375 | +0.883 |
| <Z4Z5> | +4.71 | +0.374 | +0.881 |
| <Z2Z3> | +4.66 | +0.374 | +0.873 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

