# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.986, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.908, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.759 | 0.966 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.571 | 0.814 | 0.972 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.872 | 0.986 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.522 | 0.593 | 0.746 | 0.965 | 1.000 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 | 0.543 | 0.562 | 0.676 | 0.872 | 0.982 |
| QAE++ full score [as designed: clean training set] | 0.883 | 0.936 | 0.925 | 0.949 | 0.973 | 0.990 |
| QAE++ fidelity only [as designed: clean training set] | 0.916 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.726 | 0.844 | 0.899 | 0.950 | 0.974 | 0.996 |
| QAE++ fidelity only [poisoned training set] | 0.744 | 0.908 | 0.991 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.963 | 0.965 | 0.953 | 0.955 | 0.973 | 0.987 |
| QAE++ fidelity only [trusted set only] | 0.983 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.544 | 0.560 | 0.614 | 0.814 | 0.970 | 1.000 |
| QSentry-PCA (best d,K) | 0.495 | 0.547 | 0.611 | 0.710 | 0.868 | 0.905 |
| Spectral signature | 0.486 | 0.484 | 0.477 | 0.563 | 0.570 | 0.668 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.33 / 0.28 | 0.86 / 0.81 | 1.00 / 0.83 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.18 | 0.42 / 0.53 | 0.89 / 0.79 | 1.00 / 0.91 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.58 / 0.63 | 0.96 / 0.82 | 1.00 / 0.90 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.09 | 0.10 / 0.15 | 0.25 / 0.35 | 0.85 / 0.80 | 1.00 / 0.91 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.11 | 0.07 / 0.14 | 0.08 / 0.15 | 0.18 / 0.26 | 0.48 / 0.56 | 0.98 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.53 / 0.60 | 0.21 / 0.36 | 0.14 / 0.54 | 0.25 / 0.84 | 1.00 / 0.87 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.73 / 0.64 | 0.98 / 0.93 | 1.00 / 0.87 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.20 / 0.37 | 0.08 / 0.19 | 0.11 / 0.45 | 0.34 / 0.36 | 1.00 / 0.90 | 1.00 / 0.92 |
| QAE++ fidelity only [poisoned training set] | 0.29 / 0.35 | 0.60 / 0.66 | 0.94 / 0.84 | 1.00 / 0.92 | 1.00 / 0.84 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.89 / 0.85 | 0.80 / 0.65 | 0.59 / 0.78 | 0.68 / 0.81 | 1.00 / 0.86 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.97 / 0.87 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.07 / 0.28 | 0.07 / 0.30 | 0.07 / 0.32 | 0.36 / 0.50 | 0.86 / 0.82 | 1.00 / 0.94 |
| QSentry-PCA (best d,K) | 0.06 / 0.25 | 0.04 / 0.28 | 0.06 / 0.32 | 0.27 / 0.43 | 0.58 / 0.64 | 0.68 / 0.63 |
| Spectral signature | 0.04 / 0.20 | 0.03 / 0.19 | 0.04 / 0.19 | 0.09 / 0.27 | 0.08 / 0.27 | 0.00 / 0.36 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.828 ± 0.112 | 0.937 ± 0.084 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.615 ± 0.273 | 0.839 ± 0.052 | 0.994 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.952 ± 0.067 | 0.968 ± 0.083 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.522 ± 0.097 | 0.546 ± 0.189 | 0.792 ± 0.058 | 0.994 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.598 ± 0.189 | 0.545 ± 0.220 | 0.516 ± 0.215 | 0.797 ± 0.100 | 0.900 ± 0.049 | 0.973 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.861 ± 0.161 | 0.925 ± 0.012 | 0.958 ± 0.014 | 0.976 ± 0.003 | 0.978 ± 0.007 | 0.982 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.885 ± 0.123 | 0.999 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.710 ± 0.078 | 0.832 ± 0.115 | 0.896 ± 0.027 | 0.976 ± 0.007 | 0.980 ± 0.007 | 0.990 ± 0.008 |
| QAE++ fidelity only [poisoned training set] | 0.732 ± 0.095 | 0.888 ± 0.107 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.932 ± 0.072 | 0.988 ± 0.011 | 0.961 ± 0.017 | 0.964 ± 0.008 | 0.988 ± 0.002 | 0.984 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.977 ± 0.055 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.700 ± 0.105 | 0.659 ± 0.160 | 0.653 ± 0.107 | 0.838 ± 0.073 | 0.879 ± 0.059 | 0.996 ± 0.010 |
| QSentry-PCA (best d,K) | 0.613 ± 0.081 | 0.573 ± 0.191 | 0.639 ± 0.122 | 0.704 ± 0.140 | 0.819 ± 0.081 | 1.000 ± 0.001 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X0Z1> | -31.35 | -0.000 | -0.241 |
| <Z0X1> | +28.02 | -0.000 | +0.335 |
| <Z2X3> | -24.00 | -0.000 | -0.199 |
| <Y2Z3> | -22.41 | +0.000 | -0.062 |
| <Z4X5> | +21.84 | -0.000 | +0.339 |
| <Z4Y5> | -21.21 | +0.000 | -0.042 |
| <Z5X6> | -15.13 | -0.000 | -0.166 |
| <X2Z3> | +12.48 | -0.000 | +0.309 |
| <Z0Y1> | -12.13 | +0.000 | -0.046 |
| <X4Z5> | -11.85 | +0.000 | -0.164 |
| <Y0Z1> | +10.37 | +0.000 | +0.059 |
| <X5Z6> | +9.89 | +0.000 | +0.321 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

