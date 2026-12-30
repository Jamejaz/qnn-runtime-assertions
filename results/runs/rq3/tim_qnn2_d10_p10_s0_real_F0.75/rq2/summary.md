# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.742, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.49, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.848 | 0.957 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.566 | 0.792 | 0.990 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.842 | 0.975 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.522 | 0.580 | 0.730 | 0.936 | 1.000 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.504 | 0.537 | 0.580 | 0.692 | 0.914 | 0.980 |
| QAE++ full score [as designed: clean training set] | 0.783 | 0.935 | 0.910 | 0.904 | 0.948 | 0.949 |
| QAE++ fidelity only [as designed: clean training set] | 0.815 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.585 | 0.713 | 0.854 | 0.807 | 0.836 | 0.924 |
| QAE++ fidelity only [poisoned training set] | 0.594 | 0.754 | 0.974 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.832 | 0.940 | 0.913 | 0.883 | 0.913 | 0.971 |
| QAE++ fidelity only [trusted set only] | 0.847 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.512 | 0.592 | 0.661 | 0.813 | 0.962 | 1.000 |
| QSentry-PCA (best d,K) | 0.509 | 0.591 | 0.677 | 0.827 | 0.962 | 1.000 |
| Spectral signature | 0.483 | 0.516 | 0.504 | 0.626 | 0.700 | 0.848 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.54 / 0.60 | 0.84 / 0.76 | 1.00 / 0.87 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.18 | 0.40 / 0.51 | 0.95 / 0.79 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.53 / 0.60 | 0.90 / 0.83 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.07 | 0.09 / 0.16 | 0.26 / 0.34 | 0.72 / 0.72 | 1.00 / 0.89 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.15 | 0.06 / 0.12 | 0.08 / 0.10 | 0.23 / 0.20 | 0.69 / 0.71 | 1.00 / 0.87 |
| QAE++ full score [as designed: clean training set] | 0.65 / 0.60 | 0.32 / 0.29 | 0.08 / 0.26 | 0.12 / 0.16 | 0.35 / 0.50 | 0.49 / 0.44 |
| QAE++ fidelity only [as designed: clean training set] | 0.65 / 0.75 | 0.97 / 0.85 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.24 / 0.31 | 0.05 / 0.31 | 0.06 / 0.12 | 0.06 / 0.07 | 0.07 / 0.10 | 0.01 / 0.01 |
| QAE++ fidelity only [poisoned training set] | 0.23 / 0.32 | 0.54 / 0.62 | 0.89 / 0.89 | 1.00 / 0.94 | 1.00 / 0.88 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.72 / 0.67 | 0.32 / 0.76 | 0.07 / 0.27 | 0.06 / 0.11 | 0.06 / 0.10 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.71 / 0.80 | 1.00 / 0.92 | 1.00 / 0.97 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.26 | 0.10 / 0.30 | 0.13 / 0.36 | 0.38 / 0.52 | 0.85 / 0.83 | 1.00 / 0.94 |
| QSentry-PCA (best d,K) | 0.05 / 0.26 | 0.09 / 0.29 | 0.19 / 0.37 | 0.41 / 0.53 | 0.84 / 0.82 | 1.00 / 0.94 |
| Spectral signature | 0.04 / 0.17 | 0.06 / 0.20 | 0.06 / 0.23 | 0.13 / 0.33 | 0.17 / 0.39 | 0.28 / 0.44 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.815 ± 0.134 | 0.967 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.542 ± 0.115 | 0.866 ± 0.044 | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.756 ± 0.167 | 0.997 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.464 ± 0.162 | 0.601 ± 0.174 | 0.691 ± 0.086 | 0.954 ± 0.054 | 0.997 ± 0.008 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.549 ± 0.164 | 0.512 ± 0.126 | 0.594 ± 0.033 | 0.709 ± 0.093 | 0.949 ± 0.052 | 0.991 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.776 ± 0.179 | 0.952 ± 0.067 | 0.888 ± 0.006 | 0.917 ± 0.019 | 0.971 ± 0.018 | 0.955 ± 0.016 |
| QAE++ fidelity only [as designed: clean training set] | 0.776 ± 0.137 | 0.978 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.560 ± 0.189 | 0.767 ± 0.182 | 0.841 ± 0.164 | 0.778 ± 0.036 | 0.911 ± 0.015 | 0.929 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.575 ± 0.104 | 0.771 ± 0.162 | 0.907 ± 0.116 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.826 ± 0.133 | 0.923 ± 0.071 | 0.894 ± 0.015 | 0.906 ± 0.025 | 0.940 ± 0.001 | 0.993 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.816 ± 0.162 | 0.978 ± 0.055 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.701 ± 0.057 | 0.752 ± 0.097 | 0.779 ± 0.149 | 0.800 ± 0.087 | 0.754 ± 0.336 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.618 ± 0.124 | 0.725 ± 0.144 | 0.648 ± 0.127 | 0.793 ± 0.078 | 0.719 ± 0.391 | 0.898 ± 0.283 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3Z4> | -119.85 | +0.000 | -0.389 |
| <X6Z7> | +65.68 | -0.000 | +0.504 |
| <Z3X4> | +27.35 | -0.000 | +0.449 |
| <Z1X2> | +22.38 | +0.000 | +0.098 |
| <X4Z5> | +20.95 | +0.000 | +0.431 |
| <Z6X7> | -15.12 | +0.000 | -0.413 |
| <Z7X0> | +14.82 | +0.000 | +0.365 |
| <Z5X6> | +12.66 | -0.000 | +0.437 |
| <X2Z3> | +8.44 | -0.000 | +0.130 |
| <X7Z0> | -8.05 | -0.000 | -0.373 |
| <Z0X1> | -8.01 | -0.000 | -0.192 |
| <X0Z1> | +6.45 | -0.000 | +0.324 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

