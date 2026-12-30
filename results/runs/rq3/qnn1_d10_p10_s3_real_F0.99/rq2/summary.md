# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.725, "acc_original": 0.969}, "6": {"acc_reconstruction": 0.892, "acc_original": 0.969}, "7": {"acc_reconstruction": 0.933, "acc_original": 0.969}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.559 | 0.670 | 0.779 | 0.890 | 0.932 | 0.975 |
| Shadow, input state, Z only + IF  [ablation] | 0.565 | 0.691 | 0.811 | 0.891 | 0.913 | 0.932 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.570 | 0.672 | 0.820 | 0.885 | 0.907 | 0.950 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 | 0.525 | 0.593 | 0.821 | 0.924 | 0.965 |
| Readout (Z, model output) + IF  [reference-set control] | 0.506 | 0.575 | 0.706 | 0.846 | 0.913 | 0.933 |
| QAE++ full score [as designed: clean training set] | 0.531 | 0.547 | 0.604 | 0.738 | 0.856 | 0.924 |
| QAE++ fidelity only [as designed: clean training set] | 0.533 | 0.560 | 0.567 | 0.567 | 0.572 | 0.572 |
| QAE++ full score [poisoned training set] | 0.540 | 0.566 | 0.630 | 0.758 | 0.880 | 0.938 |
| QAE++ fidelity only [poisoned training set] | 0.536 | 0.569 | 0.582 | 0.580 | 0.576 | 0.579 |
| QAE++ full score [trusted set only] | 0.556 | 0.586 | 0.657 | 0.783 | 0.879 | 0.930 |
| QAE++ fidelity only [trusted set only] | 0.556 | 0.612 | 0.637 | 0.651 | 0.655 | 0.656 |
| QSentry-ICA (best d,K) | 0.503 | 0.554 | 0.708 | 0.787 | 0.842 | 0.771 |
| QSentry-PCA (best d,K) | 0.481 | 0.538 | 0.600 | 0.654 | 0.686 | 0.690 |
| Spectral signature | 0.498 | 0.523 | 0.590 | 0.641 | 0.666 | 0.679 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.18 | 0.20 / 0.35 | 0.32 / 0.46 | 0.52 / 0.69 | 0.62 / 0.77 | 0.84 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.23 / 0.42 | 0.37 / 0.52 | 0.54 / 0.69 | 0.57 / 0.72 | 0.65 / 0.78 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.10 | 0.21 / 0.29 | 0.39 / 0.56 | 0.54 / 0.66 | 0.60 / 0.74 | 0.77 / 0.82 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.17 | 0.06 / 0.09 | 0.10 / 0.15 | 0.32 / 0.58 | 0.58 / 0.71 | 0.79 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.10 | 0.09 / 0.17 | 0.19 / 0.24 | 0.40 / 0.60 | 0.60 / 0.74 | 0.65 / 0.79 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.09 | 0.06 / 0.13 | 0.07 / 0.21 | 0.14 / 0.32 | 0.35 / 0.63 | 0.60 / 0.79 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.15 | 0.11 / 0.15 | 0.15 / 0.26 | 0.17 / 0.31 | 0.19 / 0.34 | 0.20 / 0.37 |
| QAE++ full score [poisoned training set] | 0.05 / 0.12 | 0.07 / 0.10 | 0.09 / 0.26 | 0.17 / 0.40 | 0.40 / 0.67 | 0.64 / 0.80 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.14 | 0.10 / 0.23 | 0.15 / 0.33 | 0.15 / 0.34 | 0.17 / 0.38 | 0.17 / 0.38 |
| QAE++ full score [trusted set only] | 0.06 / 0.06 | 0.06 / 0.15 | 0.10 / 0.16 | 0.20 / 0.45 | 0.47 / 0.74 | 0.66 / 0.78 |
| QAE++ fidelity only [trusted set only] | 0.10 / 0.18 | 0.14 / 0.19 | 0.20 / 0.36 | 0.21 / 0.43 | 0.23 / 0.43 | 0.25 / 0.42 |
| QSentry-ICA (best d,K) | 0.05 / 0.37 | 0.07 / 0.41 | 0.17 / 0.54 | 0.21 / 0.61 | 0.41 / 0.66 | 0.23 / 0.60 |
| QSentry-PCA (best d,K) | 0.04 / 0.35 | 0.05 / 0.39 | 0.10 / 0.46 | 0.14 / 0.51 | 0.18 / 0.54 | 0.20 / 0.54 |
| Spectral signature | 0.05 / 0.35 | 0.07 / 0.38 | 0.16 / 0.42 | 0.21 / 0.47 | 0.26 / 0.49 | 0.27 / 0.50 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.538 ± 0.068 | 0.701 ± 0.063 | 0.797 ± 0.054 | 0.927 ± 0.013 | 0.940 ± 0.013 | 0.979 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.551 ± 0.030 | 0.696 ± 0.059 | 0.844 ± 0.024 | 0.891 ± 0.013 | 0.923 ± 0.011 | 0.934 ± 0.011 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.607 ± 0.060 | 0.717 ± 0.054 | 0.858 ± 0.016 | 0.910 ± 0.017 | 0.924 ± 0.021 | 0.956 ± 0.020 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.534 ± 0.047 | 0.539 ± 0.080 | 0.594 ± 0.084 | 0.804 ± 0.049 | 0.923 ± 0.028 | 0.960 ± 0.020 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 ± 0.038 | 0.585 ± 0.063 | 0.698 ± 0.058 | 0.822 ± 0.059 | 0.910 ± 0.042 | 0.925 ± 0.036 |
| QAE++ full score [as designed: clean training set] | 0.534 ± 0.054 | 0.568 ± 0.051 | 0.594 ± 0.061 | 0.725 ± 0.057 | 0.842 ± 0.088 | 0.936 ± 0.031 |
| QAE++ fidelity only [as designed: clean training set] | 0.516 ± 0.039 | 0.521 ± 0.051 | 0.518 ± 0.074 | 0.488 ± 0.090 | 0.490 ± 0.098 | 0.496 ± 0.088 |
| QAE++ full score [poisoned training set] | 0.557 ± 0.078 | 0.533 ± 0.061 | 0.632 ± 0.081 | 0.755 ± 0.026 | 0.886 ± 0.074 | 0.955 ± 0.015 |
| QAE++ fidelity only [poisoned training set] | 0.512 ± 0.044 | 0.530 ± 0.045 | 0.522 ± 0.070 | 0.499 ± 0.084 | 0.504 ± 0.063 | 0.503 ± 0.075 |
| QAE++ full score [trusted set only] | 0.524 ± 0.035 | 0.553 ± 0.057 | 0.624 ± 0.079 | 0.740 ± 0.066 | 0.863 ± 0.063 | 0.939 ± 0.011 |
| QAE++ fidelity only [trusted set only] | 0.525 ± 0.035 | 0.562 ± 0.049 | 0.580 ± 0.073 | 0.588 ± 0.093 | 0.584 ± 0.081 | 0.586 ± 0.074 |
| QSentry-ICA (best d,K) | 0.576 ± 0.062 | 0.566 ± 0.083 | 0.721 ± 0.031 | 0.687 ± 0.086 | 0.716 ± 0.078 | 0.704 ± 0.081 |
| QSentry-PCA (best d,K) | 0.558 ± 0.052 | 0.484 ± 0.044 | 0.649 ± 0.120 | 0.638 ± 0.063 | 0.635 ± 0.048 | 0.636 ± 0.054 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.994.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z5Z6> | +1.86 | -0.216 | +0.381 |
| <Z5> | +1.32 | -0.079 | +0.173 |
| <Z3> | -1.29 | +0.012 | -0.074 |
| <X3X4> | -1.26 | +0.222 | +0.067 |
| <Z4Z5> | -1.23 | -0.669 | -0.907 |
| <X4> | -1.22 | +0.224 | +0.069 |
| <X1> | +1.18 | +0.160 | +0.325 |
| <X3Z4> | -1.15 | -0.020 | -0.189 |
| <Z4> | -1.00 | -0.040 | -0.185 |
| <Y5Y6> | -0.91 | +0.170 | +0.063 |
| <X2Z3> | -0.84 | +0.009 | -0.033 |
| <X4Z5> | +0.81 | -0.096 | -0.019 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

