# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.711, "acc_original": 0.97}, "6": {"acc_reconstruction": 0.853, "acc_original": 0.97}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.97}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.551 | 0.653 | 0.812 | 0.912 | 0.959 | 0.993 |
| Shadow, input state, Z only + IF  [ablation] | 0.567 | 0.704 | 0.867 | 0.929 | 0.957 | 0.969 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.585 | 0.678 | 0.827 | 0.937 | 0.951 | 0.976 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 | 0.533 | 0.637 | 0.777 | 0.888 | 0.973 |
| Readout (Z, model output) + IF  [reference-set control] | 0.526 | 0.576 | 0.720 | 0.855 | 0.898 | 0.923 |
| QAE++ full score [as designed: clean training set] | 0.544 | 0.582 | 0.651 | 0.756 | 0.822 | 0.846 |
| QAE++ fidelity only [as designed: clean training set] | 0.557 | 0.612 | 0.662 | 0.699 | 0.708 | 0.711 |
| QAE++ full score [poisoned training set] | 0.544 | 0.576 | 0.653 | 0.749 | 0.816 | 0.842 |
| QAE++ fidelity only [poisoned training set] | 0.556 | 0.611 | 0.661 | 0.695 | 0.705 | 0.709 |
| QAE++ full score [trusted set only] | 0.635 | 0.678 | 0.744 | 0.852 | 0.905 | 0.925 |
| QAE++ fidelity only [trusted set only] | 0.650 | 0.767 | 0.844 | 0.881 | 0.887 | 0.892 |
| QSentry-ICA (best d,K) | 0.584 | 0.651 | 0.798 | 0.850 | 0.877 | 0.883 |
| QSentry-PCA (best d,K) | 0.505 | 0.693 | 0.808 | 0.856 | 0.878 | 0.885 |
| Spectral signature | 0.500 | 0.522 | 0.552 | 0.561 | 0.572 | 0.575 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.10 | 0.17 / 0.34 | 0.37 / 0.55 | 0.59 / 0.74 | 0.78 / 0.82 | 0.98 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.13 | 0.24 / 0.39 | 0.49 / 0.61 | 0.67 / 0.78 | 0.76 / 0.83 | 0.84 / 0.84 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.12 / 0.20 | 0.21 / 0.33 | 0.41 / 0.59 | 0.71 / 0.79 | 0.70 / 0.81 | 0.86 / 0.87 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.15 | 0.07 / 0.12 | 0.13 / 0.23 | 0.28 / 0.35 | 0.48 / 0.69 | 0.83 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.16 | 0.10 / 0.19 | 0.23 / 0.25 | 0.47 / 0.62 | 0.56 / 0.67 | 0.68 / 0.77 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.15 | 0.06 / 0.10 | 0.08 / 0.12 | 0.18 / 0.36 | 0.29 / 0.62 | 0.38 / 0.59 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.08 | 0.11 / 0.16 | 0.11 / 0.20 | 0.11 / 0.16 | 0.12 / 0.17 | 0.12 / 0.18 |
| QAE++ full score [poisoned training set] | 0.06 / 0.09 | 0.06 / 0.14 | 0.09 / 0.15 | 0.15 / 0.26 | 0.30 / 0.52 | 0.40 / 0.46 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.08 | 0.11 / 0.16 | 0.12 / 0.20 | 0.13 / 0.18 | 0.14 / 0.16 | 0.13 / 0.20 |
| QAE++ full score [trusted set only] | 0.07 / 0.19 | 0.07 / 0.16 | 0.10 / 0.26 | 0.23 / 0.39 | 0.44 / 0.71 | 0.58 / 0.69 |
| QAE++ fidelity only [trusted set only] | 0.20 / 0.34 | 0.33 / 0.44 | 0.41 / 0.53 | 0.46 / 0.57 | 0.45 / 0.61 | 0.46 / 0.58 |
| QSentry-ICA (best d,K) | 0.09 / 0.44 | 0.17 / 0.47 | 0.23 / 0.63 | 0.31 / 0.68 | 0.41 / 0.71 | 0.56 / 0.72 |
| QSentry-PCA (best d,K) | 0.05 / 0.32 | 0.15 / 0.52 | 0.28 / 0.63 | 0.33 / 0.68 | 0.40 / 0.71 | 0.43 / 0.71 |
| Spectral signature | 0.06 / 0.35 | 0.07 / 0.37 | 0.09 / 0.39 | 0.11 / 0.40 | 0.12 / 0.40 | 0.12 / 0.40 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.531 ± 0.080 | 0.692 ± 0.041 | 0.836 ± 0.058 | 0.915 ± 0.030 | 0.951 ± 0.010 | 0.994 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.540 ± 0.071 | 0.669 ± 0.053 | 0.857 ± 0.020 | 0.927 ± 0.019 | 0.953 ± 0.011 | 0.957 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.599 ± 0.051 | 0.691 ± 0.049 | 0.824 ± 0.050 | 0.931 ± 0.016 | 0.943 ± 0.016 | 0.971 ± 0.005 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 ± 0.100 | 0.490 ± 0.035 | 0.641 ± 0.063 | 0.807 ± 0.033 | 0.901 ± 0.019 | 0.981 ± 0.010 |
| Readout (Z, model output) + IF  [reference-set control] | 0.568 ± 0.066 | 0.571 ± 0.123 | 0.746 ± 0.054 | 0.849 ± 0.029 | 0.909 ± 0.018 | 0.928 ± 0.011 |
| QAE++ full score [as designed: clean training set] | 0.542 ± 0.010 | 0.551 ± 0.046 | 0.637 ± 0.061 | 0.793 ± 0.031 | 0.843 ± 0.048 | 0.869 ± 0.060 |
| QAE++ fidelity only [as designed: clean training set] | 0.574 ± 0.021 | 0.602 ± 0.039 | 0.650 ± 0.067 | 0.695 ± 0.015 | 0.697 ± 0.045 | 0.709 ± 0.041 |
| QAE++ full score [poisoned training set] | 0.534 ± 0.029 | 0.589 ± 0.065 | 0.608 ± 0.042 | 0.780 ± 0.043 | 0.850 ± 0.058 | 0.866 ± 0.070 |
| QAE++ fidelity only [poisoned training set] | 0.578 ± 0.031 | 0.612 ± 0.046 | 0.652 ± 0.066 | 0.707 ± 0.030 | 0.709 ± 0.041 | 0.712 ± 0.043 |
| QAE++ full score [trusted set only] | 0.586 ± 0.040 | 0.652 ± 0.035 | 0.753 ± 0.051 | 0.869 ± 0.012 | 0.922 ± 0.028 | 0.938 ± 0.031 |
| QAE++ fidelity only [trusted set only] | 0.673 ± 0.047 | 0.753 ± 0.044 | 0.828 ± 0.029 | 0.875 ± 0.033 | 0.895 ± 0.033 | 0.896 ± 0.030 |
| QSentry-ICA (best d,K) | 0.595 ± 0.068 | 0.593 ± 0.052 | 0.712 ± 0.088 | 0.787 ± 0.047 | 0.836 ± 0.076 | 0.834 ± 0.029 |
| QSentry-PCA (best d,K) | 0.565 ± 0.082 | 0.656 ± 0.020 | 0.717 ± 0.166 | 0.827 ± 0.023 | 0.849 ± 0.040 | 0.838 ± 0.031 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3> | -2.56 | +0.012 | -0.170 |
| <X2Z3> | -2.08 | +0.009 | -0.103 |
| <Z3X4> | -1.83 | -0.001 | -0.044 |
| <Z5Z6> | +1.78 | -0.216 | +0.325 |
| <Z5> | +1.58 | -0.079 | +0.203 |
| <Z3Z4> | +1.39 | +0.016 | +0.116 |
| <X6Z7> | -1.36 | +0.003 | -0.101 |
| <Z4> | -1.36 | -0.040 | -0.219 |
| <Z4X5> | -1.31 | -0.031 | -0.102 |
| <Y3Y4> | -1.25 | +0.022 | -0.024 |
| <X4Z5> | +1.25 | -0.096 | +0.032 |
| <X0Z1> | +1.24 | -0.106 | +0.095 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

