# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.518, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.743, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.806, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.558 | 0.656 | 0.800 | 0.911 | 0.960 | 0.979 |
| Shadow, input state, Z only + IF  [ablation] | 0.547 | 0.678 | 0.796 | 0.905 | 0.912 | 0.924 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.574 | 0.689 | 0.836 | 0.916 | 0.934 | 0.950 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.481 | 0.518 | 0.611 | 0.746 | 0.902 | 0.954 |
| Readout (Z, model output) + IF  [reference-set control] | 0.509 | 0.552 | 0.643 | 0.771 | 0.835 | 0.867 |
| QAE++ full score [as designed: clean training set] | 0.612 | 0.663 | 0.715 | 0.815 | 0.879 | 0.914 |
| QAE++ fidelity only [as designed: clean training set] | 0.635 | 0.711 | 0.755 | 0.778 | 0.779 | 0.782 |
| QAE++ full score [poisoned training set] | 0.600 | 0.638 | 0.690 | 0.797 | 0.846 | 0.872 |
| QAE++ fidelity only [poisoned training set] | 0.613 | 0.680 | 0.719 | 0.738 | 0.743 | 0.745 |
| QAE++ full score [trusted set only] | 0.594 | 0.640 | 0.703 | 0.819 | 0.875 | 0.905 |
| QAE++ fidelity only [trusted set only] | 0.601 | 0.701 | 0.772 | 0.817 | 0.826 | 0.830 |
| QSentry-ICA (best d,K) | 0.495 | 0.613 | 0.732 | 0.809 | 0.846 | 0.862 |
| QSentry-PCA (best d,K) | 0.541 | 0.644 | 0.720 | 0.793 | 0.811 | 0.798 |
| Spectral signature | 0.515 | 0.524 | 0.543 | 0.587 | 0.604 | 0.613 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.13 / 0.31 | 0.36 / 0.58 | 0.60 / 0.70 | 0.79 / 0.83 | 0.89 / 0.86 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.10 | 0.18 / 0.42 | 0.35 / 0.50 | 0.59 / 0.74 | 0.54 / 0.74 | 0.58 / 0.72 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.13 | 0.18 / 0.30 | 0.40 / 0.55 | 0.60 / 0.62 | 0.66 / 0.76 | 0.70 / 0.80 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.04 | 0.06 / 0.09 | 0.09 / 0.25 | 0.23 / 0.30 | 0.51 / 0.68 | 0.71 / 0.83 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.08 | 0.07 / 0.14 | 0.13 / 0.16 | 0.28 / 0.41 | 0.40 / 0.59 | 0.48 / 0.65 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.13 | 0.08 / 0.16 | 0.11 / 0.22 | 0.22 / 0.44 | 0.38 / 0.68 | 0.55 / 0.76 |
| QAE++ fidelity only [as designed: clean training set] | 0.15 / 0.18 | 0.23 / 0.32 | 0.28 / 0.36 | 0.33 / 0.51 | 0.33 / 0.53 | 0.34 / 0.55 |
| QAE++ full score [poisoned training set] | 0.08 / 0.15 | 0.07 / 0.20 | 0.09 / 0.16 | 0.16 / 0.26 | 0.29 / 0.59 | 0.36 / 0.66 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.16 | 0.18 / 0.36 | 0.22 / 0.34 | 0.26 / 0.47 | 0.28 / 0.48 | 0.29 / 0.50 |
| QAE++ full score [trusted set only] | 0.06 / 0.13 | 0.07 / 0.13 | 0.09 / 0.21 | 0.19 / 0.33 | 0.33 / 0.55 | 0.45 / 0.63 |
| QAE++ fidelity only [trusted set only] | 0.16 / 0.25 | 0.23 / 0.39 | 0.32 / 0.52 | 0.38 / 0.57 | 0.40 / 0.61 | 0.41 / 0.61 |
| QSentry-ICA (best d,K) | 0.04 / 0.37 | 0.10 / 0.46 | 0.34 / 0.55 | 0.52 / 0.66 | 0.62 / 0.71 | 0.66 / 0.73 |
| QSentry-PCA (best d,K) | 0.07 / 0.40 | 0.16 / 0.45 | 0.30 / 0.53 | 0.48 / 0.63 | 0.53 / 0.65 | 0.54 / 0.66 |
| Spectral signature | 0.05 / 0.37 | 0.06 / 0.37 | 0.06 / 0.39 | 0.09 / 0.43 | 0.08 / 0.45 | 0.08 / 0.46 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.569 ± 0.061 | 0.715 ± 0.049 | 0.836 ± 0.052 | 0.926 ± 0.040 | 0.978 ± 0.008 | 0.980 ± 0.008 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 ± 0.080 | 0.724 ± 0.041 | 0.833 ± 0.035 | 0.927 ± 0.046 | 0.922 ± 0.035 | 0.927 ± 0.031 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.556 ± 0.053 | 0.762 ± 0.047 | 0.853 ± 0.030 | 0.919 ± 0.018 | 0.937 ± 0.030 | 0.957 ± 0.021 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.536 ± 0.083 | 0.484 ± 0.057 | 0.591 ± 0.054 | 0.744 ± 0.070 | 0.920 ± 0.026 | 0.968 ± 0.014 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 ± 0.058 | 0.531 ± 0.059 | 0.691 ± 0.036 | 0.779 ± 0.052 | 0.826 ± 0.041 | 0.865 ± 0.040 |
| QAE++ full score [as designed: clean training set] | 0.583 ± 0.044 | 0.662 ± 0.029 | 0.700 ± 0.053 | 0.809 ± 0.024 | 0.883 ± 0.037 | 0.914 ± 0.023 |
| QAE++ fidelity only [as designed: clean training set] | 0.621 ± 0.034 | 0.715 ± 0.034 | 0.737 ± 0.045 | 0.760 ± 0.050 | 0.762 ± 0.061 | 0.765 ± 0.060 |
| QAE++ full score [poisoned training set] | 0.612 ± 0.036 | 0.652 ± 0.055 | 0.687 ± 0.046 | 0.829 ± 0.046 | 0.866 ± 0.048 | 0.889 ± 0.034 |
| QAE++ fidelity only [poisoned training set] | 0.611 ± 0.037 | 0.695 ± 0.049 | 0.723 ± 0.061 | 0.742 ± 0.077 | 0.733 ± 0.079 | 0.738 ± 0.079 |
| QAE++ full score [trusted set only] | 0.620 ± 0.045 | 0.621 ± 0.067 | 0.725 ± 0.053 | 0.845 ± 0.038 | 0.904 ± 0.025 | 0.931 ± 0.025 |
| QAE++ fidelity only [trusted set only] | 0.609 ± 0.036 | 0.681 ± 0.042 | 0.771 ± 0.058 | 0.807 ± 0.076 | 0.812 ± 0.071 | 0.813 ± 0.070 |
| QSentry-ICA (best d,K) | 0.595 ± 0.064 | 0.565 ± 0.053 | 0.645 ± 0.070 | 0.697 ± 0.029 | 0.720 ± 0.015 | 0.738 ± 0.043 |
| QSentry-PCA (best d,K) | 0.558 ± 0.082 | 0.549 ± 0.078 | 0.651 ± 0.046 | 0.686 ± 0.071 | 0.678 ± 0.101 | 0.685 ± 0.060 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3X4> | -2.55 | +0.222 | -0.121 |
| <X4> | -2.29 | +0.224 | -0.092 |
| <Z5Z6> | +1.69 | -0.216 | +0.330 |
| <Z0X1> | +1.46 | -0.053 | +0.096 |
| <Z2X3> | -1.37 | +0.075 | -0.125 |
| <X5X6> | -1.33 | +0.173 | +0.006 |
| <Z2> | -1.33 | +0.079 | -0.117 |
| <Z4X5> | +1.25 | -0.031 | +0.047 |
| <Z5> | +1.14 | -0.079 | +0.132 |
| <X5> | -1.09 | +0.099 | -0.004 |
| <Z4Z5> | -1.00 | -0.669 | -0.858 |
| <X2Z3> | -1.00 | +0.009 | -0.058 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

