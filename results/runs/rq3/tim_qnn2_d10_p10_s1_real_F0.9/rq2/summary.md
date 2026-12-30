# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.977, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.877, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.959, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.773 | 0.932 | 0.989 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.607 | 0.801 | 0.968 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.865 | 0.960 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.563 | 0.728 | 0.956 | 0.999 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.502 | 0.524 | 0.576 | 0.716 | 0.896 | 0.975 |
| QAE++ full score [as designed: clean training set] | 0.799 | 0.931 | 0.914 | 0.879 | 0.911 | 0.941 |
| QAE++ fidelity only [as designed: clean training set] | 0.814 | 0.974 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.788 | 0.912 | 0.904 | 0.832 | 0.746 | 0.775 |
| QAE++ fidelity only [poisoned training set] | 0.797 | 0.961 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.884 | 0.940 | 0.927 | 0.902 | 0.931 | 0.972 |
| QAE++ fidelity only [trusted set only] | 0.894 | 0.978 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.525 | 0.557 | 0.644 | 0.788 | 0.879 | 1.000 |
| QSentry-PCA (best d,K) | 0.532 | 0.472 | 0.583 | 0.758 | 0.876 | 1.000 |
| Spectral signature | 0.465 | 0.476 | 0.482 | 0.647 | 0.718 | 0.804 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.35 / 0.44 | 0.80 / 0.72 | 0.96 / 0.79 | 1.00 / 0.92 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.23 | 0.44 / 0.53 | 0.86 / 0.79 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.58 / 0.64 | 0.86 / 0.78 | 0.99 / 0.89 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.07 | 0.07 / 0.15 | 0.27 / 0.39 | 0.80 / 0.79 | 0.99 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.09 | 0.05 / 0.10 | 0.09 / 0.14 | 0.22 / 0.30 | 0.61 / 0.66 | 0.91 / 0.85 |
| QAE++ full score [as designed: clean training set] | 0.42 / 0.51 | 0.61 / 0.76 | 0.08 / 0.39 | 0.10 / 0.16 | 0.14 / 0.20 | 0.20 / 0.29 |
| QAE++ fidelity only [as designed: clean training set] | 0.51 / 0.52 | 0.90 / 0.89 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.41 / 0.49 | 0.36 / 0.71 | 0.10 / 0.15 | 0.06 / 0.08 | 0.06 / 0.10 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.44 / 0.52 | 0.85 / 0.80 | 1.00 / 0.93 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.67 / 0.67 | 0.71 / 0.78 | 0.21 / 0.21 | 0.15 / 0.18 | 0.32 / 0.36 | 0.71 / 0.73 |
| QAE++ fidelity only [trusted set only] | 0.80 / 0.78 | 0.93 / 0.89 | 1.00 / 0.83 | 1.00 / 0.90 | 1.00 / 0.85 | 1.00 / 0.93 |
| QSentry-ICA (best d,K) | 0.05 / 0.27 | 0.08 / 0.28 | 0.10 / 0.34 | 0.42 / 0.48 | 0.69 / 0.74 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.04 / 0.28 | 0.03 / 0.23 | 0.06 / 0.30 | 0.32 / 0.45 | 0.67 / 0.71 | 1.00 / 0.75 |
| Spectral signature | 0.03 / 0.17 | 0.04 / 0.17 | 0.05 / 0.18 | 0.17 / 0.33 | 0.33 / 0.44 | 0.48 / 0.44 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.749 ± 0.155 | 0.911 ± 0.082 | 0.993 ± 0.017 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.649 ± 0.115 | 0.793 ± 0.096 | 0.989 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.833 ± 0.114 | 0.960 ± 0.047 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.559 ± 0.115 | 0.572 ± 0.129 | 0.735 ± 0.067 | 0.951 ± 0.085 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.611 ± 0.190 | 0.437 ± 0.133 | 0.548 ± 0.143 | 0.639 ± 0.141 | 0.907 ± 0.088 | 0.994 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.761 ± 0.118 | 0.921 ± 0.038 | 0.943 ± 0.017 | 0.898 ± 0.032 | 0.939 ± 0.012 | 0.942 ± 0.012 |
| QAE++ fidelity only [as designed: clean training set] | 0.799 ± 0.161 | 0.961 ± 0.066 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.752 ± 0.139 | 0.896 ± 0.061 | 0.884 ± 0.016 | 0.835 ± 0.025 | 0.707 ± 0.034 | 0.843 ± 0.016 |
| QAE++ fidelity only [poisoned training set] | 0.806 ± 0.123 | 0.949 ± 0.077 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.850 ± 0.164 | 0.979 ± 0.008 | 0.939 ± 0.024 | 0.884 ± 0.035 | 0.955 ± 0.014 | 0.978 ± 0.023 |
| QAE++ fidelity only [trusted set only] | 0.872 ± 0.135 | 0.998 ± 0.002 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.709 ± 0.162 | 0.637 ± 0.187 | 0.647 ± 0.104 | 0.765 ± 0.081 | 0.893 ± 0.097 | 0.946 ± 0.108 |
| QSentry-PCA (best d,K) | 0.611 ± 0.090 | 0.654 ± 0.148 | 0.636 ± 0.107 | 0.642 ± 0.129 | 0.747 ± 0.134 | 0.724 ± 0.329 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | +128.24 | -0.000 | +0.309 |
| <X2Z3> | +23.96 | -0.000 | +0.293 |
| <Z1X2> | +13.40 | +0.000 | +0.283 |
| <Z7X0> | -7.42 | +0.000 | -0.129 |
| <X6Z7> | +6.28 | -0.000 | +0.346 |
| <X1Z2> | -5.95 | -0.000 | -0.098 |
| <Z3Z4> | +4.94 | +0.375 | +0.890 |
| <X4X5> | -4.68 | +0.846 | +0.149 |
| <X3X4> | -4.59 | +0.843 | +0.182 |
| <Z5X6> | +4.59 | -0.000 | +0.324 |
| <X2X3> | -4.52 | +0.846 | +0.164 |
| <Z2X3> | -4.38 | -0.000 | -0.066 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

