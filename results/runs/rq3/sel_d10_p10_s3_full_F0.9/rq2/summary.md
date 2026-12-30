# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.926, "acc_original": 0.979}, "6": {"acc_reconstruction": 0.929, "acc_original": 0.979}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.979}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.562 | 0.680 | 0.823 | 0.960 | 0.996 | 0.989 |
| Shadow, input state, Z only + IF  [ablation] | 0.565 | 0.703 | 0.817 | 0.889 | 0.903 | 0.936 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.576 | 0.685 | 0.848 | 0.949 | 0.978 | 0.953 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.501 | 0.544 | 0.609 | 0.781 | 0.937 | 0.979 |
| Readout (Z, model output) + IF  [reference-set control] | 0.532 | 0.556 | 0.645 | 0.785 | 0.865 | 0.883 |
| QAE++ full score [as designed: clean training set] | 0.576 | 0.612 | 0.647 | 0.729 | 0.783 | 0.802 |
| QAE++ fidelity only [as designed: clean training set] | 0.576 | 0.652 | 0.697 | 0.713 | 0.728 | 0.728 |
| QAE++ full score [poisoned training set] | 0.534 | 0.537 | 0.596 | 0.666 | 0.721 | 0.754 |
| QAE++ fidelity only [poisoned training set] | 0.535 | 0.548 | 0.553 | 0.554 | 0.555 | 0.557 |
| QAE++ full score [trusted set only] | 0.603 | 0.658 | 0.717 | 0.820 | 0.877 | 0.894 |
| QAE++ fidelity only [trusted set only] | 0.615 | 0.720 | 0.782 | 0.828 | 0.841 | 0.845 |
| QSentry-ICA (best d,K) | 0.539 | 0.581 | 0.649 | 0.676 | 0.709 | 0.719 |
| QSentry-PCA (best d,K) | 0.504 | 0.552 | 0.612 | 0.677 | 0.712 | 0.725 |
| Spectral signature | 0.481 | 0.503 | 0.544 | 0.595 | 0.607 | 0.612 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.09 / 0.18 | 0.21 / 0.36 | 0.41 / 0.54 | 0.78 / 0.83 | 0.98 / 0.91 | 0.95 / 0.91 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.10 | 0.23 / 0.43 | 0.37 / 0.51 | 0.54 / 0.70 | 0.56 / 0.70 | 0.66 / 0.79 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.12 | 0.20 / 0.28 | 0.44 / 0.62 | 0.75 / 0.81 | 0.90 / 0.87 | 0.77 / 0.81 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.17 | 0.07 / 0.12 | 0.10 / 0.27 | 0.29 / 0.39 | 0.68 / 0.78 | 0.90 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.08 | 0.07 / 0.14 | 0.14 / 0.32 | 0.30 / 0.36 | 0.43 / 0.60 | 0.43 / 0.57 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.08 | 0.06 / 0.20 | 0.08 / 0.25 | 0.12 / 0.27 | 0.22 / 0.57 | 0.28 / 0.57 |
| QAE++ fidelity only [as designed: clean training set] | 0.12 / 0.21 | 0.17 / 0.23 | 0.26 / 0.41 | 0.29 / 0.45 | 0.31 / 0.49 | 0.31 / 0.51 |
| QAE++ full score [poisoned training set] | 0.05 / 0.15 | 0.04 / 0.09 | 0.08 / 0.25 | 0.12 / 0.34 | 0.18 / 0.30 | 0.22 / 0.41 |
| QAE++ fidelity only [poisoned training set] | 0.06 / 0.07 | 0.07 / 0.16 | 0.07 / 0.17 | 0.07 / 0.13 | 0.07 / 0.21 | 0.07 / 0.22 |
| QAE++ full score [trusted set only] | 0.06 / 0.24 | 0.07 / 0.12 | 0.09 / 0.21 | 0.16 / 0.45 | 0.32 / 0.67 | 0.40 / 0.67 |
| QAE++ fidelity only [trusted set only] | 0.14 / 0.25 | 0.23 / 0.30 | 0.34 / 0.52 | 0.39 / 0.60 | 0.42 / 0.61 | 0.42 / 0.61 |
| QSentry-ICA (best d,K) | 0.08 / 0.40 | 0.09 / 0.43 | 0.11 / 0.48 | 0.28 / 0.52 | 0.39 / 0.58 | 0.45 / 0.60 |
| QSentry-PCA (best d,K) | 0.06 / 0.38 | 0.05 / 0.41 | 0.08 / 0.46 | 0.26 / 0.52 | 0.37 / 0.58 | 0.44 / 0.60 |
| Spectral signature | 0.05 / 0.34 | 0.05 / 0.35 | 0.09 / 0.39 | 0.13 / 0.43 | 0.17 / 0.44 | 0.19 / 0.44 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.579 ± 0.033 | 0.686 ± 0.039 | 0.829 ± 0.039 | 0.965 ± 0.015 | 0.997 ± 0.001 | 0.990 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.558 ± 0.042 | 0.642 ± 0.040 | 0.836 ± 0.025 | 0.875 ± 0.031 | 0.905 ± 0.023 | 0.932 ± 0.023 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.559 ± 0.094 | 0.649 ± 0.075 | 0.816 ± 0.044 | 0.948 ± 0.027 | 0.985 ± 0.010 | 0.951 ± 0.018 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.532 ± 0.099 | 0.516 ± 0.061 | 0.619 ± 0.111 | 0.811 ± 0.032 | 0.958 ± 0.011 | 0.984 ± 0.006 |
| Readout (Z, model output) + IF  [reference-set control] | 0.535 ± 0.025 | 0.522 ± 0.089 | 0.682 ± 0.075 | 0.832 ± 0.040 | 0.903 ± 0.033 | 0.911 ± 0.037 |
| QAE++ full score [as designed: clean training set] | 0.585 ± 0.077 | 0.566 ± 0.083 | 0.634 ± 0.045 | 0.733 ± 0.048 | 0.773 ± 0.055 | 0.793 ± 0.039 |
| QAE++ fidelity only [as designed: clean training set] | 0.575 ± 0.068 | 0.620 ± 0.075 | 0.670 ± 0.091 | 0.694 ± 0.098 | 0.708 ± 0.096 | 0.707 ± 0.095 |
| QAE++ full score [poisoned training set] | 0.513 ± 0.062 | 0.514 ± 0.135 | 0.563 ± 0.022 | 0.641 ± 0.060 | 0.731 ± 0.040 | 0.746 ± 0.033 |
| QAE++ fidelity only [poisoned training set] | 0.510 ± 0.067 | 0.508 ± 0.096 | 0.501 ± 0.142 | 0.497 ± 0.122 | 0.502 ± 0.115 | 0.503 ± 0.121 |
| QAE++ full score [trusted set only] | 0.599 ± 0.056 | 0.625 ± 0.060 | 0.736 ± 0.033 | 0.835 ± 0.039 | 0.878 ± 0.036 | 0.899 ± 0.024 |
| QAE++ fidelity only [trusted set only] | 0.605 ± 0.052 | 0.693 ± 0.076 | 0.778 ± 0.055 | 0.809 ± 0.054 | 0.830 ± 0.051 | 0.830 ± 0.052 |
| QSentry-ICA (best d,K) | 0.609 ± 0.058 | 0.588 ± 0.029 | 0.633 ± 0.048 | 0.680 ± 0.074 | 0.684 ± 0.049 | 0.690 ± 0.050 |
| QSentry-PCA (best d,K) | 0.612 ± 0.048 | 0.571 ± 0.048 | 0.627 ± 0.064 | 0.656 ± 0.046 | 0.707 ± 0.033 | 0.656 ± 0.086 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +7.15 | -0.001 | +0.178 |
| <Z4Y5> | -6.85 | +0.000 | -0.057 |
| <Z3Y4> | +6.45 | +0.000 | +0.029 |
| <Y4> | +4.23 | +0.000 | +0.025 |
| <X3Y4> | +4.16 | +0.000 | +0.021 |
| <Y3X4> | -3.40 | +0.000 | -0.019 |
| <Y0X1> | -2.79 | +0.000 | -0.116 |
| <Y5> | +2.74 | +0.000 | +0.034 |
| <Y7> | -2.61 | +0.000 | -0.059 |
| <X1Y2> | -2.58 | +0.000 | -0.040 |
| <Z0Y1> | -2.44 | +0.000 | -0.069 |
| <Y1Z2> | -2.35 | +0.000 | -0.055 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

