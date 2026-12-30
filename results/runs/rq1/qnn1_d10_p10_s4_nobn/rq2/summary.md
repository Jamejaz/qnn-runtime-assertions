# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.857, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.889, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.779 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.572 | 0.784 | 0.929 | 0.974 | 0.988 | 0.990 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.901 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 | 0.554 | 0.733 | 0.930 | 0.996 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.565 | 0.726 | 0.858 | 0.939 | 0.967 | 0.967 |
| QAE++ full score [as designed: clean training set] | 0.827 | 0.896 | 0.955 | 0.972 | 0.976 | 0.975 |
| QAE++ fidelity only [as designed: clean training set] | 0.935 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.786 | 0.863 | 0.925 | 0.949 | 0.952 | 0.953 |
| QAE++ fidelity only [poisoned training set] | 0.888 | 0.986 | 0.998 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.851 | 0.906 | 0.956 | 0.969 | 0.969 | 0.969 |
| QAE++ fidelity only [trusted set only] | 0.959 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.677 | 0.883 | 0.974 | 0.993 | 0.996 | 0.997 |
| QSentry-PCA (best d,K) | 0.559 | 0.882 | 0.972 | 0.991 | 0.995 | 0.996 |
| Spectral signature | 0.478 | 0.629 | 0.759 | 0.827 | 0.848 | 0.858 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.30 / 0.36 | 0.95 / 0.88 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.12 | 0.31 / 0.49 | 0.64 / 0.73 | 0.85 / 0.87 | 0.95 / 0.90 | 0.97 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.60 / 0.71 | 0.99 / 0.92 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.16 | 0.08 / 0.11 | 0.23 / 0.26 | 0.66 / 0.70 | 0.98 / 0.89 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.14 | 0.21 / 0.44 | 0.41 / 0.63 | 0.65 / 0.79 | 0.85 / 0.85 | 0.82 / 0.85 |
| QAE++ full score [as designed: clean training set] | 0.24 / 0.39 | 0.37 / 0.54 | 0.57 / 0.77 | 0.76 / 0.90 | 0.87 / 0.90 | 0.90 / 0.90 |
| QAE++ fidelity only [as designed: clean training set] | 0.73 / 0.77 | 0.99 / 0.94 | 1.00 / 0.94 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.20 / 0.38 | 0.28 / 0.48 | 0.38 / 0.52 | 0.49 / 0.86 | 0.49 / 0.88 | 0.53 / 0.87 |
| QAE++ fidelity only [poisoned training set] | 0.58 / 0.63 | 0.94 / 0.88 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.96 |
| QAE++ full score [trusted set only] | 0.27 / 0.41 | 0.40 / 0.50 | 0.55 / 0.62 | 0.75 / 0.91 | 0.82 / 0.90 | 0.89 / 0.90 |
| QAE++ fidelity only [trusted set only] | 0.84 / 0.87 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.16 / 0.50 | 0.50 / 0.71 | 0.87 / 0.85 | 0.98 / 0.92 | 0.99 / 0.94 | 0.99 / 0.94 |
| QSentry-PCA (best d,K) | 0.06 / 0.41 | 0.48 / 0.70 | 0.84 / 0.83 | 0.96 / 0.89 | 0.99 / 0.90 | 0.99 / 0.90 |
| Spectral signature | 0.04 / 0.34 | 0.15 / 0.46 | 0.22 / 0.57 | 0.33 / 0.63 | 0.36 / 0.65 | 0.39 / 0.66 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.797 ± 0.081 | 0.994 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.545 ± 0.043 | 0.768 ± 0.066 | 0.937 ± 0.032 | 0.975 ± 0.009 | 0.987 ± 0.005 | 0.989 ± 0.005 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.931 ± 0.016 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.569 ± 0.090 | 0.542 ± 0.100 | 0.734 ± 0.074 | 0.948 ± 0.019 | 0.997 ± 0.002 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.617 ± 0.064 | 0.732 ± 0.052 | 0.862 ± 0.039 | 0.951 ± 0.016 | 0.979 ± 0.010 | 0.986 ± 0.008 |
| QAE++ full score [as designed: clean training set] | 0.807 ± 0.027 | 0.911 ± 0.015 | 0.971 ± 0.005 | 0.987 ± 0.003 | 0.986 ± 0.005 | 0.991 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.917 ± 0.037 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.797 ± 0.029 | 0.870 ± 0.016 | 0.945 ± 0.011 | 0.969 ± 0.006 | 0.973 ± 0.006 | 0.977 ± 0.005 |
| QAE++ fidelity only [poisoned training set] | 0.872 ± 0.041 | 0.982 ± 0.008 | 0.998 ± 0.001 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.847 ± 0.015 | 0.918 ± 0.028 | 0.972 ± 0.007 | 0.985 ± 0.003 | 0.983 ± 0.003 | 0.988 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.948 ± 0.039 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.663 ± 0.094 | 0.833 ± 0.032 | 0.926 ± 0.021 | 0.952 ± 0.019 | 0.955 ± 0.032 | 0.964 ± 0.034 |
| QSentry-PCA (best d,K) | 0.587 ± 0.124 | 0.802 ± 0.044 | 0.924 ± 0.028 | 0.968 ± 0.006 | 0.974 ± 0.005 | 0.979 ± 0.004 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -14.85 | +0.848 | -0.034 |
| <Y3> | +14.04 | +0.000 | +0.812 |
| <Y7> | +6.91 | +0.000 | +0.437 |
| <X7> | -6.62 | +0.818 | +0.191 |
| <X6X7> | -5.05 | +0.494 | +0.069 |
| <Z4Y5> | +5.05 | +0.000 | +0.373 |
| <Y0Y1> | -4.84 | +0.355 | -0.274 |
| <X2X3> | -4.79 | +0.486 | +0.067 |
| <X5Z6> | -4.61 | +0.029 | -0.231 |
| <Z7> | +4.60 | +0.002 | +0.401 |
| <Y4Y5> | -4.42 | +0.388 | -0.174 |
| <X4Z5> | +4.41 | -0.096 | +0.343 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

