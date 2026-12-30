# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.843, "acc_original": 0.961}, "6": {"acc_reconstruction": 0.891, "acc_original": 0.961}, "7": {"acc_reconstruction": 0.946, "acc_original": 0.961}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.563 | 0.668 | 0.787 | 0.902 | 0.951 | 0.980 |
| Shadow, input state, Z only + IF  [ablation] | 0.568 | 0.693 | 0.807 | 0.878 | 0.895 | 0.918 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.570 | 0.672 | 0.810 | 0.878 | 0.901 | 0.939 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.499 | 0.545 | 0.647 | 0.826 | 0.962 | 0.988 |
| Readout (Z, model output) + IF  [reference-set control] | 0.528 | 0.596 | 0.760 | 0.886 | 0.927 | 0.938 |
| QAE++ full score [as designed: clean training set] | 0.534 | 0.542 | 0.571 | 0.689 | 0.812 | 0.895 |
| QAE++ fidelity only [as designed: clean training set] | 0.533 | 0.561 | 0.567 | 0.573 | 0.573 | 0.572 |
| QAE++ full score [poisoned training set] | 0.527 | 0.539 | 0.584 | 0.710 | 0.838 | 0.918 |
| QAE++ fidelity only [poisoned training set] | 0.521 | 0.538 | 0.538 | 0.524 | 0.526 | 0.525 |
| QAE++ full score [trusted set only] | 0.559 | 0.574 | 0.605 | 0.737 | 0.839 | 0.900 |
| QAE++ fidelity only [trusted set only] | 0.555 | 0.613 | 0.639 | 0.656 | 0.658 | 0.660 |
| QSentry-ICA (best d,K) | 0.597 | 0.722 | 0.872 | 0.925 | 0.945 | 0.947 |
| QSentry-PCA (best d,K) | 0.584 | 0.734 | 0.870 | 0.922 | 0.929 | 0.924 |
| Spectral signature | 0.502 | 0.569 | 0.659 | 0.695 | 0.716 | 0.719 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.18 | 0.20 / 0.35 | 0.32 / 0.46 | 0.55 / 0.71 | 0.71 / 0.81 | 0.88 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.10 | 0.22 / 0.42 | 0.35 / 0.49 | 0.50 / 0.67 | 0.53 / 0.69 | 0.61 / 0.75 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.11 | 0.19 / 0.27 | 0.36 / 0.54 | 0.52 / 0.65 | 0.58 / 0.72 | 0.72 / 0.80 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.06 | 0.06 / 0.15 | 0.15 / 0.32 | 0.37 / 0.56 | 0.81 / 0.84 | 0.94 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.09 / 0.12 | 0.27 / 0.39 | 0.53 / 0.66 | 0.65 / 0.76 | 0.69 / 0.79 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.10 | 0.06 / 0.08 | 0.07 / 0.21 | 0.13 / 0.24 | 0.28 / 0.52 | 0.48 / 0.72 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.15 | 0.11 / 0.14 | 0.15 / 0.26 | 0.18 / 0.32 | 0.18 / 0.34 | 0.18 / 0.36 |
| QAE++ full score [poisoned training set] | 0.05 / 0.16 | 0.06 / 0.14 | 0.07 / 0.14 | 0.16 / 0.44 | 0.35 / 0.66 | 0.65 / 0.79 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.03 | 0.09 / 0.13 | 0.13 / 0.26 | 0.13 / 0.28 | 0.14 / 0.32 | 0.14 / 0.31 |
| QAE++ full score [trusted set only] | 0.07 / 0.14 | 0.06 / 0.11 | 0.07 / 0.20 | 0.13 / 0.26 | 0.27 / 0.64 | 0.46 / 0.76 |
| QAE++ fidelity only [trusted set only] | 0.10 / 0.18 | 0.13 / 0.18 | 0.20 / 0.35 | 0.22 / 0.43 | 0.23 / 0.43 | 0.24 / 0.42 |
| QSentry-ICA (best d,K) | 0.10 / 0.44 | 0.19 / 0.53 | 0.42 / 0.69 | 0.54 / 0.77 | 0.68 / 0.81 | 0.66 / 0.82 |
| QSentry-PCA (best d,K) | 0.08 / 0.38 | 0.22 / 0.53 | 0.43 / 0.69 | 0.63 / 0.76 | 0.67 / 0.77 | 0.68 / 0.76 |
| Spectral signature | 0.05 / 0.35 | 0.10 / 0.41 | 0.23 / 0.49 | 0.32 / 0.51 | 0.35 / 0.53 | 0.36 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.561 ± 0.057 | 0.697 ± 0.075 | 0.790 ± 0.068 | 0.902 ± 0.019 | 0.957 ± 0.026 | 0.981 ± 0.008 |
| Shadow, input state, Z only + IF  [ablation] | 0.529 ± 0.055 | 0.709 ± 0.051 | 0.839 ± 0.057 | 0.898 ± 0.045 | 0.901 ± 0.024 | 0.929 ± 0.025 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.578 ± 0.086 | 0.667 ± 0.030 | 0.821 ± 0.052 | 0.888 ± 0.038 | 0.915 ± 0.055 | 0.945 ± 0.024 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.522 ± 0.049 | 0.525 ± 0.070 | 0.643 ± 0.051 | 0.840 ± 0.052 | 0.964 ± 0.018 | 0.988 ± 0.004 |
| Readout (Z, model output) + IF  [reference-set control] | 0.565 ± 0.046 | 0.560 ± 0.075 | 0.784 ± 0.048 | 0.910 ± 0.034 | 0.938 ± 0.019 | 0.948 ± 0.019 |
| QAE++ full score [as designed: clean training set] | 0.505 ± 0.050 | 0.544 ± 0.055 | 0.580 ± 0.066 | 0.685 ± 0.043 | 0.824 ± 0.033 | 0.924 ± 0.016 |
| QAE++ fidelity only [as designed: clean training set] | 0.552 ± 0.034 | 0.536 ± 0.046 | 0.561 ± 0.033 | 0.584 ± 0.037 | 0.569 ± 0.041 | 0.576 ± 0.042 |
| QAE++ full score [poisoned training set] | 0.529 ± 0.044 | 0.574 ± 0.043 | 0.569 ± 0.097 | 0.705 ± 0.064 | 0.858 ± 0.042 | 0.943 ± 0.031 |
| QAE++ fidelity only [poisoned training set] | 0.539 ± 0.015 | 0.509 ± 0.050 | 0.513 ± 0.039 | 0.517 ± 0.058 | 0.523 ± 0.054 | 0.513 ± 0.052 |
| QAE++ full score [trusted set only] | 0.525 ± 0.048 | 0.594 ± 0.077 | 0.627 ± 0.083 | 0.704 ± 0.060 | 0.864 ± 0.040 | 0.933 ± 0.017 |
| QAE++ fidelity only [trusted set only] | 0.560 ± 0.042 | 0.589 ± 0.036 | 0.630 ± 0.041 | 0.640 ± 0.039 | 0.663 ± 0.027 | 0.666 ± 0.037 |
| QSentry-ICA (best d,K) | 0.618 ± 0.086 | 0.700 ± 0.048 | 0.808 ± 0.064 | 0.868 ± 0.025 | 0.863 ± 0.088 | 0.884 ± 0.035 |
| QSentry-PCA (best d,K) | 0.631 ± 0.091 | 0.606 ± 0.056 | 0.821 ± 0.048 | 0.888 ± 0.026 | 0.871 ± 0.068 | 0.872 ± 0.032 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y7> | +9.31 | +0.000 | +0.035 |
| <Y3> | -7.33 | +0.000 | -0.014 |
| <Y1X2> | +3.71 | +0.000 | +0.016 |
| <X1Y2> | -3.47 | +0.000 | -0.015 |
| <Y1> | +3.12 | +0.000 | +0.009 |
| <Y2X3> | -2.87 | +0.000 | -0.008 |
| <Y2> | -2.85 | +0.000 | -0.008 |
| <Z3X4> | -2.78 | -0.001 | -0.056 |
| <Z4Y5> | -2.72 | +0.000 | -0.011 |
| <X0Y1> | +2.58 | +0.000 | +0.010 |
| <Y4Z5> | -2.53 | +0.000 | -0.009 |
| <Y1Z2> | -2.34 | +0.000 | -0.005 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

