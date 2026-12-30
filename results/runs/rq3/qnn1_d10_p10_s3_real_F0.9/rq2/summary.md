# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.888, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.957, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.551 | 0.650 | 0.772 | 0.888 | 0.946 | 0.986 |
| Shadow, input state, Z only + IF  [ablation] | 0.557 | 0.679 | 0.808 | 0.894 | 0.937 | 0.954 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.563 | 0.651 | 0.812 | 0.898 | 0.928 | 0.960 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 | 0.535 | 0.635 | 0.800 | 0.939 | 0.975 |
| Readout (Z, model output) + IF  [reference-set control] | 0.536 | 0.612 | 0.760 | 0.899 | 0.942 | 0.957 |
| QAE++ full score [as designed: clean training set] | 0.567 | 0.606 | 0.660 | 0.743 | 0.827 | 0.854 |
| QAE++ fidelity only [as designed: clean training set] | 0.574 | 0.647 | 0.698 | 0.721 | 0.735 | 0.737 |
| QAE++ full score [poisoned training set] | 0.571 | 0.600 | 0.647 | 0.746 | 0.832 | 0.874 |
| QAE++ fidelity only [poisoned training set] | 0.579 | 0.624 | 0.646 | 0.665 | 0.668 | 0.669 |
| QAE++ full score [trusted set only] | 0.599 | 0.654 | 0.719 | 0.815 | 0.877 | 0.897 |
| QAE++ fidelity only [trusted set only] | 0.603 | 0.699 | 0.760 | 0.801 | 0.815 | 0.820 |
| QSentry-ICA (best d,K) | 0.619 | 0.728 | 0.878 | 0.938 | 0.965 | 0.973 |
| QSentry-PCA (best d,K) | 0.579 | 0.663 | 0.859 | 0.921 | 0.943 | 0.952 |
| Spectral signature | 0.518 | 0.561 | 0.648 | 0.684 | 0.686 | 0.692 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.15 | 0.16 / 0.31 | 0.31 / 0.43 | 0.52 / 0.69 | 0.69 / 0.80 | 0.93 / 0.91 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.08 | 0.21 / 0.39 | 0.34 / 0.49 | 0.52 / 0.69 | 0.62 / 0.76 | 0.71 / 0.82 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.09 | 0.18 / 0.23 | 0.37 / 0.55 | 0.56 / 0.68 | 0.66 / 0.77 | 0.78 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.10 | 0.06 / 0.09 | 0.14 / 0.22 | 0.34 / 0.45 | 0.68 / 0.80 | 0.86 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.14 | 0.12 / 0.18 | 0.30 / 0.47 | 0.61 / 0.64 | 0.75 / 0.81 | 0.80 / 0.84 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.10 | 0.06 / 0.16 | 0.08 / 0.16 | 0.11 / 0.19 | 0.25 / 0.29 | 0.34 / 0.51 |
| QAE++ fidelity only [as designed: clean training set] | 0.11 / 0.21 | 0.16 / 0.21 | 0.23 / 0.37 | 0.26 / 0.42 | 0.27 / 0.44 | 0.27 / 0.48 |
| QAE++ full score [poisoned training set] | 0.06 / 0.08 | 0.06 / 0.10 | 0.09 / 0.21 | 0.15 / 0.34 | 0.33 / 0.59 | 0.48 / 0.73 |
| QAE++ fidelity only [poisoned training set] | 0.10 / 0.11 | 0.16 / 0.26 | 0.23 / 0.39 | 0.26 / 0.46 | 0.28 / 0.45 | 0.29 / 0.46 |
| QAE++ full score [trusted set only] | 0.07 / 0.08 | 0.07 / 0.17 | 0.09 / 0.14 | 0.19 / 0.38 | 0.34 / 0.60 | 0.48 / 0.71 |
| QAE++ fidelity only [trusted set only] | 0.13 / 0.23 | 0.20 / 0.26 | 0.29 / 0.47 | 0.31 / 0.55 | 0.33 / 0.54 | 0.34 / 0.54 |
| QSentry-ICA (best d,K) | 0.10 / 0.46 | 0.22 / 0.53 | 0.51 / 0.69 | 0.71 / 0.80 | 0.83 / 0.85 | 0.87 / 0.88 |
| QSentry-PCA (best d,K) | 0.09 / 0.43 | 0.16 / 0.49 | 0.47 / 0.67 | 0.64 / 0.75 | 0.71 / 0.77 | 0.72 / 0.77 |
| Spectral signature | 0.06 / 0.37 | 0.12 / 0.41 | 0.25 / 0.47 | 0.37 / 0.49 | 0.41 / 0.49 | 0.41 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.527 ± 0.069 | 0.676 ± 0.067 | 0.763 ± 0.075 | 0.903 ± 0.036 | 0.945 ± 0.022 | 0.990 ± 0.005 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 ± 0.054 | 0.687 ± 0.037 | 0.835 ± 0.051 | 0.908 ± 0.030 | 0.939 ± 0.021 | 0.958 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.552 ± 0.022 | 0.677 ± 0.056 | 0.804 ± 0.052 | 0.897 ± 0.030 | 0.931 ± 0.020 | 0.968 ± 0.014 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.461 ± 0.069 | 0.523 ± 0.036 | 0.639 ± 0.079 | 0.813 ± 0.059 | 0.948 ± 0.014 | 0.979 ± 0.005 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 ± 0.024 | 0.600 ± 0.048 | 0.767 ± 0.036 | 0.914 ± 0.034 | 0.949 ± 0.024 | 0.966 ± 0.012 |
| QAE++ full score [as designed: clean training set] | 0.558 ± 0.069 | 0.577 ± 0.076 | 0.659 ± 0.048 | 0.712 ± 0.030 | 0.792 ± 0.053 | 0.835 ± 0.022 |
| QAE++ fidelity only [as designed: clean training set] | 0.571 ± 0.043 | 0.624 ± 0.041 | 0.675 ± 0.037 | 0.698 ± 0.046 | 0.712 ± 0.033 | 0.714 ± 0.041 |
| QAE++ full score [poisoned training set] | 0.546 ± 0.049 | 0.596 ± 0.060 | 0.650 ± 0.109 | 0.742 ± 0.071 | 0.826 ± 0.038 | 0.883 ± 0.046 |
| QAE++ fidelity only [poisoned training set] | 0.553 ± 0.042 | 0.600 ± 0.057 | 0.644 ± 0.077 | 0.648 ± 0.070 | 0.649 ± 0.073 | 0.653 ± 0.076 |
| QAE++ full score [trusted set only] | 0.601 ± 0.034 | 0.619 ± 0.067 | 0.702 ± 0.064 | 0.789 ± 0.035 | 0.859 ± 0.033 | 0.880 ± 0.038 |
| QAE++ fidelity only [trusted set only] | 0.610 ± 0.037 | 0.677 ± 0.023 | 0.741 ± 0.050 | 0.790 ± 0.025 | 0.805 ± 0.029 | 0.803 ± 0.026 |
| QSentry-ICA (best d,K) | 0.580 ± 0.053 | 0.694 ± 0.068 | 0.836 ± 0.059 | 0.924 ± 0.069 | 0.973 ± 0.023 | 0.978 ± 0.018 |
| QSentry-PCA (best d,K) | 0.587 ± 0.057 | 0.622 ± 0.081 | 0.688 ± 0.116 | 0.896 ± 0.021 | 0.940 ± 0.051 | 0.930 ± 0.129 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3> | -1.96 | +0.012 | -0.119 |
| <Z4X5> | -1.89 | -0.031 | -0.175 |
| <Z5Z6> | +1.62 | -0.216 | +0.304 |
| <Y5Y6> | -1.17 | +0.170 | +0.007 |
| <Z5> | +1.11 | -0.079 | +0.134 |
| <X0Z1> | +1.08 | -0.106 | +0.062 |
| <Z7X0> | +1.05 | +0.001 | +0.076 |
| <Y2Y3> | -1.02 | +0.131 | +0.045 |
| <X5Z6> | +1.02 | +0.029 | +0.113 |
| <X1Z2> | -1.02 | +0.051 | -0.043 |
| <X1> | +1.00 | +0.160 | +0.294 |
| <Z4Z5> | -0.97 | -0.669 | -0.855 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

