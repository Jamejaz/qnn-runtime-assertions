# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.975, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.945, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.827 | 0.976 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.580 | 0.827 | 0.976 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.908 | 0.986 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.488 | 0.581 | 0.765 | 0.989 | 1.000 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.542 | 0.560 | 0.660 | 0.867 | 0.982 | 0.985 |
| QAE++ full score [as designed: clean training set] | 0.988 | 0.987 | 0.979 | 0.989 | 0.996 | 1.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.782 | 0.922 | 0.916 | 0.884 | 0.916 | 0.928 |
| QAE++ fidelity only [poisoned training set] | 0.792 | 0.972 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.992 | 0.985 | 0.979 | 0.970 | 0.974 | 0.981 |
| QAE++ fidelity only [trusted set only] | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.616 | 0.643 | 0.835 | 0.974 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) | 0.530 | 0.599 | 0.726 | 0.971 | 1.000 | 1.000 |
| Spectral signature | 0.485 | 0.465 | 0.519 | 0.828 | 0.908 | 0.953 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.47 / 0.54 | 0.90 / 0.80 | 1.00 / 0.81 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.19 | 0.48 / 0.57 | 0.90 / 0.81 | 1.00 / 0.84 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.72 / 0.67 | 0.94 / 0.84 | 1.00 / 0.91 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.03 / 0.03 | 0.06 / 0.12 | 0.28 / 0.42 | 0.94 / 0.87 | 1.00 / 0.87 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.09 | 0.08 / 0.07 | 0.15 / 0.17 | 0.45 / 0.59 | 0.92 / 0.81 | 0.94 / 0.86 |
| QAE++ full score [as designed: clean training set] | 0.97 / 0.90 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.90 | 1.00 / 0.85 | 1.00 / 0.85 |
| QAE++ fidelity only [as designed: clean training set] | 0.98 / 0.89 | 1.00 / 0.90 | 1.00 / 0.85 | 1.00 / 0.80 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.36 / 0.43 | 0.39 / 0.63 | 0.09 / 0.15 | 0.09 / 0.11 | 0.20 / 0.23 | 0.28 / 0.32 |
| QAE++ fidelity only [poisoned training set] | 0.47 / 0.42 | 0.90 / 0.84 | 1.00 / 0.84 | 1.00 / 0.85 | 1.00 / 0.90 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.99 / 0.83 | 1.00 / 0.90 | 0.99 / 0.87 | 0.82 / 0.67 | 0.96 / 0.73 | 1.00 / 0.91 |
| QAE++ fidelity only [trusted set only] | 1.00 / 0.91 | 1.00 / 0.95 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.10 / 0.31 | 0.15 / 0.33 | 0.36 / 0.53 | 0.85 / 0.80 | 1.00 / 0.99 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.05 / 0.27 | 0.08 / 0.29 | 0.16 / 0.40 | 0.84 / 0.78 | 1.00 / 0.99 | 1.00 / 0.96 |
| Spectral signature | 0.05 / 0.18 | 0.02 / 0.17 | 0.07 / 0.22 | 0.49 / 0.54 | 0.64 / 0.63 | 0.74 / 0.67 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.914 ± 0.084 | 0.976 ± 0.054 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.642 ± 0.262 | 0.857 ± 0.076 | 0.983 ± 0.028 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.910 ± 0.084 | 0.960 ± 0.097 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.466 ± 0.144 | 0.570 ± 0.326 | 0.739 ± 0.156 | 0.995 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.631 ± 0.063 | 0.574 ± 0.158 | 0.633 ± 0.182 | 0.888 ± 0.107 | 0.988 ± 0.009 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.963 ± 0.017 | 0.967 ± 0.003 | 0.986 ± 0.008 | 0.953 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.995 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.753 ± 0.147 | 0.845 ± 0.148 | 0.904 ± 0.020 | 0.894 ± 0.017 | 0.933 ± 0.012 | 0.941 ± 0.023 |
| QAE++ fidelity only [poisoned training set] | 0.769 ± 0.136 | 0.919 ± 0.130 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.975 ± 0.007 | 0.981 ± 0.002 | 0.975 ± 0.007 | 0.979 ± 0.016 | 0.991 ± 0.007 | 0.993 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.677 ± 0.133 | 0.729 ± 0.116 | 0.743 ± 0.152 | 0.867 ± 0.128 | 0.937 ± 0.141 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.661 ± 0.170 | 0.682 ± 0.134 | 0.748 ± 0.116 | 0.870 ± 0.154 | 0.948 ± 0.143 | 0.742 ± 0.420 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7Z0> | -111.95 | -0.000 | -0.211 |
| <Y4Z5> | -84.73 | +0.000 | -0.070 |
| <X5Z6> | -49.96 | +0.000 | -0.092 |
| <X6Z7> | +35.02 | -0.000 | +0.172 |
| <Y6Z7> | +28.68 | +0.000 | +0.010 |
| <Z2Y3> | -26.72 | +0.000 | -0.041 |
| <Z5X6> | +21.15 | -0.000 | +0.158 |
| <Z6Y7> | +20.56 | +0.000 | +0.039 |
| <X4Z5> | +17.32 | +0.000 | +0.326 |
| <Z2X3> | +16.38 | -0.000 | +0.209 |
| <X1Z2> | +9.99 | -0.000 | +0.224 |
| <Y1Z2> | -9.93 | +0.000 | -0.041 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

