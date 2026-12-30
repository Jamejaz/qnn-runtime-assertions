# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.886, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.922, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.550 | 0.657 | 0.831 | 0.965 | 0.998 | 0.994 |
| Shadow, input state, Z only + IF  [ablation] | 0.563 | 0.671 | 0.806 | 0.881 | 0.908 | 0.925 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.568 | 0.690 | 0.862 | 0.972 | 0.999 | 0.923 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.493 | 0.518 | 0.605 | 0.751 | 0.900 | 0.961 |
| Readout (Z, model output) + IF  [reference-set control] | 0.531 | 0.589 | 0.709 | 0.839 | 0.889 | 0.909 |
| QAE++ full score [as designed: clean training set] | 0.564 | 0.590 | 0.645 | 0.714 | 0.766 | 0.785 |
| QAE++ fidelity only [as designed: clean training set] | 0.574 | 0.648 | 0.709 | 0.735 | 0.744 | 0.748 |
| QAE++ full score [poisoned training set] | 0.552 | 0.580 | 0.632 | 0.706 | 0.754 | 0.769 |
| QAE++ fidelity only [poisoned training set] | 0.568 | 0.631 | 0.700 | 0.738 | 0.753 | 0.756 |
| QAE++ full score [trusted set only] | 0.623 | 0.673 | 0.729 | 0.801 | 0.849 | 0.866 |
| QAE++ fidelity only [trusted set only] | 0.648 | 0.757 | 0.850 | 0.879 | 0.890 | 0.893 |
| QSentry-ICA (best d,K) | 0.586 | 0.624 | 0.776 | 0.781 | 0.781 | 0.774 |
| QSentry-PCA (best d,K) | 0.521 | 0.649 | 0.772 | 0.825 | 0.862 | 0.876 |
| Spectral signature | 0.505 | 0.543 | 0.645 | 0.702 | 0.723 | 0.732 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.19 / 0.31 | 0.43 / 0.60 | 0.80 / 0.84 | 1.00 / 0.91 | 0.98 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.10 | 0.22 / 0.38 | 0.35 / 0.55 | 0.47 / 0.67 | 0.56 / 0.72 | 0.59 / 0.78 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.18 | 0.21 / 0.33 | 0.46 / 0.64 | 0.86 / 0.87 | 1.00 / 0.93 | 0.60 / 0.74 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.12 | 0.06 / 0.15 | 0.10 / 0.19 | 0.29 / 0.40 | 0.57 / 0.74 | 0.75 / 0.83 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.11 | 0.09 / 0.28 | 0.21 / 0.27 | 0.47 / 0.63 | 0.57 / 0.67 | 0.62 / 0.74 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.09 | 0.05 / 0.11 | 0.07 / 0.16 | 0.12 / 0.25 | 0.18 / 0.38 | 0.23 / 0.32 |
| QAE++ fidelity only [as designed: clean training set] | 0.12 / 0.19 | 0.17 / 0.32 | 0.25 / 0.44 | 0.25 / 0.47 | 0.28 / 0.50 | 0.28 / 0.51 |
| QAE++ full score [poisoned training set] | 0.05 / 0.14 | 0.06 / 0.04 | 0.05 / 0.06 | 0.11 / 0.27 | 0.16 / 0.39 | 0.18 / 0.46 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.09 | 0.11 / 0.20 | 0.13 / 0.26 | 0.15 / 0.27 | 0.15 / 0.28 | 0.16 / 0.31 |
| QAE++ full score [trusted set only] | 0.06 / 0.16 | 0.07 / 0.15 | 0.07 / 0.10 | 0.10 / 0.41 | 0.13 / 0.44 | 0.19 / 0.52 |
| QAE++ fidelity only [trusted set only] | 0.16 / 0.18 | 0.26 / 0.30 | 0.37 / 0.50 | 0.43 / 0.53 | 0.42 / 0.56 | 0.43 / 0.55 |
| QSentry-ICA (best d,K) | 0.09 / 0.43 | 0.12 / 0.46 | 0.37 / 0.58 | 0.34 / 0.61 | 0.29 / 0.62 | 0.27 / 0.61 |
| QSentry-PCA (best d,K) | 0.06 / 0.38 | 0.14 / 0.48 | 0.35 / 0.59 | 0.51 / 0.66 | 0.59 / 0.72 | 0.63 / 0.73 |
| Spectral signature | 0.05 / 0.36 | 0.08 / 0.39 | 0.20 / 0.47 | 0.33 / 0.51 | 0.39 / 0.52 | 0.41 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.540 ± 0.034 | 0.657 ± 0.054 | 0.838 ± 0.042 | 0.954 ± 0.033 | 0.995 ± 0.003 | 0.993 ± 0.004 |
| Shadow, input state, Z only + IF  [ablation] | 0.551 ± 0.023 | 0.632 ± 0.036 | 0.761 ± 0.053 | 0.841 ± 0.047 | 0.872 ± 0.043 | 0.897 ± 0.034 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.586 ± 0.038 | 0.675 ± 0.061 | 0.833 ± 0.052 | 0.963 ± 0.015 | 0.998 ± 0.002 | 0.891 ± 0.026 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.548 ± 0.052 | 0.526 ± 0.046 | 0.581 ± 0.036 | 0.691 ± 0.056 | 0.855 ± 0.055 | 0.946 ± 0.013 |
| Readout (Z, model output) + IF  [reference-set control] | 0.564 ± 0.046 | 0.531 ± 0.019 | 0.665 ± 0.056 | 0.807 ± 0.037 | 0.870 ± 0.018 | 0.893 ± 0.016 |
| QAE++ full score [as designed: clean training set] | 0.546 ± 0.047 | 0.624 ± 0.060 | 0.639 ± 0.047 | 0.749 ± 0.050 | 0.802 ± 0.063 | 0.831 ± 0.045 |
| QAE++ fidelity only [as designed: clean training set] | 0.574 ± 0.035 | 0.654 ± 0.067 | 0.728 ± 0.061 | 0.780 ± 0.071 | 0.775 ± 0.059 | 0.780 ± 0.061 |
| QAE++ full score [poisoned training set] | 0.527 ± 0.077 | 0.569 ± 0.079 | 0.597 ± 0.053 | 0.730 ± 0.037 | 0.751 ± 0.045 | 0.774 ± 0.052 |
| QAE++ fidelity only [poisoned training set] | 0.562 ± 0.058 | 0.615 ± 0.078 | 0.678 ± 0.088 | 0.727 ± 0.041 | 0.726 ± 0.046 | 0.731 ± 0.049 |
| QAE++ full score [trusted set only] | 0.633 ± 0.052 | 0.679 ± 0.036 | 0.694 ± 0.083 | 0.799 ± 0.019 | 0.831 ± 0.023 | 0.865 ± 0.023 |
| QAE++ fidelity only [trusted set only] | 0.633 ± 0.038 | 0.738 ± 0.073 | 0.836 ± 0.067 | 0.865 ± 0.027 | 0.879 ± 0.028 | 0.878 ± 0.031 |
| QSentry-ICA (best d,K) | 0.548 ± 0.034 | 0.618 ± 0.039 | 0.686 ± 0.060 | 0.784 ± 0.075 | 0.759 ± 0.048 | 0.723 ± 0.085 |
| QSentry-PCA (best d,K) | 0.583 ± 0.065 | 0.602 ± 0.061 | 0.669 ± 0.082 | 0.749 ± 0.059 | 0.763 ± 0.058 | 0.725 ± 0.074 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | +9.40 | +0.000 | +0.134 |
| <Y3> | -4.97 | +0.000 | -0.093 |
| <Z3X4> | -4.85 | -0.001 | -0.098 |
| <Y5Z6> | +4.72 | +0.000 | +0.060 |
| <X3Y4> | +4.53 | +0.000 | +0.073 |
| <Y4> | +4.12 | +0.000 | +0.064 |
| <Y2> | -3.82 | +0.000 | -0.073 |
| <Z0Y1> | +3.56 | +0.000 | +0.056 |
| <Y1Z2> | +3.35 | +0.000 | +0.048 |
| <Y7> | -3.33 | +0.000 | -0.064 |
| <Y2X3> | -3.17 | +0.000 | -0.066 |
| <Y4Z5> | +3.00 | +0.000 | +0.076 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

