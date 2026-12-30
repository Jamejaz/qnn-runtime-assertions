# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.874, "acc_original": 0.988}, "6": {"acc_reconstruction": 0.902, "acc_original": 0.988}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.988}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.549 | 0.643 | 0.841 | 0.958 | 0.997 | 0.993 |
| Shadow, input state, Z only + IF  [ablation] | 0.571 | 0.712 | 0.849 | 0.925 | 0.953 | 0.960 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.574 | 0.706 | 0.876 | 0.974 | 0.997 | 0.977 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.515 | 0.531 | 0.619 | 0.820 | 0.941 | 0.981 |
| Readout (Z, model output) + IF  [reference-set control] | 0.511 | 0.570 | 0.664 | 0.798 | 0.852 | 0.885 |
| QAE++ full score [as designed: clean training set] | 0.584 | 0.627 | 0.698 | 0.808 | 0.870 | 0.893 |
| QAE++ fidelity only [as designed: clean training set] | 0.601 | 0.701 | 0.785 | 0.828 | 0.843 | 0.848 |
| QAE++ full score [poisoned training set] | 0.581 | 0.628 | 0.688 | 0.800 | 0.880 | 0.908 |
| QAE++ fidelity only [poisoned training set] | 0.592 | 0.684 | 0.767 | 0.802 | 0.816 | 0.820 |
| QAE++ full score [trusted set only] | 0.617 | 0.657 | 0.728 | 0.817 | 0.869 | 0.881 |
| QAE++ fidelity only [trusted set only] | 0.636 | 0.737 | 0.815 | 0.850 | 0.861 | 0.863 |
| QSentry-ICA (best d,K) | 0.542 | 0.576 | 0.718 | 0.767 | 0.768 | 0.789 |
| QSentry-PCA (best d,K) | 0.503 | 0.562 | 0.643 | 0.601 | 0.625 | 0.766 |
| Spectral signature | 0.501 | 0.494 | 0.468 | 0.439 | 0.417 | 0.412 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.17 / 0.29 | 0.45 / 0.61 | 0.77 / 0.83 | 0.99 / 0.91 | 0.98 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.12 | 0.25 / 0.42 | 0.44 / 0.63 | 0.62 / 0.77 | 0.74 / 0.82 | 0.78 / 0.84 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.18 | 0.22 / 0.34 | 0.49 / 0.66 | 0.84 / 0.87 | 0.99 / 0.93 | 0.86 / 0.87 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.18 | 0.07 / 0.13 | 0.12 / 0.30 | 0.36 / 0.49 | 0.72 / 0.79 | 0.89 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.13 | 0.08 / 0.20 | 0.16 / 0.22 | 0.33 / 0.41 | 0.38 / 0.61 | 0.48 / 0.67 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.11 | 0.05 / 0.13 | 0.08 / 0.11 | 0.16 / 0.52 | 0.35 / 0.67 | 0.48 / 0.71 |
| QAE++ fidelity only [as designed: clean training set] | 0.14 / 0.22 | 0.21 / 0.38 | 0.29 / 0.51 | 0.34 / 0.57 | 0.36 / 0.58 | 0.36 / 0.60 |
| QAE++ full score [poisoned training set] | 0.07 / 0.14 | 0.08 / 0.08 | 0.08 / 0.16 | 0.16 / 0.31 | 0.34 / 0.72 | 0.48 / 0.74 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.06 | 0.20 / 0.25 | 0.28 / 0.48 | 0.34 / 0.52 | 0.35 / 0.57 | 0.36 / 0.58 |
| QAE++ full score [trusted set only] | 0.06 / 0.23 | 0.06 / 0.09 | 0.09 / 0.17 | 0.18 / 0.37 | 0.33 / 0.37 | 0.44 / 0.63 |
| QAE++ fidelity only [trusted set only] | 0.15 / 0.16 | 0.24 / 0.28 | 0.33 / 0.47 | 0.38 / 0.51 | 0.39 / 0.53 | 0.40 / 0.52 |
| QSentry-ICA (best d,K) | 0.07 / 0.40 | 0.09 / 0.43 | 0.18 / 0.54 | 0.14 / 0.59 | 0.14 / 0.59 | 0.18 / 0.60 |
| QSentry-PCA (best d,K) | 0.05 / 0.38 | 0.06 / 0.43 | 0.06 / 0.49 | 0.13 / 0.39 | 0.13 / 0.40 | 0.15 / 0.52 |
| Spectral signature | 0.05 / 0.35 | 0.05 / 0.34 | 0.04 / 0.33 | 0.03 / 0.30 | 0.02 / 0.28 | 0.03 / 0.27 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.539 ± 0.053 | 0.668 ± 0.044 | 0.841 ± 0.058 | 0.951 ± 0.029 | 0.996 ± 0.002 | 0.992 ± 0.004 |
| Shadow, input state, Z only + IF  [ablation] | 0.531 ± 0.071 | 0.710 ± 0.066 | 0.840 ± 0.088 | 0.922 ± 0.031 | 0.950 ± 0.030 | 0.958 ± 0.017 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.536 ± 0.132 | 0.709 ± 0.075 | 0.860 ± 0.051 | 0.958 ± 0.018 | 0.995 ± 0.001 | 0.971 ± 0.015 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.564 ± 0.074 | 0.475 ± 0.039 | 0.611 ± 0.107 | 0.799 ± 0.071 | 0.932 ± 0.050 | 0.972 ± 0.017 |
| Readout (Z, model output) + IF  [reference-set control] | 0.542 ± 0.048 | 0.572 ± 0.057 | 0.682 ± 0.025 | 0.834 ± 0.016 | 0.866 ± 0.045 | 0.909 ± 0.027 |
| QAE++ full score [as designed: clean training set] | 0.639 ± 0.034 | 0.631 ± 0.040 | 0.697 ± 0.016 | 0.825 ± 0.044 | 0.884 ± 0.028 | 0.903 ± 0.029 |
| QAE++ fidelity only [as designed: clean training set] | 0.615 ± 0.037 | 0.703 ± 0.030 | 0.801 ± 0.016 | 0.844 ± 0.027 | 0.850 ± 0.027 | 0.852 ± 0.031 |
| QAE++ full score [poisoned training set] | 0.631 ± 0.054 | 0.638 ± 0.036 | 0.678 ± 0.053 | 0.820 ± 0.053 | 0.897 ± 0.021 | 0.926 ± 0.019 |
| QAE++ fidelity only [poisoned training set] | 0.610 ± 0.042 | 0.683 ± 0.028 | 0.773 ± 0.015 | 0.813 ± 0.038 | 0.825 ± 0.034 | 0.828 ± 0.036 |
| QAE++ full score [trusted set only] | 0.607 ± 0.057 | 0.647 ± 0.106 | 0.707 ± 0.078 | 0.805 ± 0.046 | 0.861 ± 0.024 | 0.877 ± 0.050 |
| QAE++ fidelity only [trusted set only] | 0.631 ± 0.053 | 0.713 ± 0.060 | 0.800 ± 0.063 | 0.844 ± 0.042 | 0.857 ± 0.034 | 0.855 ± 0.039 |
| QSentry-ICA (best d,K) | 0.578 ± 0.043 | 0.585 ± 0.082 | 0.634 ± 0.023 | 0.667 ± 0.075 | 0.725 ± 0.049 | 0.709 ± 0.034 |
| QSentry-PCA (best d,K) | 0.545 ± 0.027 | 0.594 ± 0.031 | 0.564 ± 0.067 | 0.636 ± 0.057 | 0.621 ± 0.039 | 0.625 ± 0.047 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.990.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | -7.77 | +0.000 | -0.076 |
| <Y3> | +5.34 | +0.000 | +0.082 |
| <Z3X4> | +5.30 | -0.001 | +0.115 |
| <Y7> | +4.59 | +0.000 | +0.109 |
| <X6Y7> | +3.15 | +0.000 | +0.079 |
| <Y2Z3> | -3.05 | +0.000 | -0.039 |
| <X2Y3> | +3.03 | +0.000 | +0.059 |
| <Y5X6> | +2.98 | +0.000 | +0.048 |
| <X3Y4> | +2.79 | +0.000 | +0.033 |
| <Z2Y3> | +2.70 | +0.000 | +0.043 |
| <Y1Z2> | +2.57 | +0.000 | +0.074 |
| <Y6Z7> | +2.48 | +0.000 | +0.034 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

