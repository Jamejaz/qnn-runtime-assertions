# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.713, "acc_original": 0.976}, "6": {"acc_reconstruction": 0.814, "acc_original": 0.976}, "7": {"acc_reconstruction": 0.862, "acc_original": 0.976}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.567 | 0.665 | 0.831 | 0.959 | 0.988 | 0.996 |
| Shadow, input state, Z only + IF  [ablation] | 0.538 | 0.669 | 0.818 | 0.926 | 0.949 | 0.967 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.566 | 0.689 | 0.879 | 0.956 | 0.982 | 0.991 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.509 | 0.554 | 0.625 | 0.791 | 0.927 | 0.981 |
| Readout (Z, model output) + IF  [reference-set control] | 0.505 | 0.540 | 0.651 | 0.813 | 0.868 | 0.886 |
| QAE++ full score [as designed: clean training set] | 0.765 | 0.823 | 0.862 | 0.919 | 0.956 | 0.968 |
| QAE++ fidelity only [as designed: clean training set] | 0.817 | 0.942 | 0.985 | 0.992 | 0.994 | 0.995 |
| QAE++ full score [poisoned training set] | 0.528 | 0.527 | 0.532 | 0.541 | 0.555 | 0.570 |
| QAE++ fidelity only [poisoned training set] | 0.542 | 0.572 | 0.582 | 0.580 | 0.578 | 0.577 |
| QAE++ full score [trusted set only] | 0.775 | 0.833 | 0.871 | 0.932 | 0.956 | 0.963 |
| QAE++ fidelity only [trusted set only] | 0.832 | 0.968 | 0.996 | 0.999 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.549 | 0.528 | 0.790 | 0.917 | 0.944 | 0.956 |
| QSentry-PCA (best d,K) | 0.526 | 0.586 | 0.787 | 0.884 | 0.915 | 0.938 |
| Spectral signature | 0.486 | 0.502 | 0.562 | 0.661 | 0.690 | 0.701 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.13 | 0.15 / 0.31 | 0.38 / 0.62 | 0.78 / 0.82 | 0.95 / 0.89 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.06 / 0.08 | 0.18 / 0.40 | 0.38 / 0.53 | 0.65 / 0.77 | 0.72 / 0.81 | 0.82 / 0.85 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.12 | 0.18 / 0.29 | 0.49 / 0.64 | 0.77 / 0.76 | 0.90 / 0.89 | 0.96 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.04 | 0.08 / 0.17 | 0.12 / 0.17 | 0.29 / 0.28 | 0.60 / 0.76 | 0.87 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.12 | 0.07 / 0.19 | 0.15 / 0.22 | 0.37 / 0.57 | 0.45 / 0.61 | 0.50 / 0.66 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.24 | 0.11 / 0.19 | 0.16 / 0.26 | 0.29 / 0.39 | 0.54 / 0.80 | 0.81 / 0.90 |
| QAE++ fidelity only [as designed: clean training set] | 0.37 / 0.44 | 0.70 / 0.76 | 0.93 / 0.90 | 0.98 / 0.91 | 0.99 / 0.91 | 0.99 / 0.89 |
| QAE++ full score [poisoned training set] | 0.05 / 0.11 | 0.04 / 0.14 | 0.04 / 0.08 | 0.04 / 0.06 | 0.04 / 0.05 | 0.05 / 0.06 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.05 | 0.06 / 0.07 | 0.04 / 0.11 | 0.05 / 0.11 | 0.05 / 0.13 | 0.05 / 0.12 |
| QAE++ full score [trusted set only] | 0.12 / 0.20 | 0.10 / 0.10 | 0.16 / 0.24 | 0.31 / 0.30 | 0.50 / 0.51 | 0.75 / 0.92 |
| QAE++ fidelity only [trusted set only] | 0.52 / 0.63 | 0.85 / 0.87 | 0.99 / 0.89 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.07 / 0.41 | 0.04 / 0.40 | 0.32 / 0.60 | 0.64 / 0.76 | 0.75 / 0.81 | 0.80 / 0.84 |
| QSentry-PCA (best d,K) | 0.05 / 0.39 | 0.08 / 0.43 | 0.32 / 0.59 | 0.56 / 0.70 | 0.67 / 0.74 | 0.69 / 0.79 |
| Spectral signature | 0.04 / 0.34 | 0.05 / 0.35 | 0.11 / 0.40 | 0.25 / 0.48 | 0.29 / 0.50 | 0.33 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.546 ± 0.047 | 0.681 ± 0.021 | 0.831 ± 0.036 | 0.967 ± 0.009 | 0.987 ± 0.007 | 0.997 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.510 ± 0.043 | 0.642 ± 0.062 | 0.808 ± 0.049 | 0.920 ± 0.037 | 0.944 ± 0.018 | 0.968 ± 0.019 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.543 ± 0.045 | 0.669 ± 0.033 | 0.860 ± 0.022 | 0.965 ± 0.009 | 0.983 ± 0.007 | 0.993 ± 0.002 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.515 ± 0.058 | 0.498 ± 0.061 | 0.577 ± 0.029 | 0.801 ± 0.067 | 0.938 ± 0.018 | 0.979 ± 0.006 |
| Readout (Z, model output) + IF  [reference-set control] | 0.502 ± 0.044 | 0.557 ± 0.039 | 0.690 ± 0.054 | 0.849 ± 0.020 | 0.870 ± 0.032 | 0.896 ± 0.026 |
| QAE++ full score [as designed: clean training set] | 0.762 ± 0.043 | 0.805 ± 0.017 | 0.833 ± 0.024 | 0.923 ± 0.007 | 0.958 ± 0.007 | 0.974 ± 0.005 |
| QAE++ fidelity only [as designed: clean training set] | 0.791 ± 0.037 | 0.925 ± 0.024 | 0.984 ± 0.006 | 0.989 ± 0.001 | 0.992 ± 0.001 | 0.992 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.546 ± 0.043 | 0.539 ± 0.034 | 0.540 ± 0.056 | 0.545 ± 0.037 | 0.554 ± 0.024 | 0.569 ± 0.045 |
| QAE++ fidelity only [poisoned training set] | 0.542 ± 0.028 | 0.571 ± 0.026 | 0.577 ± 0.042 | 0.586 ± 0.012 | 0.590 ± 0.013 | 0.588 ± 0.016 |
| QAE++ full score [trusted set only] | 0.752 ± 0.042 | 0.853 ± 0.022 | 0.897 ± 0.015 | 0.935 ± 0.010 | 0.964 ± 0.006 | 0.977 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.812 ± 0.054 | 0.968 ± 0.010 | 0.997 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.569 ± 0.018 | 0.637 ± 0.078 | 0.728 ± 0.062 | 0.789 ± 0.039 | 0.774 ± 0.035 | 0.813 ± 0.035 |
| QSentry-PCA (best d,K) | 0.578 ± 0.064 | 0.634 ± 0.041 | 0.585 ± 0.117 | 0.706 ± 0.090 | 0.780 ± 0.049 | 0.787 ± 0.027 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -4.69 | -0.001 | -0.205 |
| <X3> | -3.86 | +0.848 | +0.560 |
| <Z7X0> | -2.36 | +0.001 | -0.173 |
| <X7> | -2.29 | +0.818 | +0.635 |
| <X4Z5> | -2.18 | -0.096 | -0.300 |
| <Z1X2> | -2.11 | +0.002 | -0.213 |
| <X2Z3> | -1.94 | +0.009 | -0.097 |
| <X1X2> | -1.81 | +0.291 | +0.068 |
| <Z3> | -1.61 | +0.012 | -0.144 |
| <Z2Z3> | -1.51 | +0.165 | -0.009 |
| <X5Z6> | +1.45 | +0.029 | +0.096 |
| <Z2> | -1.35 | +0.079 | -0.099 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

