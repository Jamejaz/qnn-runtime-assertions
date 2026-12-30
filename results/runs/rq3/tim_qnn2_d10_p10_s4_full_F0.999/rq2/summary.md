# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.926, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.914, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.774 | 0.931 | 0.975 | 0.997 | 0.999 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.609 | 0.821 | 0.958 | 0.991 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.865 | 0.953 | 0.989 | 0.998 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.516 | 0.543 | 0.669 | 0.926 | 0.990 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.528 | 0.654 | 0.837 | 0.976 | 0.996 | 0.997 |
| QAE++ full score [as designed: clean training set] | 0.516 | 0.545 | 0.637 | 0.678 | 0.673 | 0.850 |
| QAE++ fidelity only [as designed: clean training set] | 0.512 | 0.546 | 0.671 | 0.816 | 0.909 | 0.945 |
| QAE++ full score [poisoned training set] | 0.519 | 0.529 | 0.640 | 0.688 | 0.673 | 0.860 |
| QAE++ fidelity only [poisoned training set] | 0.513 | 0.544 | 0.667 | 0.805 | 0.898 | 0.936 |
| QAE++ full score [trusted set only] | 0.844 | 0.944 | 0.938 | 0.904 | 0.870 | 0.990 |
| QAE++ fidelity only [trusted set only] | 0.851 | 0.969 | 0.989 | 0.999 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.608 | 0.807 | 0.941 | 0.985 | 0.998 | 1.000 |
| QSentry-PCA (best d,K) | 0.566 | 0.784 | 0.949 | 0.991 | 0.998 | 1.000 |
| Spectral signature | 0.464 | 0.630 | 0.853 | 0.955 | 0.977 | 0.985 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.35 / 0.46 | 0.79 / 0.77 | 0.91 / 0.76 | 0.98 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.23 | 0.49 / 0.54 | 0.86 / 0.80 | 0.96 / 0.89 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.61 / 0.65 | 0.83 / 0.76 | 0.96 / 0.90 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.14 | 0.06 / 0.11 | 0.15 / 0.26 | 0.74 / 0.75 | 0.96 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.07 | 0.20 / 0.32 | 0.48 / 0.51 | 0.89 / 0.85 | 0.98 / 0.89 | 1.00 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.11 | 0.08 / 0.15 | 0.05 / 0.15 | 0.04 / 0.07 | 0.06 / 0.13 | 0.28 / 0.35 |
| QAE++ fidelity only [as designed: clean training set] | 0.07 / 0.08 | 0.11 / 0.03 | 0.20 / 0.27 | 0.37 / 0.37 | 0.58 / 0.63 | 0.62 / 0.66 |
| QAE++ full score [poisoned training set] | 0.09 / 0.14 | 0.05 / 0.07 | 0.06 / 0.12 | 0.04 / 0.19 | 0.07 / 0.11 | 0.27 / 0.33 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.09 | 0.11 / 0.03 | 0.19 / 0.26 | 0.36 / 0.37 | 0.57 / 0.58 | 0.60 / 0.65 |
| QAE++ full score [trusted set only] | 0.68 / 0.64 | 0.80 / 0.77 | 0.57 / 0.73 | 0.08 / 0.50 | 0.10 / 0.14 | 0.91 / 0.84 |
| QAE++ fidelity only [trusted set only] | 0.73 / 0.74 | 0.89 / 0.88 | 0.96 / 0.92 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.13 / 0.31 | 0.34 / 0.49 | 0.70 / 0.71 | 0.92 / 0.87 | 0.99 / 0.95 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.07 / 0.27 | 0.25 / 0.47 | 0.73 / 0.71 | 0.95 / 0.90 | 0.99 / 0.96 | 1.00 / 0.98 |
| Spectral signature | 0.04 / 0.17 | 0.17 / 0.32 | 0.52 / 0.57 | 0.82 / 0.71 | 0.91 / 0.75 | 0.94 / 0.76 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.658 ± 0.137 | 0.923 ± 0.061 | 0.950 ± 0.072 | 0.993 ± 0.009 | 0.998 ± 0.007 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.596 ± 0.331 | 0.822 ± 0.076 | 0.953 ± 0.061 | 0.990 ± 0.011 | 0.997 ± 0.004 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.830 ± 0.110 | 0.932 ± 0.081 | 0.995 ± 0.013 | 0.998 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.419 ± 0.197 | 0.671 ± 0.133 | 0.706 ± 0.096 | 0.943 ± 0.063 | 0.967 ± 0.051 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.616 ± 0.210 | 0.711 ± 0.112 | 0.870 ± 0.122 | 0.973 ± 0.033 | 0.997 ± 0.006 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.528 ± 0.106 | 0.582 ± 0.159 | 0.692 ± 0.134 | 0.719 ± 0.106 | 0.699 ± 0.056 | 0.878 ± 0.033 |
| QAE++ fidelity only [as designed: clean training set] | 0.510 ± 0.056 | 0.584 ± 0.087 | 0.629 ± 0.098 | 0.773 ± 0.124 | 0.926 ± 0.052 | 0.968 ± 0.026 |
| QAE++ full score [poisoned training set] | 0.532 ± 0.106 | 0.584 ± 0.176 | 0.664 ± 0.134 | 0.687 ± 0.138 | 0.678 ± 0.079 | 0.890 ± 0.033 |
| QAE++ fidelity only [poisoned training set] | 0.510 ± 0.056 | 0.559 ± 0.103 | 0.625 ± 0.099 | 0.769 ± 0.124 | 0.922 ± 0.055 | 0.965 ± 0.027 |
| QAE++ full score [trusted set only] | 0.757 ± 0.146 | 0.914 ± 0.135 | 0.958 ± 0.016 | 0.871 ± 0.021 | 0.863 ± 0.032 | 0.982 ± 0.015 |
| QAE++ fidelity only [trusted set only] | 0.774 ± 0.135 | 0.929 ± 0.123 | 0.998 ± 0.002 | 0.998 ± 0.003 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.728 ± 0.211 | 0.802 ± 0.062 | 0.919 ± 0.046 | 0.974 ± 0.017 | 0.998 ± 0.003 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.724 ± 0.148 | 0.731 ± 0.101 | 0.917 ± 0.074 | 0.981 ± 0.016 | 0.999 ± 0.001 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 1.000.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | -20.02 | -0.000 | -0.017 |
| <Z4X5> | -15.50 | -0.000 | -0.015 |
| <X3Z4> | -14.75 | +0.000 | -0.017 |
| <Z4Y5> | -13.48 | +0.000 | -0.000 |
| <Y3Z4> | -12.94 | +0.000 | -0.000 |
| <X2Z3> | +12.66 | -0.000 | +0.036 |
| <Z2X3> | -11.11 | -0.000 | -0.021 |
| <Y2Z3> | -10.37 | +0.000 | -0.000 |
| <Z2Y3> | -7.80 | +0.000 | -0.000 |
| <Z7Y0> | +6.40 | +0.000 | +0.000 |
| <Z6X7> | +5.91 | +0.000 | +0.022 |
| <Z5X6> | -5.35 | -0.000 | -0.013 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

