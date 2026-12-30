# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.94, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.844, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.974, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.771 | 0.928 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.604 | 0.771 | 0.923 | 0.969 | 0.987 | 0.989 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.839 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.515 | 0.538 | 0.622 | 0.850 | 0.964 | 0.994 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 | 0.516 | 0.591 | 0.695 | 0.752 | 0.800 |
| QAE++ full score [as designed: clean training set] | 0.621 | 0.629 | 0.610 | 0.639 | 0.666 | 0.682 |
| QAE++ fidelity only [as designed: clean training set] | 0.659 | 0.736 | 0.764 | 0.775 | 0.776 | 0.776 |
| QAE++ full score [poisoned training set] | 0.551 | 0.546 | 0.546 | 0.561 | 0.571 | 0.578 |
| QAE++ fidelity only [poisoned training set] | 0.571 | 0.610 | 0.614 | 0.612 | 0.612 | 0.611 |
| QAE++ full score [trusted set only] | 0.832 | 0.865 | 0.895 | 0.958 | 0.980 | 0.984 |
| QAE++ fidelity only [trusted set only] | 0.905 | 0.988 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.574 | 0.629 | 0.685 | 0.786 | 0.802 | 0.834 |
| QSentry-PCA (best d,K) | 0.576 | 0.388 | 0.721 | 0.267 | 0.256 | 0.257 |
| Spectral signature | 0.497 | 0.502 | 0.492 | 0.496 | 0.499 | 0.498 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.28 / 0.43 | 0.67 / 0.76 | 0.99 / 0.93 | 1.00 / 0.95 | 1.00 / 0.93 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.14 | 0.34 / 0.50 | 0.66 / 0.76 | 0.85 / 0.86 | 0.95 / 0.89 | 0.94 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.41 / 0.55 | 0.96 / 0.93 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.12 | 0.06 / 0.14 | 0.12 / 0.23 | 0.42 / 0.55 | 0.81 / 0.85 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.06 / 0.12 | 0.09 / 0.16 | 0.16 / 0.26 | 0.22 / 0.37 | 0.25 / 0.48 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.15 | 0.06 / 0.14 | 0.04 / 0.08 | 0.02 / 0.03 | 0.01 / 0.02 | 0.01 / 0.02 |
| QAE++ fidelity only [as designed: clean training set] | 0.11 / 0.12 | 0.12 / 0.18 | 0.12 / 0.20 | 0.14 / 0.22 | 0.14 / 0.22 | 0.14 / 0.21 |
| QAE++ full score [poisoned training set] | 0.05 / 0.07 | 0.05 / 0.16 | 0.04 / 0.02 | 0.02 / 0.05 | 0.02 / 0.04 | 0.01 / 0.03 |
| QAE++ fidelity only [poisoned training set] | 0.06 / 0.07 | 0.04 / 0.06 | 0.05 / 0.09 | 0.04 / 0.08 | 0.05 / 0.08 | 0.04 / 0.07 |
| QAE++ full score [trusted set only] | 0.13 / 0.45 | 0.12 / 0.25 | 0.18 / 0.29 | 0.58 / 0.89 | 1.00 / 0.91 | 1.00 / 0.92 |
| QAE++ fidelity only [trusted set only] | 0.65 / 0.77 | 0.95 / 0.93 | 1.00 / 0.96 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.07 / 0.43 | 0.09 / 0.47 | 0.13 / 0.52 | 0.17 / 0.61 | 0.21 / 0.62 | 0.28 / 0.65 |
| QSentry-PCA (best d,K) | 0.08 / 0.39 | 0.03 / 0.29 | 0.12 / 0.49 | 0.01 / 0.13 | 0.00 / 0.10 | 0.00 / 0.08 |
| Spectral signature | 0.05 / 0.35 | 0.05 / 0.35 | 0.04 / 0.35 | 0.05 / 0.35 | 0.04 / 0.35 | 0.04 / 0.35 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.780 ± 0.064 | 0.927 ± 0.023 | 0.996 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.548 ± 0.042 | 0.714 ± 0.056 | 0.906 ± 0.034 | 0.962 ± 0.012 | 0.985 ± 0.009 | 0.987 ± 0.005 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.838 ± 0.029 | 0.990 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.498 ± 0.087 | 0.555 ± 0.078 | 0.603 ± 0.059 | 0.852 ± 0.016 | 0.957 ± 0.011 | 0.988 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.533 ± 0.069 | 0.489 ± 0.078 | 0.576 ± 0.073 | 0.701 ± 0.053 | 0.734 ± 0.035 | 0.788 ± 0.032 |
| QAE++ full score [as designed: clean training set] | 0.663 ± 0.051 | 0.641 ± 0.026 | 0.615 ± 0.032 | 0.618 ± 0.017 | 0.688 ± 0.021 | 0.696 ± 0.015 |
| QAE++ fidelity only [as designed: clean training set] | 0.659 ± 0.033 | 0.732 ± 0.026 | 0.746 ± 0.025 | 0.755 ± 0.012 | 0.757 ± 0.016 | 0.752 ± 0.017 |
| QAE++ full score [poisoned training set] | 0.513 ± 0.051 | 0.541 ± 0.048 | 0.567 ± 0.048 | 0.544 ± 0.029 | 0.581 ± 0.036 | 0.585 ± 0.023 |
| QAE++ fidelity only [poisoned training set] | 0.557 ± 0.032 | 0.602 ± 0.035 | 0.614 ± 0.011 | 0.596 ± 0.018 | 0.600 ± 0.021 | 0.601 ± 0.021 |
| QAE++ full score [trusted set only] | 0.813 ± 0.053 | 0.861 ± 0.014 | 0.920 ± 0.006 | 0.959 ± 0.003 | 0.986 ± 0.001 | 0.990 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.873 ± 0.044 | 0.981 ± 0.011 | 0.998 ± 0.002 | 0.999 ± 0.000 | 0.999 ± 0.000 | 0.999 ± 0.000 |
| QSentry-ICA (best d,K) | 0.609 ± 0.061 | 0.583 ± 0.040 | 0.647 ± 0.070 | 0.772 ± 0.073 | 0.726 ± 0.084 | 0.793 ± 0.043 |
| QSentry-PCA (best d,K) | 0.581 ± 0.066 | 0.566 ± 0.064 | 0.655 ± 0.031 | 0.633 ± 0.169 | 0.588 ± 0.169 | 0.569 ± 0.141 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -11.96 | +0.848 | -0.057 |
| <Y3> | +10.45 | +0.000 | +0.548 |
| <Y7> | -8.90 | +0.000 | -0.483 |
| <X2X3> | -6.94 | +0.486 | -0.143 |
| <Z4Y5> | +5.68 | +0.000 | +0.389 |
| <Y4Z5> | +5.32 | +0.000 | +0.169 |
| <X5Z6> | +4.94 | +0.029 | +0.331 |
| <X2Z3> | -4.14 | +0.009 | -0.287 |
| <Z3X4> | -4.04 | -0.001 | -0.144 |
| <Z2Z3> | -3.83 | +0.165 | -0.146 |
| <Y2Y3> | -3.72 | +0.131 | -0.228 |
| <X2> | -3.55 | +0.465 | +0.064 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

