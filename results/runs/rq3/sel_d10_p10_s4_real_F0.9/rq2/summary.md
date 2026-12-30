# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.722, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.868, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.979, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.558 | 0.666 | 0.820 | 0.930 | 0.969 | 0.994 |
| Shadow, input state, Z only + IF  [ablation] | 0.559 | 0.687 | 0.828 | 0.896 | 0.933 | 0.943 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.606 | 0.707 | 0.846 | 0.939 | 0.945 | 0.963 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 | 0.506 | 0.621 | 0.731 | 0.907 | 0.967 |
| Readout (Z, model output) + IF  [reference-set control] | 0.517 | 0.569 | 0.676 | 0.838 | 0.890 | 0.908 |
| QAE++ full score [as designed: clean training set] | 0.526 | 0.555 | 0.596 | 0.681 | 0.713 | 0.725 |
| QAE++ fidelity only [as designed: clean training set] | 0.529 | 0.562 | 0.586 | 0.610 | 0.614 | 0.616 |
| QAE++ full score [poisoned training set] | 0.530 | 0.572 | 0.600 | 0.672 | 0.694 | 0.703 |
| QAE++ fidelity only [poisoned training set] | 0.549 | 0.604 | 0.640 | 0.671 | 0.675 | 0.681 |
| QAE++ full score [trusted set only] | 0.600 | 0.654 | 0.687 | 0.772 | 0.811 | 0.826 |
| QAE++ fidelity only [trusted set only] | 0.624 | 0.728 | 0.788 | 0.830 | 0.843 | 0.846 |
| QSentry-ICA (best d,K) | 0.560 | 0.628 | 0.758 | 0.888 | 0.910 | 0.929 |
| QSentry-PCA (best d,K) | 0.536 | 0.598 | 0.599 | 0.758 | 0.781 | 0.784 |
| Spectral signature | 0.490 | 0.518 | 0.563 | 0.561 | 0.572 | 0.572 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.09 / 0.12 | 0.18 / 0.36 | 0.41 / 0.58 | 0.65 / 0.77 | 0.82 / 0.85 | 0.98 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.20 / 0.37 | 0.41 / 0.54 | 0.56 / 0.72 | 0.66 / 0.78 | 0.69 / 0.80 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.14 / 0.24 | 0.23 / 0.37 | 0.45 / 0.62 | 0.72 / 0.79 | 0.65 / 0.79 | 0.79 / 0.84 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.12 | 0.05 / 0.12 | 0.11 / 0.14 | 0.20 / 0.39 | 0.52 / 0.64 | 0.79 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.15 | 0.09 / 0.09 | 0.15 / 0.33 | 0.40 / 0.56 | 0.46 / 0.65 | 0.46 / 0.48 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.09 | 0.06 / 0.04 | 0.07 / 0.15 | 0.13 / 0.19 | 0.18 / 0.27 | 0.21 / 0.29 |
| QAE++ fidelity only [as designed: clean training set] | 0.07 / 0.06 | 0.08 / 0.12 | 0.08 / 0.14 | 0.08 / 0.12 | 0.08 / 0.11 | 0.08 / 0.12 |
| QAE++ full score [poisoned training set] | 0.04 / 0.05 | 0.06 / 0.12 | 0.05 / 0.11 | 0.08 / 0.09 | 0.10 / 0.13 | 0.09 / 0.17 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.07 | 0.10 / 0.08 | 0.11 / 0.16 | 0.11 / 0.18 | 0.11 / 0.15 | 0.11 / 0.16 |
| QAE++ full score [trusted set only] | 0.06 / 0.17 | 0.07 / 0.10 | 0.07 / 0.18 | 0.10 / 0.18 | 0.12 / 0.13 | 0.12 / 0.22 |
| QAE++ fidelity only [trusted set only] | 0.17 / 0.29 | 0.26 / 0.37 | 0.35 / 0.48 | 0.40 / 0.52 | 0.40 / 0.55 | 0.40 / 0.53 |
| QSentry-ICA (best d,K) | 0.08 / 0.42 | 0.11 / 0.47 | 0.19 / 0.57 | 0.49 / 0.70 | 0.50 / 0.74 | 0.73 / 0.80 |
| QSentry-PCA (best d,K) | 0.07 / 0.34 | 0.08 / 0.44 | 0.12 / 0.45 | 0.47 / 0.64 | 0.61 / 0.70 | 0.63 / 0.72 |
| Spectral signature | 0.04 / 0.34 | 0.06 / 0.37 | 0.11 / 0.40 | 0.14 / 0.40 | 0.17 / 0.40 | 0.18 / 0.40 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.541 ± 0.031 | 0.690 ± 0.067 | 0.831 ± 0.035 | 0.933 ± 0.014 | 0.981 ± 0.008 | 0.995 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.565 ± 0.043 | 0.668 ± 0.034 | 0.857 ± 0.043 | 0.896 ± 0.027 | 0.918 ± 0.037 | 0.937 ± 0.033 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.585 ± 0.089 | 0.651 ± 0.074 | 0.846 ± 0.043 | 0.937 ± 0.009 | 0.946 ± 0.017 | 0.965 ± 0.013 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.543 ± 0.108 | 0.506 ± 0.072 | 0.591 ± 0.071 | 0.737 ± 0.046 | 0.896 ± 0.015 | 0.975 ± 0.015 |
| Readout (Z, model output) + IF  [reference-set control] | 0.585 ± 0.044 | 0.571 ± 0.050 | 0.699 ± 0.050 | 0.833 ± 0.067 | 0.882 ± 0.047 | 0.895 ± 0.046 |
| QAE++ full score [as designed: clean training set] | 0.509 ± 0.067 | 0.537 ± 0.042 | 0.573 ± 0.026 | 0.645 ± 0.096 | 0.689 ± 0.085 | 0.700 ± 0.078 |
| QAE++ fidelity only [as designed: clean training set] | 0.518 ± 0.016 | 0.535 ± 0.050 | 0.546 ± 0.057 | 0.548 ± 0.075 | 0.558 ± 0.074 | 0.560 ± 0.069 |
| QAE++ full score [poisoned training set] | 0.518 ± 0.073 | 0.591 ± 0.049 | 0.568 ± 0.018 | 0.639 ± 0.090 | 0.658 ± 0.073 | 0.674 ± 0.078 |
| QAE++ fidelity only [poisoned training set] | 0.545 ± 0.028 | 0.581 ± 0.048 | 0.580 ± 0.089 | 0.621 ± 0.073 | 0.622 ± 0.055 | 0.629 ± 0.070 |
| QAE++ full score [trusted set only] | 0.610 ± 0.039 | 0.676 ± 0.049 | 0.682 ± 0.040 | 0.771 ± 0.050 | 0.816 ± 0.040 | 0.828 ± 0.035 |
| QAE++ fidelity only [trusted set only] | 0.621 ± 0.023 | 0.715 ± 0.055 | 0.787 ± 0.052 | 0.831 ± 0.063 | 0.838 ± 0.056 | 0.840 ± 0.055 |
| QSentry-ICA (best d,K) | 0.575 ± 0.067 | 0.537 ± 0.022 | 0.648 ± 0.062 | 0.770 ± 0.088 | 0.798 ± 0.074 | 0.807 ± 0.091 |
| QSentry-PCA (best d,K) | 0.536 ± 0.022 | 0.529 ± 0.056 | 0.622 ± 0.049 | 0.693 ± 0.035 | 0.680 ± 0.095 | 0.692 ± 0.074 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X2Z3> | -2.67 | +0.009 | -0.151 |
| <X3X4> | -2.61 | +0.222 | -0.100 |
| <X5Z6> | +2.54 | +0.029 | +0.186 |
| <X4> | -2.38 | +0.224 | -0.077 |
| <X5X6> | -2.09 | +0.173 | -0.088 |
| <Z5Z6> | +1.85 | -0.216 | +0.353 |
| <Z3X4> | -1.80 | -0.001 | -0.042 |
| <Z3> | -1.68 | +0.012 | -0.108 |
| <X4Z5> | +1.30 | -0.096 | +0.028 |
| <Z5> | +1.20 | -0.079 | +0.147 |
| <X3Z4> | -1.17 | -0.020 | -0.194 |
| <Z4Z5> | -1.11 | -0.669 | -0.874 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

