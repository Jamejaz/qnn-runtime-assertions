# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.72, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.866, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.565 | 0.661 | 0.821 | 0.956 | 0.995 | 0.991 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 | 0.682 | 0.811 | 0.878 | 0.911 | 0.928 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.604 | 0.681 | 0.836 | 0.957 | 0.987 | 0.956 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 | 0.524 | 0.596 | 0.791 | 0.928 | 0.971 |
| Readout (Z, model output) + IF  [reference-set control] | 0.517 | 0.576 | 0.693 | 0.805 | 0.860 | 0.886 |
| QAE++ full score [as designed: clean training set] | 0.538 | 0.558 | 0.614 | 0.721 | 0.758 | 0.768 |
| QAE++ fidelity only [as designed: clean training set] | 0.543 | 0.586 | 0.621 | 0.655 | 0.660 | 0.660 |
| QAE++ full score [poisoned training set] | 0.542 | 0.570 | 0.627 | 0.726 | 0.756 | 0.773 |
| QAE++ fidelity only [poisoned training set] | 0.546 | 0.591 | 0.627 | 0.652 | 0.653 | 0.656 |
| QAE++ full score [trusted set only] | 0.604 | 0.665 | 0.720 | 0.807 | 0.850 | 0.866 |
| QAE++ fidelity only [trusted set only] | 0.629 | 0.738 | 0.804 | 0.833 | 0.848 | 0.852 |
| QSentry-ICA (best d,K) | 0.551 | 0.673 | 0.759 | 0.743 | 0.774 | 0.781 |
| QSentry-PCA (best d,K) | 0.534 | 0.676 | 0.754 | 0.799 | 0.821 | 0.831 |
| Spectral signature | 0.497 | 0.556 | 0.607 | 0.622 | 0.606 | 0.607 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.10 | 0.17 / 0.35 | 0.41 / 0.58 | 0.75 / 0.82 | 0.98 / 0.93 | 0.97 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.20 / 0.34 | 0.38 / 0.50 | 0.51 / 0.68 | 0.58 / 0.73 | 0.63 / 0.78 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.13 / 0.23 | 0.20 / 0.33 | 0.42 / 0.59 | 0.78 / 0.84 | 0.93 / 0.89 | 0.74 / 0.82 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.12 | 0.06 / 0.17 | 0.09 / 0.22 | 0.31 / 0.45 | 0.62 / 0.77 | 0.81 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.09 | 0.09 / 0.21 | 0.21 / 0.38 | 0.38 / 0.53 | 0.49 / 0.63 | 0.52 / 0.70 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.07 | 0.06 / 0.13 | 0.07 / 0.11 | 0.15 / 0.37 | 0.24 / 0.36 | 0.30 / 0.49 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.07 | 0.09 / 0.15 | 0.10 / 0.18 | 0.11 / 0.15 | 0.10 / 0.15 | 0.11 / 0.16 |
| QAE++ full score [poisoned training set] | 0.06 / 0.08 | 0.05 / 0.11 | 0.09 / 0.09 | 0.16 / 0.37 | 0.25 / 0.33 | 0.31 / 0.54 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.07 | 0.11 / 0.16 | 0.15 / 0.23 | 0.15 / 0.21 | 0.15 / 0.24 | 0.16 / 0.24 |
| QAE++ full score [trusted set only] | 0.07 / 0.08 | 0.07 / 0.10 | 0.08 / 0.11 | 0.11 / 0.25 | 0.17 / 0.57 | 0.35 / 0.62 |
| QAE++ fidelity only [trusted set only] | 0.18 / 0.31 | 0.29 / 0.40 | 0.38 / 0.50 | 0.40 / 0.53 | 0.41 / 0.56 | 0.41 / 0.54 |
| QSentry-ICA (best d,K) | 0.07 / 0.41 | 0.15 / 0.50 | 0.35 / 0.56 | 0.15 / 0.58 | 0.21 / 0.60 | 0.21 / 0.61 |
| QSentry-PCA (best d,K) | 0.07 / 0.40 | 0.16 / 0.51 | 0.28 / 0.57 | 0.40 / 0.58 | 0.44 / 0.58 | 0.45 / 0.58 |
| Spectral signature | 0.05 / 0.35 | 0.10 / 0.40 | 0.19 / 0.43 | 0.29 / 0.43 | 0.31 / 0.43 | 0.32 / 0.42 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.564 ± 0.083 | 0.715 ± 0.063 | 0.864 ± 0.045 | 0.964 ± 0.029 | 0.995 ± 0.002 | 0.993 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.580 ± 0.044 | 0.673 ± 0.049 | 0.812 ± 0.059 | 0.873 ± 0.043 | 0.897 ± 0.044 | 0.922 ± 0.043 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.603 ± 0.093 | 0.674 ± 0.075 | 0.846 ± 0.068 | 0.951 ± 0.025 | 0.982 ± 0.008 | 0.960 ± 0.017 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 ± 0.044 | 0.519 ± 0.107 | 0.568 ± 0.046 | 0.798 ± 0.022 | 0.928 ± 0.036 | 0.976 ± 0.008 |
| Readout (Z, model output) + IF  [reference-set control] | 0.539 ± 0.047 | 0.549 ± 0.011 | 0.736 ± 0.055 | 0.813 ± 0.067 | 0.866 ± 0.055 | 0.894 ± 0.043 |
| QAE++ full score [as designed: clean training set] | 0.544 ± 0.017 | 0.560 ± 0.051 | 0.586 ± 0.057 | 0.688 ± 0.098 | 0.732 ± 0.051 | 0.748 ± 0.045 |
| QAE++ fidelity only [as designed: clean training set] | 0.556 ± 0.035 | 0.578 ± 0.072 | 0.612 ± 0.078 | 0.650 ± 0.066 | 0.649 ± 0.044 | 0.651 ± 0.045 |
| QAE++ full score [poisoned training set] | 0.519 ± 0.041 | 0.557 ± 0.031 | 0.593 ± 0.036 | 0.684 ± 0.070 | 0.720 ± 0.056 | 0.737 ± 0.044 |
| QAE++ fidelity only [poisoned training set] | 0.559 ± 0.035 | 0.587 ± 0.065 | 0.617 ± 0.059 | 0.639 ± 0.031 | 0.648 ± 0.047 | 0.646 ± 0.044 |
| QAE++ full score [trusted set only] | 0.584 ± 0.037 | 0.632 ± 0.034 | 0.724 ± 0.018 | 0.814 ± 0.026 | 0.853 ± 0.032 | 0.875 ± 0.027 |
| QAE++ fidelity only [trusted set only] | 0.625 ± 0.043 | 0.746 ± 0.070 | 0.808 ± 0.028 | 0.840 ± 0.020 | 0.862 ± 0.033 | 0.866 ± 0.033 |
| QSentry-ICA (best d,K) | 0.606 ± 0.050 | 0.653 ± 0.077 | 0.693 ± 0.073 | 0.788 ± 0.084 | 0.750 ± 0.031 | 0.758 ± 0.061 |
| QSentry-PCA (best d,K) | 0.620 ± 0.062 | 0.566 ± 0.062 | 0.660 ± 0.109 | 0.667 ± 0.062 | 0.705 ± 0.028 | 0.714 ± 0.039 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4Y5> | +4.53 | +0.000 | +0.082 |
| <Y2X3> | +4.48 | +0.000 | +0.101 |
| <Y5Z6> | -4.07 | +0.000 | -0.075 |
| <Y2> | +3.93 | +0.000 | +0.098 |
| <X1Y2> | +3.27 | +0.000 | +0.068 |
| <Y4> | -3.21 | +0.000 | -0.039 |
| <Z3X4> | -3.21 | -0.001 | -0.081 |
| <X3Y4> | -3.15 | +0.000 | -0.040 |
| <Y6X7> | +3.03 | +0.000 | +0.066 |
| <Y5X6> | -2.88 | +0.000 | -0.042 |
| <Y1X2> | -2.64 | +0.000 | -0.051 |
| <Y6> | +2.34 | +0.000 | +0.056 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

