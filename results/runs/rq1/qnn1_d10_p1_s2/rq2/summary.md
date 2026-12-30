# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 6171 samples labelled 0, 248 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.549, "acc_original": 0.987}, "6": {"acc_reconstruction": 0.823, "acc_original": 0.987}, "7": {"acc_reconstruction": 0.917, "acc_original": 0.987}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.639 | 0.854 | 0.985 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.577 | 0.773 | 0.880 | 0.977 | 0.983 | 0.981 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.662 | 0.911 | 0.996 | 1.000 | 1.000 | 0.998 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.492 | 0.504 | 0.659 | 0.904 | 0.969 | 0.995 |
| Readout (Z, model output) + IF  [reference-set control] | 0.491 | 0.609 | 0.732 | 0.860 | 0.922 | 0.942 |
| QAE++ full score [as designed: clean training set] | 0.852 | 0.880 | 0.883 | 0.938 | 0.965 | 0.972 |
| QAE++ fidelity only [as designed: clean training set] | 0.921 | 0.994 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.768 | 0.797 | 0.826 | 0.903 | 0.935 | 0.950 |
| QAE++ fidelity only [poisoned training set] | 0.822 | 0.925 | 0.968 | 0.980 | 0.984 | 0.986 |
| QAE++ full score [trusted set only] | 0.840 | 0.872 | 0.899 | 0.954 | 0.971 | 0.974 |
| QAE++ fidelity only [trusted set only] | 0.912 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.591 | 0.652 | 0.843 | 0.883 | 0.879 | 0.909 |
| QSentry-PCA (best d,K) | 0.490 | 0.590 | 0.840 | 0.863 | 0.873 | 0.874 |
| Spectral signature | 0.427 | 0.485 | 0.464 | 0.404 | 0.375 | 0.366 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.15 / 0.12 | 0.48 / 0.30 | 0.91 / 0.39 | 1.00 / 0.62 | 1.00 / 0.49 | 1.00 / 0.42 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.07 | 0.29 / 0.21 | 0.50 / 0.37 | 0.88 / 0.43 | 0.90 / 0.43 | 0.87 / 0.53 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.16 | 0.62 / 0.44 | 0.99 / 0.58 | 1.00 / 0.76 | 1.00 / 0.54 | 0.99 / 0.44 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.02 / 0.02 | 0.05 / 0.04 | 0.14 / 0.12 | 0.57 / 0.39 | 0.87 / 0.51 | 0.99 / 0.50 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.06 | 0.13 / 0.11 | 0.21 / 0.18 | 0.37 / 0.28 | 0.60 / 0.43 | 0.68 / 0.40 |
| QAE++ full score [as designed: clean training set] | 0.18 / 0.19 | 0.20 / 0.17 | 0.24 / 0.19 | 0.45 / 0.34 | 0.64 / 0.38 | 0.77 / 0.46 |
| QAE++ fidelity only [as designed: clean training set] | 0.64 / 0.50 | 0.97 / 0.62 | 1.00 / 0.66 | 1.00 / 0.50 | 1.00 / 0.51 | 1.00 / 0.46 |
| QAE++ full score [poisoned training set] | 0.08 / 0.07 | 0.11 / 0.09 | 0.18 / 0.16 | 0.30 / 0.25 | 0.46 / 0.36 | 0.56 / 0.38 |
| QAE++ fidelity only [poisoned training set] | 0.30 / 0.23 | 0.55 / 0.40 | 0.79 / 0.55 | 0.93 / 0.53 | 0.97 / 0.55 | 0.98 / 0.57 |
| QAE++ full score [trusted set only] | 0.13 / 0.08 | 0.17 / 0.15 | 0.20 / 0.26 | 0.40 / 0.51 | 1.00 / 0.38 | 1.00 / 0.46 |
| QAE++ fidelity only [trusted set only] | 0.72 / 0.49 | 0.98 / 0.51 | 1.00 / 0.46 | 1.00 / 0.51 | 1.00 / 0.41 | 1.00 / 0.43 |
| QSentry-ICA (best d,K) | 0.06 / 0.10 | 0.09 / 0.12 | 0.35 / 0.19 | 0.40 / 0.23 | 0.31 / 0.24 | 0.39 / 0.26 |
| QSentry-PCA (best d,K) | 0.04 / 0.07 | 0.08 / 0.10 | 0.31 / 0.19 | 0.31 / 0.23 | 0.27 / 0.23 | 0.25 / 0.24 |
| Spectral signature | 0.01 / 0.02 | 0.04 / 0.05 | 0.02 / 0.02 | 0.01 / 0.02 | 0.02 / 0.02 | 0.04 / 0.04 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.674 ± 0.056 | 0.878 ± 0.037 | 0.995 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 ± 0.073 | 0.751 ± 0.031 | 0.896 ± 0.022 | 0.983 ± 0.009 | 0.985 ± 0.005 | 0.985 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.692 ± 0.072 | 0.929 ± 0.025 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.524 ± 0.061 | 0.497 ± 0.057 | 0.661 ± 0.034 | 0.890 ± 0.042 | 0.982 ± 0.006 | 0.995 ± 0.004 |
| Readout (Z, model output) + IF  [reference-set control] | 0.581 ± 0.015 | 0.592 ± 0.055 | 0.715 ± 0.024 | 0.864 ± 0.024 | 0.917 ± 0.040 | 0.942 ± 0.021 |
| QAE++ full score [as designed: clean training set] | 0.817 ± 0.030 | 0.877 ± 0.011 | 0.881 ± 0.011 | 0.940 ± 0.011 | 0.979 ± 0.004 | 0.985 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.901 ± 0.034 | 0.993 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.777 ± 0.027 | 0.798 ± 0.034 | 0.823 ± 0.026 | 0.891 ± 0.011 | 0.927 ± 0.008 | 0.938 ± 0.004 |
| QAE++ fidelity only [poisoned training set] | 0.804 ± 0.029 | 0.917 ± 0.018 | 0.959 ± 0.005 | 0.972 ± 0.005 | 0.975 ± 0.002 | 0.977 ± 0.002 |
| QAE++ full score [trusted set only] | 0.862 ± 0.034 | 0.856 ± 0.006 | 0.913 ± 0.010 | 0.950 ± 0.002 | 0.974 ± 0.002 | 0.979 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.901 ± 0.032 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.610 ± 0.091 | 0.655 ± 0.066 | 0.778 ± 0.146 | 0.939 ± 0.027 | 0.957 ± 0.015 | 0.942 ± 0.027 |
| QSentry-PCA (best d,K) | 0.599 ± 0.068 | 0.665 ± 0.047 | 0.772 ± 0.125 | 0.930 ± 0.024 | 0.937 ± 0.022 | 0.942 ± 0.016 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.992.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +11.72 | +0.000 | +0.314 |
| <X3> | -9.09 | +0.848 | +0.407 |
| <X5Z6> | +6.84 | +0.029 | +0.307 |
| <Z3Z4> | -6.48 | +0.016 | -0.460 |
| <Z3X4> | +6.05 | -0.001 | +0.286 |
| <X2X3> | -4.47 | +0.486 | +0.115 |
| <X4Z5> | -4.17 | -0.096 | -0.524 |
| <Y2> | -3.84 | +0.000 | -0.199 |
| <Y2Z3> | -3.62 | +0.000 | -0.101 |
| <Y6X7> | +3.48 | +0.000 | +0.162 |
| <Y2X3> | -3.35 | +0.000 | -0.170 |
| <X0> | -3.20 | +0.329 | -0.025 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

