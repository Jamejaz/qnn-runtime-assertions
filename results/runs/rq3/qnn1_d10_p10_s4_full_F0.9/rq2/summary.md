# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.774, "acc_original": 0.977}, "6": {"acc_reconstruction": 0.879, "acc_original": 0.977}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.977}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.565 | 0.647 | 0.822 | 0.937 | 0.994 | 0.988 |
| Shadow, input state, Z only + IF  [ablation] | 0.562 | 0.689 | 0.849 | 0.913 | 0.945 | 0.953 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.584 | 0.663 | 0.811 | 0.941 | 0.978 | 0.960 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.497 | 0.508 | 0.576 | 0.746 | 0.883 | 0.953 |
| Readout (Z, model output) + IF  [reference-set control] | 0.515 | 0.570 | 0.693 | 0.814 | 0.871 | 0.891 |
| QAE++ full score [as designed: clean training set] | 0.546 | 0.580 | 0.655 | 0.753 | 0.797 | 0.808 |
| QAE++ fidelity only [as designed: clean training set] | 0.541 | 0.588 | 0.631 | 0.652 | 0.667 | 0.671 |
| QAE++ full score [poisoned training set] | 0.544 | 0.578 | 0.652 | 0.745 | 0.789 | 0.805 |
| QAE++ fidelity only [poisoned training set] | 0.537 | 0.580 | 0.621 | 0.639 | 0.650 | 0.654 |
| QAE++ full score [trusted set only] | 0.623 | 0.681 | 0.755 | 0.855 | 0.899 | 0.914 |
| QAE++ fidelity only [trusted set only] | 0.644 | 0.762 | 0.837 | 0.876 | 0.886 | 0.890 |
| QSentry-ICA (best d,K) | 0.550 | 0.640 | 0.727 | 0.793 | 0.811 | 0.820 |
| QSentry-PCA (best d,K) | 0.463 | 0.554 | 0.705 | 0.732 | 0.730 | 0.731 |
| Spectral signature | 0.502 | 0.539 | 0.574 | 0.633 | 0.660 | 0.676 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.09 / 0.11 | 0.16 / 0.33 | 0.40 / 0.58 | 0.68 / 0.79 | 0.98 / 0.93 | 0.94 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.13 | 0.22 / 0.36 | 0.45 / 0.57 | 0.60 / 0.74 | 0.70 / 0.80 | 0.72 / 0.82 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.12 / 0.21 | 0.18 / 0.31 | 0.38 / 0.57 | 0.72 / 0.80 | 0.87 / 0.87 | 0.75 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.11 | 0.05 / 0.13 | 0.08 / 0.16 | 0.22 / 0.37 | 0.47 / 0.67 | 0.74 / 0.83 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.13 | 0.10 / 0.20 | 0.21 / 0.38 | 0.37 / 0.39 | 0.51 / 0.65 | 0.56 / 0.66 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.13 | 0.06 / 0.09 | 0.09 / 0.21 | 0.20 / 0.22 | 0.33 / 0.53 | 0.37 / 0.45 |
| QAE++ fidelity only [as designed: clean training set] | 0.07 / 0.07 | 0.09 / 0.14 | 0.09 / 0.15 | 0.08 / 0.11 | 0.09 / 0.12 | 0.09 / 0.14 |
| QAE++ full score [poisoned training set] | 0.06 / 0.05 | 0.06 / 0.12 | 0.10 / 0.18 | 0.18 / 0.18 | 0.35 / 0.52 | 0.40 / 0.57 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.07 | 0.09 / 0.14 | 0.09 / 0.15 | 0.09 / 0.12 | 0.08 / 0.09 | 0.09 / 0.14 |
| QAE++ full score [trusted set only] | 0.06 / 0.18 | 0.06 / 0.09 | 0.11 / 0.18 | 0.23 / 0.37 | 0.45 / 0.68 | 0.56 / 0.71 |
| QAE++ fidelity only [trusted set only] | 0.19 / 0.32 | 0.30 / 0.41 | 0.39 / 0.51 | 0.43 / 0.55 | 0.43 / 0.59 | 0.43 / 0.56 |
| QSentry-ICA (best d,K) | 0.08 / 0.41 | 0.11 / 0.48 | 0.21 / 0.54 | 0.40 / 0.64 | 0.54 / 0.68 | 0.58 / 0.70 |
| QSentry-PCA (best d,K) | 0.04 / 0.34 | 0.09 / 0.41 | 0.12 / 0.54 | 0.09 / 0.58 | 0.06 / 0.58 | 0.05 / 0.59 |
| Spectral signature | 0.05 / 0.36 | 0.09 / 0.39 | 0.10 / 0.41 | 0.17 / 0.46 | 0.19 / 0.49 | 0.19 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.521 ± 0.066 | 0.658 ± 0.025 | 0.805 ± 0.026 | 0.939 ± 0.015 | 0.993 ± 0.003 | 0.989 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.572 ± 0.075 | 0.682 ± 0.059 | 0.829 ± 0.045 | 0.904 ± 0.042 | 0.934 ± 0.027 | 0.944 ± 0.021 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.616 ± 0.047 | 0.672 ± 0.074 | 0.808 ± 0.021 | 0.924 ± 0.014 | 0.974 ± 0.004 | 0.965 ± 0.012 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.556 ± 0.020 | 0.537 ± 0.098 | 0.610 ± 0.061 | 0.769 ± 0.065 | 0.899 ± 0.024 | 0.967 ± 0.010 |
| Readout (Z, model output) + IF  [reference-set control] | 0.541 ± 0.124 | 0.537 ± 0.047 | 0.690 ± 0.061 | 0.819 ± 0.052 | 0.866 ± 0.051 | 0.890 ± 0.044 |
| QAE++ full score [as designed: clean training set] | 0.545 ± 0.026 | 0.601 ± 0.050 | 0.689 ± 0.055 | 0.768 ± 0.067 | 0.786 ± 0.051 | 0.806 ± 0.063 |
| QAE++ fidelity only [as designed: clean training set] | 0.545 ± 0.033 | 0.575 ± 0.050 | 0.605 ± 0.039 | 0.624 ± 0.026 | 0.651 ± 0.040 | 0.647 ± 0.037 |
| QAE++ full score [poisoned training set] | 0.512 ± 0.035 | 0.559 ± 0.038 | 0.666 ± 0.068 | 0.757 ± 0.076 | 0.780 ± 0.055 | 0.794 ± 0.055 |
| QAE++ fidelity only [poisoned training set] | 0.535 ± 0.029 | 0.570 ± 0.051 | 0.592 ± 0.036 | 0.621 ± 0.052 | 0.620 ± 0.043 | 0.630 ± 0.034 |
| QAE++ full score [trusted set only] | 0.649 ± 0.061 | 0.687 ± 0.039 | 0.763 ± 0.027 | 0.882 ± 0.024 | 0.913 ± 0.028 | 0.930 ± 0.027 |
| QAE++ fidelity only [trusted set only] | 0.658 ± 0.057 | 0.765 ± 0.044 | 0.844 ± 0.041 | 0.887 ± 0.014 | 0.902 ± 0.008 | 0.904 ± 0.012 |
| QSentry-ICA (best d,K) | 0.585 ± 0.033 | 0.642 ± 0.034 | 0.709 ± 0.076 | 0.786 ± 0.036 | 0.739 ± 0.070 | 0.789 ± 0.063 |
| QSentry-PCA (best d,K) | 0.556 ± 0.083 | 0.569 ± 0.066 | 0.688 ± 0.099 | 0.790 ± 0.039 | 0.765 ± 0.077 | 0.773 ± 0.071 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | -7.87 | +0.000 | -0.106 |
| <Y3X4> | -4.29 | +0.000 | -0.077 |
| <Z0Y1> | -3.52 | +0.000 | -0.074 |
| <Y1X2> | +3.30 | +0.000 | +0.088 |
| <Y2X3> | -3.00 | +0.000 | -0.048 |
| <Y4X5> | -2.93 | +0.000 | -0.036 |
| <Y3> | +2.82 | +0.000 | +0.035 |
| <Z5Y6> | +2.74 | +0.000 | +0.059 |
| <Y1Z2> | -2.62 | +0.000 | -0.056 |
| <Z7Y0> | +2.35 | +0.000 | +0.059 |
| <Z3> | -2.26 | +0.012 | -0.143 |
| <X1Y2> | -2.00 | +0.000 | -0.058 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

