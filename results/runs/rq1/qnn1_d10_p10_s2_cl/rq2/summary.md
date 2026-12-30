# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.633, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.783, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.867, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.640 | 0.821 | 0.967 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.532 | 0.638 | 0.786 | 0.930 | 0.959 | 0.964 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.637 | 0.879 | 0.996 | 1.000 | 1.000 | 0.998 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.492 | 0.531 | 0.591 | 0.848 | 0.975 | 0.983 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 | 0.565 | 0.710 | 0.835 | 0.877 | 0.923 |
| QAE++ full score [as designed: clean training set] | 0.844 | 0.858 | 0.876 | 0.912 | 0.939 | 0.952 |
| QAE++ fidelity only [as designed: clean training set] | 0.903 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.793 | 0.831 | 0.865 | 0.935 | 0.952 | 0.959 |
| QAE++ fidelity only [poisoned training set] | 0.866 | 0.987 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.836 | 0.860 | 0.875 | 0.940 | 0.956 | 0.963 |
| QAE++ fidelity only [trusted set only] | 0.918 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.610 | 0.728 | 0.848 | 0.952 | 0.971 | 0.979 |
| QSentry-PCA (best d,K) | 0.609 | 0.743 | 0.861 | 0.946 | 0.963 | 0.969 |
| Spectral signature | 0.482 | 0.529 | 0.568 | 0.606 | 0.625 | 0.638 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.14 / 0.23 | 0.37 / 0.62 | 0.82 / 0.88 | 1.00 / 0.96 | 1.00 / 0.94 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.09 | 0.14 / 0.37 | 0.27 / 0.45 | 0.58 / 0.81 | 0.71 / 0.88 | 0.73 / 0.85 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.14 / 0.19 | 0.51 / 0.64 | 0.98 / 0.96 | 1.00 / 0.98 | 1.00 / 0.96 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.05 / 0.10 | 0.09 / 0.20 | 0.38 / 0.47 | 0.85 / 0.90 | 0.94 / 0.94 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.14 | 0.08 / 0.18 | 0.21 / 0.38 | 0.37 / 0.50 | 0.43 / 0.75 | 0.64 / 0.83 |
| QAE++ full score [as designed: clean training set] | 0.24 / 0.39 | 0.14 / 0.20 | 0.20 / 0.52 | 0.25 / 0.45 | 0.32 / 0.51 | 0.39 / 0.94 |
| QAE++ fidelity only [as designed: clean training set] | 0.58 / 0.67 | 0.96 / 0.94 | 1.00 / 0.97 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.93 |
| QAE++ full score [poisoned training set] | 0.10 / 0.26 | 0.11 / 0.21 | 0.15 / 0.42 | 0.27 / 0.65 | 0.38 / 0.91 | 0.64 / 0.90 |
| QAE++ fidelity only [poisoned training set] | 0.58 / 0.72 | 0.93 / 0.93 | 1.00 / 0.94 | 1.00 / 0.93 | 1.00 / 0.94 | 1.00 / 0.93 |
| QAE++ full score [trusted set only] | 0.11 / 0.22 | 0.12 / 0.19 | 0.16 / 0.33 | 0.19 / 0.37 | 0.89 / 0.94 | 1.00 / 0.92 |
| QAE++ fidelity only [trusted set only] | 0.70 / 0.81 | 0.99 / 0.94 | 1.00 / 0.94 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.93 |
| QSentry-ICA (best d,K) | 0.10 / 0.54 | 0.22 / 0.63 | 0.48 / 0.75 | 0.77 / 0.86 | 0.86 / 0.90 | 0.89 / 0.91 |
| QSentry-PCA (best d,K) | 0.09 / 0.46 | 0.24 / 0.64 | 0.48 / 0.75 | 0.75 / 0.85 | 0.82 / 0.88 | 0.85 / 0.89 |
| Spectral signature | 0.04 / 0.49 | 0.07 / 0.51 | 0.10 / 0.54 | 0.11 / 0.56 | 0.14 / 0.57 | 0.14 / 0.58 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.676 ± 0.076 | 0.870 ± 0.008 | 0.992 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.574 ± 0.036 | 0.771 ± 0.055 | 0.889 ± 0.033 | 0.979 ± 0.016 | 0.984 ± 0.007 | 0.983 ± 0.008 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.677 ± 0.067 | 0.941 ± 0.021 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 ± 0.074 | 0.518 ± 0.050 | 0.616 ± 0.076 | 0.883 ± 0.045 | 0.986 ± 0.007 | 0.999 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.545 ± 0.062 | 0.513 ± 0.062 | 0.725 ± 0.059 | 0.837 ± 0.054 | 0.879 ± 0.031 | 0.914 ± 0.032 |
| QAE++ full score [as designed: clean training set] | 0.840 ± 0.036 | 0.902 ± 0.012 | 0.907 ± 0.013 | 0.955 ± 0.010 | 0.973 ± 0.004 | 0.987 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.904 ± 0.027 | 0.993 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.805 ± 0.040 | 0.839 ± 0.013 | 0.901 ± 0.008 | 0.957 ± 0.005 | 0.981 ± 0.003 | 0.990 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.875 ± 0.052 | 0.989 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.811 ± 0.039 | 0.864 ± 0.004 | 0.924 ± 0.013 | 0.966 ± 0.003 | 0.983 ± 0.001 | 0.984 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.901 ± 0.041 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.580 ± 0.060 | 0.610 ± 0.062 | 0.709 ± 0.064 | 0.762 ± 0.037 | 0.847 ± 0.059 | 0.819 ± 0.116 |
| QSentry-PCA (best d,K) | 0.537 ± 0.024 | 0.599 ± 0.047 | 0.487 ± 0.232 | 0.659 ± 0.025 | 0.691 ± 0.024 | 0.697 ± 0.024 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.988.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +13.67 | +0.000 | +0.304 |
| <X3> | -9.83 | +0.847 | +0.401 |
| <Y2Z3> | -6.80 | +0.000 | -0.117 |
| <Y6X7> | +6.31 | +0.000 | +0.194 |
| <X2X3> | -5.36 | +0.486 | +0.101 |
| <Y2X3> | -5.34 | +0.000 | -0.181 |
| <Y2> | -5.06 | +0.000 | -0.167 |
| <Y6> | +4.84 | +0.000 | +0.174 |
| <X2Y3> | +4.72 | +0.000 | +0.161 |
| <Z3Z4> | -4.35 | +0.016 | -0.364 |
| <X1Y2> | +4.04 | +0.000 | +0.180 |
| <Z4Y5> | -4.01 | +0.000 | -0.171 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

