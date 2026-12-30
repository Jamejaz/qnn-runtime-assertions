# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.897, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.931, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.554 | 0.633 | 0.821 | 0.915 | 0.971 | 0.995 |
| Shadow, input state, Z only + IF  [ablation] | 0.548 | 0.654 | 0.777 | 0.878 | 0.918 | 0.953 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.572 | 0.648 | 0.807 | 0.895 | 0.926 | 0.959 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 | 0.513 | 0.593 | 0.762 | 0.940 | 0.978 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 | 0.566 | 0.727 | 0.851 | 0.898 | 0.919 |
| QAE++ full score [as designed: clean training set] | 0.648 | 0.717 | 0.785 | 0.871 | 0.912 | 0.930 |
| QAE++ fidelity only [as designed: clean training set] | 0.682 | 0.826 | 0.922 | 0.954 | 0.964 | 0.966 |
| QAE++ full score [poisoned training set] | 0.672 | 0.755 | 0.823 | 0.911 | 0.945 | 0.957 |
| QAE++ fidelity only [poisoned training set] | 0.716 | 0.881 | 0.964 | 0.984 | 0.988 | 0.989 |
| QAE++ full score [trusted set only] | 0.671 | 0.734 | 0.802 | 0.900 | 0.943 | 0.956 |
| QAE++ fidelity only [trusted set only] | 0.700 | 0.851 | 0.943 | 0.970 | 0.976 | 0.978 |
| QSentry-ICA (best d,K) | 0.537 | 0.668 | 0.793 | 0.904 | 0.933 | 0.935 |
| QSentry-PCA (best d,K) | 0.579 | 0.611 | 0.779 | 0.887 | 0.921 | 0.914 |
| Spectral signature | 0.497 | 0.543 | 0.596 | 0.667 | 0.697 | 0.712 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.15 | 0.15 / 0.28 | 0.37 / 0.50 | 0.59 / 0.73 | 0.83 / 0.86 | 0.99 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.07 | 0.17 / 0.34 | 0.29 / 0.42 | 0.45 / 0.64 | 0.55 / 0.71 | 0.71 / 0.81 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.09 | 0.16 / 0.22 | 0.37 / 0.54 | 0.55 / 0.68 | 0.64 / 0.76 | 0.76 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.05 | 0.05 / 0.05 | 0.10 / 0.21 | 0.27 / 0.47 | 0.67 / 0.75 | 0.87 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.11 | 0.08 / 0.18 | 0.23 / 0.39 | 0.44 / 0.64 | 0.53 / 0.70 | 0.60 / 0.75 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.09 | 0.07 / 0.14 | 0.10 / 0.23 | 0.17 / 0.42 | 0.28 / 0.75 | 0.40 / 0.80 |
| QAE++ fidelity only [as designed: clean training set] | 0.21 / 0.35 | 0.37 / 0.46 | 0.57 / 0.71 | 0.68 / 0.80 | 0.74 / 0.85 | 0.75 / 0.86 |
| QAE++ full score [poisoned training set] | 0.06 / 0.11 | 0.07 / 0.08 | 0.11 / 0.24 | 0.26 / 0.36 | 0.43 / 0.86 | 0.59 / 0.84 |
| QAE++ fidelity only [poisoned training set] | 0.27 / 0.36 | 0.52 / 0.61 | 0.79 / 0.85 | 0.95 / 0.88 | 0.98 / 0.90 | 0.99 / 0.89 |
| QAE++ full score [trusted set only] | 0.07 / 0.27 | 0.08 / 0.08 | 0.10 / 0.23 | 0.23 / 0.48 | 0.49 / 0.82 | 0.66 / 0.84 |
| QAE++ fidelity only [trusted set only] | 0.23 / 0.37 | 0.42 / 0.51 | 0.66 / 0.78 | 0.80 / 0.85 | 0.86 / 0.88 | 0.90 / 0.89 |
| QSentry-ICA (best d,K) | 0.07 / 0.40 | 0.14 / 0.50 | 0.22 / 0.62 | 0.65 / 0.76 | 0.76 / 0.80 | 0.76 / 0.81 |
| QSentry-PCA (best d,K) | 0.07 / 0.38 | 0.11 / 0.45 | 0.22 / 0.59 | 0.57 / 0.73 | 0.70 / 0.78 | 0.71 / 0.79 |
| Spectral signature | 0.04 / 0.35 | 0.08 / 0.39 | 0.11 / 0.44 | 0.22 / 0.49 | 0.27 / 0.51 | 0.30 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.540 ± 0.070 | 0.630 ± 0.033 | 0.789 ± 0.037 | 0.906 ± 0.026 | 0.973 ± 0.009 | 0.995 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.523 ± 0.014 | 0.653 ± 0.049 | 0.768 ± 0.024 | 0.861 ± 0.032 | 0.906 ± 0.031 | 0.949 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.560 ± 0.085 | 0.678 ± 0.040 | 0.792 ± 0.054 | 0.886 ± 0.035 | 0.927 ± 0.012 | 0.953 ± 0.013 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.509 ± 0.059 | 0.451 ± 0.074 | 0.622 ± 0.077 | 0.778 ± 0.092 | 0.944 ± 0.022 | 0.974 ± 0.010 |
| Readout (Z, model output) + IF  [reference-set control] | 0.582 ± 0.050 | 0.538 ± 0.064 | 0.748 ± 0.074 | 0.870 ± 0.036 | 0.907 ± 0.024 | 0.939 ± 0.017 |
| QAE++ full score [as designed: clean training set] | 0.617 ± 0.071 | 0.682 ± 0.035 | 0.772 ± 0.020 | 0.893 ± 0.018 | 0.924 ± 0.010 | 0.945 ± 0.011 |
| QAE++ fidelity only [as designed: clean training set] | 0.655 ± 0.042 | 0.806 ± 0.031 | 0.915 ± 0.029 | 0.956 ± 0.017 | 0.967 ± 0.015 | 0.970 ± 0.013 |
| QAE++ full score [poisoned training set] | 0.666 ± 0.046 | 0.767 ± 0.025 | 0.827 ± 0.022 | 0.918 ± 0.005 | 0.959 ± 0.007 | 0.976 ± 0.004 |
| QAE++ fidelity only [poisoned training set] | 0.683 ± 0.031 | 0.865 ± 0.026 | 0.967 ± 0.015 | 0.986 ± 0.005 | 0.989 ± 0.003 | 0.991 ± 0.003 |
| QAE++ full score [trusted set only] | 0.666 ± 0.065 | 0.742 ± 0.022 | 0.811 ± 0.025 | 0.918 ± 0.013 | 0.953 ± 0.007 | 0.968 ± 0.006 |
| QAE++ fidelity only [trusted set only] | 0.689 ± 0.044 | 0.833 ± 0.028 | 0.939 ± 0.025 | 0.972 ± 0.009 | 0.980 ± 0.009 | 0.983 ± 0.006 |
| QSentry-ICA (best d,K) | 0.614 ± 0.060 | 0.694 ± 0.036 | 0.713 ± 0.082 | 0.678 ± 0.045 | 0.804 ± 0.027 | 0.788 ± 0.062 |
| QSentry-PCA (best d,K) | 0.589 ± 0.049 | 0.641 ± 0.041 | 0.654 ± 0.142 | 0.625 ± 0.036 | 0.486 ± 0.112 | 0.860 ± 0.031 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | -2.59 | -0.031 | -0.303 |
| <Z7X0> | +2.16 | +0.001 | +0.167 |
| <X1Z2> | -2.09 | +0.051 | -0.134 |
| <X3> | -1.73 | +0.848 | +0.739 |
| <Z5Z6> | +1.47 | -0.216 | +0.223 |
| <X7> | -1.46 | +0.818 | +0.696 |
| <Z3X4> | -1.34 | -0.001 | -0.050 |
| <Z1Z2> | +1.25 | -0.346 | -0.167 |
| <X5Z6> | +1.21 | +0.029 | +0.165 |
| <Z3Z4> | -1.19 | +0.016 | -0.060 |
| <Y5Y6> | -1.14 | +0.170 | +0.008 |
| <X6Z7> | +1.12 | +0.003 | +0.105 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

