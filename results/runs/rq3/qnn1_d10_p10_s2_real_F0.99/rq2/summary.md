# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.546, "acc_original": 0.955}, "6": {"acc_reconstruction": 0.689, "acc_original": 0.955}, "7": {"acc_reconstruction": 0.731, "acc_original": 0.955}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.554 | 0.638 | 0.756 | 0.882 | 0.919 | 0.961 |
| Shadow, input state, Z only + IF  [ablation] | 0.558 | 0.695 | 0.810 | 0.913 | 0.913 | 0.915 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.577 | 0.680 | 0.813 | 0.890 | 0.915 | 0.936 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.500 | 0.543 | 0.612 | 0.821 | 0.933 | 0.977 |
| Readout (Z, model output) + IF  [reference-set control] | 0.536 | 0.559 | 0.673 | 0.813 | 0.884 | 0.912 |
| QAE++ full score [as designed: clean training set] | 0.573 | 0.597 | 0.623 | 0.726 | 0.829 | 0.889 |
| QAE++ fidelity only [as designed: clean training set] | 0.591 | 0.635 | 0.661 | 0.672 | 0.676 | 0.677 |
| QAE++ full score [poisoned training set] | 0.487 | 0.494 | 0.519 | 0.642 | 0.800 | 0.889 |
| QAE++ fidelity only [poisoned training set] | 0.491 | 0.473 | 0.463 | 0.457 | 0.459 | 0.459 |
| QAE++ full score [trusted set only] | 0.559 | 0.575 | 0.631 | 0.765 | 0.873 | 0.931 |
| QAE++ fidelity only [trusted set only] | 0.568 | 0.622 | 0.667 | 0.689 | 0.692 | 0.694 |
| QSentry-ICA (best d,K) | 0.571 | 0.582 | 0.716 | 0.715 | 0.720 | 0.761 |
| QSentry-PCA (best d,K) | 0.556 | 0.639 | 0.715 | 0.553 | 0.558 | 0.555 |
| Spectral signature | 0.499 | 0.499 | 0.529 | 0.570 | 0.581 | 0.585 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.13 / 0.29 | 0.28 / 0.50 | 0.51 / 0.62 | 0.61 / 0.75 | 0.76 / 0.83 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.12 | 0.21 / 0.45 | 0.37 / 0.52 | 0.61 / 0.76 | 0.56 / 0.75 | 0.59 / 0.72 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.15 | 0.18 / 0.29 | 0.36 / 0.51 | 0.53 / 0.55 | 0.59 / 0.73 | 0.64 / 0.78 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.16 | 0.07 / 0.12 | 0.12 / 0.26 | 0.35 / 0.59 | 0.68 / 0.79 | 0.87 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.14 | 0.08 / 0.07 | 0.15 / 0.24 | 0.34 / 0.50 | 0.49 / 0.67 | 0.55 / 0.72 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.13 | 0.07 / 0.15 | 0.08 / 0.16 | 0.15 / 0.38 | 0.27 / 0.50 | 0.39 / 0.64 |
| QAE++ fidelity only [as designed: clean training set] | 0.12 / 0.15 | 0.17 / 0.25 | 0.23 / 0.29 | 0.25 / 0.43 | 0.27 / 0.45 | 0.27 / 0.47 |
| QAE++ full score [poisoned training set] | 0.05 / 0.14 | 0.06 / 0.05 | 0.05 / 0.11 | 0.08 / 0.24 | 0.22 / 0.49 | 0.41 / 0.48 |
| QAE++ fidelity only [poisoned training set] | 0.06 / 0.03 | 0.06 / 0.06 | 0.04 / 0.08 | 0.02 / 0.10 | 0.03 / 0.07 | 0.03 / 0.07 |
| QAE++ full score [trusted set only] | 0.06 / 0.16 | 0.06 / 0.06 | 0.07 / 0.12 | 0.15 / 0.26 | 0.34 / 0.28 | 0.55 / 0.64 |
| QAE++ fidelity only [trusted set only] | 0.13 / 0.21 | 0.17 / 0.31 | 0.24 / 0.42 | 0.28 / 0.45 | 0.28 / 0.50 | 0.29 / 0.50 |
| QSentry-ICA (best d,K) | 0.08 / 0.42 | 0.09 / 0.43 | 0.15 / 0.54 | 0.28 / 0.57 | 0.33 / 0.59 | 0.23 / 0.60 |
| QSentry-PCA (best d,K) | 0.07 / 0.41 | 0.10 / 0.48 | 0.10 / 0.55 | 0.16 / 0.35 | 0.22 / 0.37 | 0.23 / 0.37 |
| Spectral signature | 0.05 / 0.35 | 0.05 / 0.35 | 0.06 / 0.38 | 0.08 / 0.41 | 0.09 / 0.42 | 0.09 / 0.43 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.580 ± 0.051 | 0.665 ± 0.071 | 0.791 ± 0.077 | 0.876 ± 0.028 | 0.929 ± 0.032 | 0.958 ± 0.010 |
| Shadow, input state, Z only + IF  [ablation] | 0.585 ± 0.037 | 0.707 ± 0.078 | 0.816 ± 0.029 | 0.910 ± 0.024 | 0.907 ± 0.030 | 0.902 ± 0.026 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.591 ± 0.059 | 0.682 ± 0.056 | 0.808 ± 0.038 | 0.871 ± 0.027 | 0.904 ± 0.020 | 0.931 ± 0.017 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.507 ± 0.047 | 0.528 ± 0.053 | 0.591 ± 0.088 | 0.824 ± 0.033 | 0.943 ± 0.013 | 0.976 ± 0.007 |
| Readout (Z, model output) + IF  [reference-set control] | 0.532 ± 0.009 | 0.488 ± 0.074 | 0.646 ± 0.056 | 0.798 ± 0.060 | 0.853 ± 0.049 | 0.882 ± 0.048 |
| QAE++ full score [as designed: clean training set] | 0.523 ± 0.038 | 0.530 ± 0.026 | 0.591 ± 0.059 | 0.750 ± 0.076 | 0.817 ± 0.051 | 0.891 ± 0.007 |
| QAE++ fidelity only [as designed: clean training set] | 0.557 ± 0.041 | 0.604 ± 0.059 | 0.632 ± 0.092 | 0.631 ± 0.081 | 0.635 ± 0.086 | 0.634 ± 0.091 |
| QAE++ full score [poisoned training set] | 0.477 ± 0.097 | 0.469 ± 0.060 | 0.520 ± 0.091 | 0.624 ± 0.057 | 0.817 ± 0.092 | 0.926 ± 0.034 |
| QAE++ fidelity only [poisoned training set] | 0.488 ± 0.045 | 0.431 ± 0.060 | 0.422 ± 0.067 | 0.404 ± 0.068 | 0.415 ± 0.080 | 0.416 ± 0.075 |
| QAE++ full score [trusted set only] | 0.534 ± 0.090 | 0.553 ± 0.028 | 0.601 ± 0.063 | 0.777 ± 0.046 | 0.904 ± 0.052 | 0.958 ± 0.020 |
| QAE++ fidelity only [trusted set only] | 0.539 ± 0.033 | 0.584 ± 0.049 | 0.603 ± 0.064 | 0.633 ± 0.090 | 0.652 ± 0.097 | 0.650 ± 0.089 |
| QSentry-ICA (best d,K) | 0.606 ± 0.029 | 0.670 ± 0.089 | 0.671 ± 0.047 | 0.703 ± 0.117 | 0.687 ± 0.045 | 0.691 ± 0.088 |
| QSentry-PCA (best d,K) | 0.583 ± 0.040 | 0.666 ± 0.085 | 0.625 ± 0.038 | 0.751 ± 0.070 | 0.720 ± 0.066 | 0.722 ± 0.076 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.989.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z5Z6> | +1.86 | -0.216 | +0.379 |
| <X3X4> | -1.64 | +0.222 | +0.016 |
| <X4> | -1.55 | +0.224 | +0.023 |
| <Z5> | +1.35 | -0.079 | +0.175 |
| <Z4Z5> | -1.23 | -0.669 | -0.907 |
| <X3Z4> | -1.18 | -0.020 | -0.190 |
| <X1> | +1.03 | +0.160 | +0.303 |
| <Z0X1> | +1.00 | -0.053 | +0.050 |
| <Z4> | -0.99 | -0.040 | -0.181 |
| <Z2X3> | -0.91 | +0.075 | -0.057 |
| <X5X6> | -0.88 | +0.173 | +0.067 |
| <Z2> | -0.88 | +0.079 | -0.050 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

