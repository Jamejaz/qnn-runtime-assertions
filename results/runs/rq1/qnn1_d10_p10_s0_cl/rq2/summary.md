# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.909, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.818, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.974, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.757 | 0.893 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.534 | 0.667 | 0.888 | 0.962 | 0.988 | 0.989 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.813 | 0.987 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.502 | 0.569 | 0.689 | 0.866 | 0.980 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 | 0.553 | 0.660 | 0.768 | 0.847 | 0.853 |
| QAE++ full score [as designed: clean training set] | 0.705 | 0.731 | 0.731 | 0.746 | 0.765 | 0.766 |
| QAE++ fidelity only [as designed: clean training set] | 0.743 | 0.837 | 0.872 | 0.882 | 0.884 | 0.885 |
| QAE++ full score [poisoned training set] | 0.627 | 0.651 | 0.657 | 0.702 | 0.712 | 0.714 |
| QAE++ fidelity only [poisoned training set] | 0.658 | 0.723 | 0.746 | 0.753 | 0.754 | 0.755 |
| QAE++ full score [trusted set only] | 0.833 | 0.864 | 0.898 | 0.954 | 0.971 | 0.977 |
| QAE++ fidelity only [trusted set only] | 0.893 | 0.989 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.544 | 0.678 | 0.848 | 0.945 | 0.971 | 0.978 |
| QSentry-PCA (best d,K) | 0.576 | 0.700 | 0.840 | 0.914 | 0.950 | 0.959 |
| Spectral signature | 0.500 | 0.517 | 0.569 | 0.631 | 0.655 | 0.667 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.25 / 0.41 | 0.53 / 0.71 | 0.98 / 0.95 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.93 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.08 | 0.16 / 0.31 | 0.51 / 0.69 | 0.76 / 0.88 | 0.96 / 0.94 | 0.98 / 0.94 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.37 / 0.52 | 0.94 / 0.93 | 1.00 / 0.97 | 1.00 / 0.97 | 1.00 / 0.95 | 1.00 / 0.92 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.13 | 0.08 / 0.18 | 0.18 / 0.39 | 0.45 / 0.54 | 0.89 / 0.92 | 0.99 / 0.94 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.16 | 0.07 / 0.14 | 0.13 / 0.13 | 0.23 / 0.37 | 0.39 / 0.51 | 0.32 / 0.58 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.42 | 0.09 / 0.28 | 0.11 / 0.21 | 0.12 / 0.17 | 0.10 / 0.23 | 0.11 / 0.14 |
| QAE++ fidelity only [as designed: clean training set] | 0.24 / 0.29 | 0.39 / 0.51 | 0.49 / 0.63 | 0.54 / 0.67 | 0.55 / 0.68 | 0.55 / 0.67 |
| QAE++ full score [poisoned training set] | 0.07 / 0.14 | 0.08 / 0.16 | 0.09 / 0.19 | 0.11 / 0.18 | 0.11 / 0.16 | 0.10 / 0.19 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.18 | 0.18 / 0.34 | 0.23 / 0.35 | 0.25 / 0.39 | 0.26 / 0.41 | 0.26 / 0.43 |
| QAE++ full score [trusted set only] | 0.17 / 0.15 | 0.12 / 0.29 | 0.20 / 0.28 | 0.46 / 0.93 | 0.96 / 0.94 | 1.00 / 0.95 |
| QAE++ fidelity only [trusted set only] | 0.61 / 0.78 | 0.96 / 0.94 | 1.00 / 0.98 | 1.00 / 0.98 | 1.00 / 0.98 | 1.00 / 0.98 |
| QSentry-ICA (best d,K) | 0.07 / 0.48 | 0.16 / 0.59 | 0.44 / 0.74 | 0.74 / 0.85 | 0.87 / 0.90 | 0.90 / 0.92 |
| QSentry-PCA (best d,K) | 0.09 / 0.51 | 0.17 / 0.61 | 0.41 / 0.73 | 0.66 / 0.81 | 0.81 / 0.87 | 0.85 / 0.88 |
| Spectral signature | 0.05 / 0.50 | 0.07 / 0.51 | 0.08 / 0.54 | 0.13 / 0.58 | 0.15 / 0.59 | 0.16 / 0.59 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.774 ± 0.061 | 0.926 ± 0.024 | 0.995 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.563 ± 0.030 | 0.753 ± 0.027 | 0.925 ± 0.016 | 0.973 ± 0.010 | 0.990 ± 0.004 | 0.989 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.835 ± 0.045 | 0.990 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 ± 0.072 | 0.580 ± 0.057 | 0.720 ± 0.049 | 0.883 ± 0.039 | 0.985 ± 0.011 | 0.998 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 ± 0.051 | 0.586 ± 0.099 | 0.697 ± 0.065 | 0.838 ± 0.018 | 0.861 ± 0.036 | 0.914 ± 0.015 |
| QAE++ full score [as designed: clean training set] | 0.617 ± 0.038 | 0.667 ± 0.021 | 0.725 ± 0.032 | 0.744 ± 0.043 | 0.759 ± 0.021 | 0.771 ± 0.025 |
| QAE++ fidelity only [as designed: clean training set] | 0.639 ± 0.042 | 0.721 ± 0.015 | 0.764 ± 0.024 | 0.754 ± 0.020 | 0.755 ± 0.017 | 0.758 ± 0.021 |
| QAE++ full score [poisoned training set] | 0.578 ± 0.038 | 0.568 ± 0.042 | 0.642 ± 0.034 | 0.710 ± 0.039 | 0.716 ± 0.036 | 0.717 ± 0.032 |
| QAE++ fidelity only [poisoned training set] | 0.588 ± 0.053 | 0.629 ± 0.024 | 0.642 ± 0.026 | 0.631 ± 0.026 | 0.631 ± 0.024 | 0.631 ± 0.022 |
| QAE++ full score [trusted set only] | 0.840 ± 0.033 | 0.880 ± 0.017 | 0.929 ± 0.013 | 0.970 ± 0.006 | 0.984 ± 0.003 | 0.991 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.883 ± 0.052 | 0.987 ± 0.006 | 0.999 ± 0.001 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.651 ± 0.048 | 0.700 ± 0.077 | 0.666 ± 0.061 | 0.792 ± 0.123 | 0.785 ± 0.049 | 0.721 ± 0.086 |
| QSentry-PCA (best d,K) | 0.561 ± 0.054 | 0.596 ± 0.069 | 0.579 ± 0.088 | 0.687 ± 0.099 | 0.646 ± 0.077 | 0.640 ± 0.056 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.991.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y7> | -15.20 | +0.000 | -0.446 |
| <X3> | -14.47 | +0.847 | -0.067 |
| <Y3> | +12.49 | +0.000 | +0.478 |
| <X2X3> | -7.53 | +0.486 | -0.088 |
| <Z2Y3> | +7.42 | +0.000 | +0.292 |
| <X7> | -5.52 | +0.818 | +0.374 |
| <Y2Z3> | +5.38 | +0.000 | +0.151 |
| <X2Z3> | -5.02 | +0.009 | -0.241 |
| <Z2Z3> | -4.91 | +0.163 | -0.193 |
| <Z7Y0> | -4.83 | +0.000 | -0.156 |
| <Z3> | -4.58 | +0.012 | -0.234 |
| <X3Y4> | +4.52 | +0.000 | +0.121 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

