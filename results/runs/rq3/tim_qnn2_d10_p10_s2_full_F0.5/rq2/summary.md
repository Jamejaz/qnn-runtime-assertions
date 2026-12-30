# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.983, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.874, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.967, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.821 | 0.953 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.596 | 0.825 | 0.974 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.900 | 0.972 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.511 | 0.557 | 0.731 | 0.947 | 1.000 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.535 | 0.535 | 0.613 | 0.832 | 0.968 | 0.984 |
| QAE++ full score [as designed: clean training set] | 0.924 | 0.971 | 0.958 | 0.971 | 0.986 | 1.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.941 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.842 | 0.949 | 0.929 | 0.941 | 0.958 | 0.948 |
| QAE++ fidelity only [poisoned training set] | 0.866 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.964 | 0.975 | 0.953 | 0.940 | 0.946 | 0.951 |
| QAE++ fidelity only [trusted set only] | 0.980 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.565 | 0.581 | 0.774 | 0.965 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) | 0.518 | 0.580 | 0.705 | 0.955 | 0.998 | 1.000 |
| Spectral signature | 0.476 | 0.482 | 0.594 | 0.691 | 0.836 | 0.994 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.44 / 0.51 | 0.87 / 0.78 | 1.00 / 0.81 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.18 | 0.51 / 0.57 | 0.90 / 0.82 | 1.00 / 0.84 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.69 / 0.66 | 0.89 / 0.81 | 1.00 / 0.91 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.07 | 0.08 / 0.15 | 0.26 / 0.39 | 0.78 / 0.76 | 1.00 / 0.90 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.12 | 0.09 / 0.12 | 0.13 / 0.19 | 0.36 / 0.39 | 0.82 / 0.79 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.72 / 0.74 | 0.96 / 0.77 | 0.76 / 0.83 | 1.00 / 0.90 | 1.00 / 0.84 | 1.00 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.79 / 0.78 | 0.99 / 0.89 | 1.00 / 0.85 | 1.00 / 0.79 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.53 / 0.60 | 0.65 / 0.37 | 0.10 / 0.15 | 0.20 / 0.15 | 0.79 / 0.87 | 0.21 / 0.29 |
| QAE++ fidelity only [poisoned training set] | 0.59 / 0.63 | 0.96 / 0.92 | 1.00 / 0.93 | 1.00 / 0.87 | 1.00 / 0.88 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.92 / 0.86 | 0.98 / 0.82 | 0.58 / 0.63 | 0.42 / 0.79 | 0.48 / 0.10 | 0.55 / 0.06 |
| QAE++ fidelity only [trusted set only] | 0.97 / 0.90 | 1.00 / 0.95 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.29 | 0.08 / 0.31 | 0.26 / 0.46 | 0.80 / 0.76 | 1.00 / 0.98 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.03 / 0.26 | 0.08 / 0.29 | 0.14 / 0.38 | 0.78 / 0.74 | 1.00 / 0.97 | 1.00 / 0.99 |
| Spectral signature | 0.05 / 0.16 | 0.04 / 0.21 | 0.13 / 0.28 | 0.22 / 0.40 | 0.22 / 0.51 | 0.99 / 0.79 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.899 ± 0.085 | 0.961 ± 0.055 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.581 ± 0.195 | 0.859 ± 0.076 | 0.982 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.876 ± 0.079 | 0.993 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.502 ± 0.108 | 0.571 ± 0.081 | 0.776 ± 0.137 | 0.964 ± 0.037 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.625 ± 0.182 | 0.531 ± 0.207 | 0.556 ± 0.075 | 0.850 ± 0.102 | 0.986 ± 0.011 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.905 ± 0.136 | 0.983 ± 0.007 | 0.941 ± 0.010 | 0.973 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.913 ± 0.120 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.807 ± 0.121 | 0.931 ± 0.026 | 0.930 ± 0.012 | 0.947 ± 0.011 | 0.976 ± 0.006 | 0.954 ± 0.012 |
| QAE++ fidelity only [poisoned training set] | 0.822 ± 0.115 | 0.988 ± 0.021 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.946 ± 0.067 | 0.981 ± 0.008 | 0.996 ± 0.008 | 0.951 ± 0.010 | 0.932 ± 0.024 | 0.979 ± 0.013 |
| QAE++ fidelity only [trusted set only] | 0.977 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.726 ± 0.057 | 0.647 ± 0.109 | 0.775 ± 0.135 | 0.785 ± 0.143 | 0.917 ± 0.147 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.788 ± 0.071 | 0.630 ± 0.148 | 0.635 ± 0.226 | 0.774 ± 0.144 | 0.986 ± 0.025 | 0.868 ± 0.097 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7Z0> | -93.84 | -0.000 | -0.217 |
| <Y4Z5> | -76.28 | +0.000 | -0.039 |
| <Y6Z7> | +69.31 | +0.000 | +0.016 |
| <X5Z6> | -47.94 | +0.000 | -0.094 |
| <X6Z7> | +28.75 | -0.000 | +0.178 |
| <Z2Y3> | -23.95 | +0.000 | -0.022 |
| <Z5X6> | +20.24 | -0.000 | +0.164 |
| <Z6Y7> | +18.67 | +0.000 | +0.023 |
| <X4Z5> | +17.95 | +0.000 | +0.342 |
| <Z2X3> | +16.67 | -0.000 | +0.212 |
| <Z5Y6> | +12.48 | +0.000 | +0.017 |
| <X1Z2> | +9.93 | -0.000 | +0.208 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

