# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.837, "acc_original": 0.97}, "6": {"acc_reconstruction": 0.917, "acc_original": 0.97}, "7": {"acc_reconstruction": 0.966, "acc_original": 0.97}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.549 | 0.630 | 0.785 | 0.898 | 0.953 | 0.971 |
| Shadow, input state, Z only + IF  [ablation] | 0.574 | 0.697 | 0.827 | 0.900 | 0.922 | 0.930 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.559 | 0.684 | 0.812 | 0.896 | 0.947 | 0.943 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.507 | 0.521 | 0.629 | 0.811 | 0.933 | 0.976 |
| Readout (Z, model output) + IF  [reference-set control] | 0.519 | 0.585 | 0.751 | 0.886 | 0.935 | 0.951 |
| QAE++ full score [as designed: clean training set] | 0.540 | 0.561 | 0.609 | 0.740 | 0.866 | 0.941 |
| QAE++ fidelity only [as designed: clean training set] | 0.534 | 0.565 | 0.582 | 0.593 | 0.592 | 0.590 |
| QAE++ full score [poisoned training set] | 0.525 | 0.567 | 0.636 | 0.770 | 0.890 | 0.949 |
| QAE++ fidelity only [poisoned training set] | 0.522 | 0.545 | 0.560 | 0.562 | 0.566 | 0.563 |
| QAE++ full score [trusted set only] | 0.609 | 0.649 | 0.699 | 0.789 | 0.848 | 0.874 |
| QAE++ fidelity only [trusted set only] | 0.618 | 0.703 | 0.770 | 0.797 | 0.808 | 0.810 |
| QSentry-ICA (best d,K) | 0.622 | 0.735 | 0.869 | 0.926 | 0.940 | 0.947 |
| QSentry-PCA (best d,K) | 0.620 | 0.708 | 0.862 | 0.933 | 0.934 | 0.946 |
| Spectral signature | 0.487 | 0.555 | 0.690 | 0.736 | 0.749 | 0.752 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.13 | 0.17 / 0.29 | 0.34 / 0.51 | 0.54 / 0.71 | 0.76 / 0.82 | 0.83 / 0.85 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.25 / 0.41 | 0.40 / 0.59 | 0.54 / 0.72 | 0.61 / 0.75 | 0.62 / 0.78 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.08 / 0.17 | 0.19 / 0.30 | 0.35 / 0.53 | 0.52 / 0.68 | 0.71 / 0.79 | 0.68 / 0.79 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.15 | 0.06 / 0.11 | 0.13 / 0.20 | 0.34 / 0.46 | 0.67 / 0.79 | 0.86 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.15 | 0.10 / 0.17 | 0.25 / 0.35 | 0.52 / 0.69 | 0.70 / 0.78 | 0.75 / 0.82 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.12 | 0.06 / 0.10 | 0.07 / 0.09 | 0.15 / 0.19 | 0.36 / 0.46 | 0.63 / 0.79 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.14 | 0.11 / 0.23 | 0.16 / 0.33 | 0.18 / 0.36 | 0.18 / 0.37 | 0.18 / 0.38 |
| QAE++ full score [poisoned training set] | 0.05 / 0.12 | 0.07 / 0.11 | 0.10 / 0.10 | 0.21 / 0.47 | 0.56 / 0.76 | 0.79 / 0.80 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.14 | 0.11 / 0.15 | 0.14 / 0.29 | 0.17 / 0.35 | 0.17 / 0.36 | 0.18 / 0.36 |
| QAE++ full score [trusted set only] | 0.07 / 0.10 | 0.07 / 0.09 | 0.09 / 0.18 | 0.13 / 0.25 | 0.20 / 0.34 | 0.24 / 0.42 |
| QAE++ fidelity only [trusted set only] | 0.14 / 0.15 | 0.23 / 0.26 | 0.31 / 0.44 | 0.34 / 0.46 | 0.35 / 0.48 | 0.35 / 0.47 |
| QSentry-ICA (best d,K) | 0.11 / 0.42 | 0.24 / 0.54 | 0.55 / 0.69 | 0.72 / 0.79 | 0.77 / 0.80 | 0.78 / 0.82 |
| QSentry-PCA (best d,K) | 0.11 / 0.42 | 0.15 / 0.53 | 0.48 / 0.68 | 0.70 / 0.78 | 0.73 / 0.78 | 0.77 / 0.80 |
| Spectral signature | 0.05 / 0.34 | 0.09 / 0.40 | 0.27 / 0.50 | 0.42 / 0.54 | 0.49 / 0.55 | 0.52 / 0.55 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.544 ± 0.072 | 0.632 ± 0.065 | 0.815 ± 0.038 | 0.903 ± 0.027 | 0.945 ± 0.016 | 0.969 ± 0.013 |
| Shadow, input state, Z only + IF  [ablation] | 0.581 ± 0.045 | 0.708 ± 0.072 | 0.847 ± 0.035 | 0.896 ± 0.028 | 0.916 ± 0.031 | 0.931 ± 0.023 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.537 ± 0.060 | 0.668 ± 0.056 | 0.824 ± 0.053 | 0.879 ± 0.054 | 0.939 ± 0.018 | 0.939 ± 0.018 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 ± 0.087 | 0.465 ± 0.057 | 0.612 ± 0.064 | 0.789 ± 0.042 | 0.927 ± 0.011 | 0.982 ± 0.006 |
| Readout (Z, model output) + IF  [reference-set control] | 0.565 ± 0.014 | 0.600 ± 0.086 | 0.758 ± 0.056 | 0.913 ± 0.011 | 0.941 ± 0.027 | 0.952 ± 0.027 |
| QAE++ full score [as designed: clean training set] | 0.506 ± 0.084 | 0.530 ± 0.055 | 0.610 ± 0.067 | 0.709 ± 0.033 | 0.862 ± 0.022 | 0.954 ± 0.009 |
| QAE++ fidelity only [as designed: clean training set] | 0.518 ± 0.029 | 0.494 ± 0.057 | 0.507 ± 0.074 | 0.512 ± 0.083 | 0.493 ± 0.076 | 0.493 ± 0.076 |
| QAE++ full score [poisoned training set] | 0.570 ± 0.030 | 0.554 ± 0.059 | 0.622 ± 0.103 | 0.736 ± 0.068 | 0.898 ± 0.024 | 0.967 ± 0.021 |
| QAE++ fidelity only [poisoned training set] | 0.525 ± 0.029 | 0.502 ± 0.070 | 0.489 ± 0.080 | 0.471 ± 0.084 | 0.469 ± 0.086 | 0.467 ± 0.089 |
| QAE++ full score [trusted set only] | 0.606 ± 0.025 | 0.691 ± 0.087 | 0.726 ± 0.029 | 0.766 ± 0.006 | 0.845 ± 0.025 | 0.886 ± 0.018 |
| QAE++ fidelity only [trusted set only] | 0.621 ± 0.062 | 0.716 ± 0.038 | 0.799 ± 0.046 | 0.822 ± 0.045 | 0.837 ± 0.046 | 0.837 ± 0.041 |
| QSentry-ICA (best d,K) | 0.613 ± 0.056 | 0.632 ± 0.086 | 0.827 ± 0.063 | 0.703 ± 0.186 | 0.854 ± 0.080 | 0.880 ± 0.034 |
| QSentry-PCA (best d,K) | 0.541 ± 0.088 | 0.672 ± 0.098 | 0.625 ± 0.084 | 0.597 ± 0.108 | 0.531 ± 0.084 | 0.520 ± 0.114 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.985.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | -9.96 | +0.000 | -0.016 |
| <Y3> | +9.85 | +0.000 | +0.018 |
| <Y7> | +8.65 | +0.000 | +0.055 |
| <Y2X3> | -4.48 | +0.000 | -0.041 |
| <Y2> | -3.82 | +0.000 | -0.036 |
| <X1Y2> | -2.88 | +0.000 | -0.013 |
| <Y1Z2> | +2.88 | +0.000 | +0.012 |
| <Z3X4> | +2.87 | -0.001 | +0.056 |
| <X6Y7> | +2.77 | +0.000 | +0.038 |
| <Y1X2> | +2.67 | +0.000 | +0.012 |
| <Y6X7> | -2.60 | +0.000 | -0.035 |
| <X2Y3> | +2.57 | +0.000 | +0.017 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

