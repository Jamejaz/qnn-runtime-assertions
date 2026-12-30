# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.86, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.948, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.599 | 0.785 | 0.967 | 0.997 | 1.000 | 0.996 |
| Shadow, input state, Z only + IF  [ablation] | 0.562 | 0.715 | 0.846 | 0.927 | 0.951 | 0.959 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.612 | 0.804 | 0.973 | 0.997 | 0.999 | 0.992 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 | 0.554 | 0.650 | 0.861 | 0.968 | 0.993 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.568 | 0.676 | 0.811 | 0.852 | 0.871 |
| QAE++ full score [as designed: clean training set] | 0.694 | 0.768 | 0.825 | 0.904 | 0.938 | 0.951 |
| QAE++ fidelity only [as designed: clean training set] | 0.750 | 0.905 | 0.977 | 0.991 | 0.994 | 0.995 |
| QAE++ full score [poisoned training set] | 0.685 | 0.758 | 0.849 | 0.917 | 0.940 | 0.950 |
| QAE++ fidelity only [poisoned training set] | 0.713 | 0.841 | 0.920 | 0.949 | 0.956 | 0.959 |
| QAE++ full score [trusted set only] | 0.737 | 0.797 | 0.866 | 0.942 | 0.962 | 0.971 |
| QAE++ fidelity only [trusted set only] | 0.788 | 0.939 | 0.990 | 0.997 | 0.998 | 0.998 |
| QSentry-ICA (best d,K) | 0.559 | 0.676 | 0.805 | 0.908 | 0.947 | 0.957 |
| QSentry-PCA (best d,K) | 0.542 | 0.662 | 0.793 | 0.883 | 0.910 | 0.926 |
| Spectral signature | 0.487 | 0.550 | 0.610 | 0.655 | 0.667 | 0.668 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.21 | 0.32 / 0.51 | 0.83 / 0.85 | 0.99 / 0.91 | 1.00 / 0.91 | 0.99 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.08 | 0.24 / 0.44 | 0.42 / 0.56 | 0.59 / 0.74 | 0.68 / 0.80 | 0.73 / 0.83 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.13 / 0.14 | 0.35 / 0.44 | 0.85 / 0.87 | 0.99 / 0.93 | 1.00 / 0.91 | 0.97 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.11 | 0.07 / 0.09 | 0.11 / 0.21 | 0.42 / 0.65 | 0.80 / 0.85 | 0.98 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.08 | 0.09 / 0.17 | 0.16 / 0.34 | 0.35 / 0.59 | 0.41 / 0.64 | 0.47 / 0.65 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.14 | 0.09 / 0.14 | 0.11 / 0.21 | 0.14 / 0.67 | 0.22 / 0.86 | 0.52 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.30 / 0.46 | 0.58 / 0.65 | 0.88 / 0.88 | 0.98 / 0.92 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.09 / 0.22 | 0.10 / 0.21 | 0.16 / 0.43 | 0.31 / 0.78 | 0.52 / 0.81 | 0.63 / 0.84 |
| QAE++ fidelity only [poisoned training set] | 0.20 / 0.21 | 0.37 / 0.56 | 0.57 / 0.71 | 0.65 / 0.80 | 0.66 / 0.81 | 0.68 / 0.82 |
| QAE++ full score [trusted set only] | 0.09 / 0.23 | 0.09 / 0.26 | 0.16 / 0.26 | 0.34 / 0.87 | 0.68 / 0.87 | 0.98 / 0.90 |
| QAE++ fidelity only [trusted set only] | 0.37 / 0.53 | 0.70 / 0.75 | 0.96 / 0.91 | 1.00 / 0.86 | 1.00 / 0.89 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.06 / 0.41 | 0.15 / 0.51 | 0.36 / 0.62 | 0.61 / 0.73 | 0.75 / 0.79 | 0.81 / 0.81 |
| QSentry-PCA (best d,K) | 0.07 / 0.37 | 0.13 / 0.50 | 0.31 / 0.60 | 0.56 / 0.69 | 0.64 / 0.72 | 0.67 / 0.73 |
| Spectral signature | 0.04 / 0.35 | 0.09 / 0.39 | 0.16 / 0.45 | 0.24 / 0.48 | 0.29 / 0.48 | 0.30 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.641 ± 0.036 | 0.800 ± 0.057 | 0.971 ± 0.015 | 0.997 ± 0.001 | 1.000 ± 0.000 | 0.997 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.538 ± 0.053 | 0.701 ± 0.102 | 0.863 ± 0.058 | 0.939 ± 0.015 | 0.958 ± 0.012 | 0.963 ± 0.010 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.654 ± 0.041 | 0.836 ± 0.059 | 0.971 ± 0.006 | 0.997 ± 0.001 | 0.999 ± 0.001 | 0.993 ± 0.004 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.525 ± 0.013 | 0.548 ± 0.057 | 0.683 ± 0.061 | 0.873 ± 0.033 | 0.967 ± 0.012 | 0.996 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.526 ± 0.066 | 0.510 ± 0.043 | 0.672 ± 0.018 | 0.814 ± 0.045 | 0.867 ± 0.070 | 0.876 ± 0.052 |
| QAE++ full score [as designed: clean training set] | 0.718 ± 0.031 | 0.767 ± 0.036 | 0.840 ± 0.022 | 0.925 ± 0.009 | 0.957 ± 0.006 | 0.965 ± 0.004 |
| QAE++ fidelity only [as designed: clean training set] | 0.721 ± 0.037 | 0.888 ± 0.038 | 0.982 ± 0.010 | 0.995 ± 0.004 | 0.998 ± 0.001 | 0.998 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.666 ± 0.052 | 0.725 ± 0.043 | 0.848 ± 0.011 | 0.929 ± 0.019 | 0.945 ± 0.012 | 0.946 ± 0.011 |
| QAE++ fidelity only [poisoned training set] | 0.684 ± 0.058 | 0.808 ± 0.052 | 0.888 ± 0.035 | 0.934 ± 0.012 | 0.945 ± 0.009 | 0.944 ± 0.006 |
| QAE++ full score [trusted set only] | 0.752 ± 0.048 | 0.821 ± 0.029 | 0.886 ± 0.020 | 0.947 ± 0.007 | 0.982 ± 0.002 | 0.985 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.769 ± 0.046 | 0.927 ± 0.029 | 0.992 ± 0.006 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.599 ± 0.080 | 0.621 ± 0.083 | 0.664 ± 0.049 | 0.759 ± 0.081 | 0.748 ± 0.034 | 0.750 ± 0.031 |
| QSentry-PCA (best d,K) | 0.582 ± 0.063 | 0.639 ± 0.015 | 0.642 ± 0.045 | 0.681 ± 0.050 | 0.682 ± 0.034 | 0.686 ± 0.054 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +14.47 | +0.000 | +0.336 |
| <Z3Y4> | -6.04 | +0.000 | -0.124 |
| <X2Y3> | +4.51 | +0.000 | +0.196 |
| <Z3> | -4.29 | +0.012 | -0.264 |
| <Y2X3> | -4.14 | +0.000 | -0.161 |
| <Y2> | -3.82 | +0.000 | -0.145 |
| <Z4Y5> | -3.66 | +0.000 | -0.037 |
| <Z3X4> | +3.66 | -0.001 | +0.109 |
| <X1Y2> | -3.54 | +0.000 | -0.083 |
| <Y2Z3> | +3.27 | +0.000 | +0.056 |
| <Y7> | +3.22 | +0.000 | +0.034 |
| <X5Z6> | +2.97 | +0.029 | +0.361 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

