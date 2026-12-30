# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 6 (check: {"5": {"acc_reconstruction": 0.7, "acc_original": 0.995}, "6": {"acc_reconstruction": 0.983, "acc_original": 0.995}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.995}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.816 | 0.981 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.600 | 0.799 | 0.991 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.934 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.525 | 0.539 | 0.713 | 0.970 | 1.000 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.540 | 0.611 | 0.778 | 0.942 | 0.992 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.958 | 0.967 | 0.950 | 0.970 | 0.976 | 0.989 |
| QAE++ fidelity only [as designed: clean training set] | 0.978 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.868 | 0.942 | 0.934 | 0.956 | 0.984 | 0.999 |
| QAE++ fidelity only [poisoned training set] | 0.901 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.981 | 0.971 | 0.965 | 0.967 | 0.991 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.601 | 0.716 | 0.925 | 0.999 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) | 0.594 | 0.594 | 0.895 | 0.997 | 1.000 | 1.000 |
| Spectral signature | 0.514 | 0.527 | 0.785 | 0.982 | 1.000 | 1.000 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.39 / 0.50 | 0.92 / 0.85 | 1.00 / 0.79 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.21 | 0.40 / 0.51 | 0.96 / 0.85 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.75 / 0.74 | 0.98 / 0.83 | 1.00 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.11 | 0.06 / 0.09 | 0.21 / 0.25 | 0.86 / 0.82 | 1.00 / 0.84 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.15 | 0.12 / 0.22 | 0.31 / 0.42 | 0.65 / 0.60 | 0.97 / 0.89 | 1.00 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.85 / 0.81 | 0.90 / 0.87 | 0.36 / 0.54 | 1.00 / 0.67 | 1.00 / 0.90 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.92 / 0.84 | 1.00 / 0.95 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.56 / 0.62 | 0.28 / 0.29 | 0.14 / 0.20 | 0.42 / 0.42 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.68 / 0.69 | 0.98 / 0.96 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.83 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.97 / 0.88 | 0.95 / 0.86 | 0.80 / 0.82 | 0.77 / 0.75 | 1.00 / 0.87 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.98 / 0.96 | 1.00 / 0.87 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.32 | 0.23 / 0.40 | 0.66 / 0.66 | 1.00 / 0.96 | 1.00 / 1.00 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.09 / 0.31 | 0.09 / 0.31 | 0.55 / 0.60 | 0.99 / 0.92 | 1.00 / 0.99 | 1.00 / 1.00 |
| Spectral signature | 0.06 / 0.21 | 0.08 / 0.23 | 0.39 / 0.49 | 0.91 / 0.76 | 1.00 / 0.80 | 1.00 / 0.80 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.900 ± 0.080 | 0.986 ± 0.026 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.618 ± 0.146 | 0.875 ± 0.110 | 0.991 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.956 ± 0.060 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.455 ± 0.087 | 0.436 ± 0.264 | 0.739 ± 0.128 | 0.950 ± 0.081 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.600 ± 0.146 | 0.622 ± 0.108 | 0.709 ± 0.215 | 0.937 ± 0.082 | 0.992 ± 0.014 | 0.986 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.965 ± 0.033 | 0.956 ± 0.008 | 0.950 ± 0.006 | 0.953 ± 0.005 | 0.975 ± 0.002 | 0.980 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.962 ± 0.060 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.870 ± 0.072 | 0.942 ± 0.012 | 0.937 ± 0.016 | 0.964 ± 0.014 | 0.975 ± 0.004 | 1.000 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.869 ± 0.141 | 0.992 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.958 ± 0.015 | 0.964 ± 0.005 | 0.948 ± 0.010 | 0.962 ± 0.011 | 0.985 ± 0.006 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.759 ± 0.081 | 0.740 ± 0.096 | 0.838 ± 0.086 | 0.930 ± 0.020 | 0.988 ± 0.034 | 0.977 ± 0.063 |
| QSentry-PCA (best d,K) | 0.729 ± 0.145 | 0.731 ± 0.084 | 0.717 ± 0.220 | 0.934 ± 0.026 | 0.989 ± 0.031 | 0.990 ± 0.029 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z2X3> | -30.33 | -0.000 | -0.734 |
| <X2Z3> | +22.95 | -0.000 | +0.519 |
| <Z4X5> | -12.64 | -0.000 | -0.236 |
| <X3Z4> | -9.94 | +0.000 | -0.707 |
| <X6Z7> | -8.92 | -0.000 | -0.179 |
| <X2X3> | -7.41 | +0.846 | -0.191 |
| <Z7X0> | +6.84 | +0.000 | +0.477 |
| <Z6X7> | +6.50 | +0.000 | +0.236 |
| <X3X4> | -6.21 | +0.843 | +0.123 |
| <Z5X6> | -6.21 | -0.000 | -0.154 |
| <X1X2> | -5.44 | +0.856 | +0.295 |
| <Y3Y4> | +5.06 | -0.266 | -0.115 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

