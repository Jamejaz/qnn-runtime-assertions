# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.895, "acc_original": 0.978}, "6": {"acc_reconstruction": 0.938, "acc_original": 0.978}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.978}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.545 | 0.657 | 0.804 | 0.936 | 0.987 | 0.985 |
| Shadow, input state, Z only + IF  [ablation] | 0.558 | 0.686 | 0.813 | 0.892 | 0.929 | 0.949 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.561 | 0.663 | 0.846 | 0.937 | 0.980 | 0.958 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.510 | 0.542 | 0.621 | 0.788 | 0.923 | 0.962 |
| Readout (Z, model output) + IF  [reference-set control] | 0.515 | 0.570 | 0.653 | 0.778 | 0.841 | 0.865 |
| QAE++ full score [as designed: clean training set] | 0.580 | 0.637 | 0.713 | 0.832 | 0.884 | 0.915 |
| QAE++ fidelity only [as designed: clean training set] | 0.590 | 0.678 | 0.744 | 0.770 | 0.783 | 0.790 |
| QAE++ full score [poisoned training set] | 0.563 | 0.586 | 0.644 | 0.742 | 0.803 | 0.839 |
| QAE++ fidelity only [poisoned training set] | 0.566 | 0.599 | 0.614 | 0.626 | 0.630 | 0.632 |
| QAE++ full score [trusted set only] | 0.603 | 0.677 | 0.763 | 0.888 | 0.937 | 0.955 |
| QAE++ fidelity only [trusted set only] | 0.618 | 0.724 | 0.802 | 0.835 | 0.850 | 0.856 |
| QSentry-ICA (best d,K) | 0.547 | 0.606 | 0.715 | 0.774 | 0.815 | 0.814 |
| QSentry-PCA (best d,K) | 0.551 | 0.594 | 0.626 | 0.741 | 0.767 | 0.782 |
| Spectral signature | 0.501 | 0.519 | 0.547 | 0.563 | 0.570 | 0.573 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.15 | 0.18 / 0.32 | 0.37 / 0.50 | 0.68 / 0.79 | 0.94 / 0.90 | 0.92 / 0.90 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.10 | 0.21 / 0.41 | 0.37 / 0.52 | 0.53 / 0.69 | 0.60 / 0.75 | 0.70 / 0.81 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.10 | 0.20 / 0.26 | 0.45 / 0.61 | 0.70 / 0.78 | 0.90 / 0.88 | 0.79 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.08 | 0.07 / 0.13 | 0.13 / 0.29 | 0.33 / 0.53 | 0.64 / 0.73 | 0.77 / 0.83 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.12 | 0.09 / 0.16 | 0.16 / 0.24 | 0.32 / 0.33 | 0.45 / 0.57 | 0.47 / 0.58 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.10 | 0.07 / 0.13 | 0.09 / 0.24 | 0.22 / 0.31 | 0.39 / 0.55 | 0.54 / 0.74 |
| QAE++ fidelity only [as designed: clean training set] | 0.12 / 0.22 | 0.18 / 0.24 | 0.26 / 0.41 | 0.29 / 0.45 | 0.30 / 0.48 | 0.31 / 0.52 |
| QAE++ full score [poisoned training set] | 0.06 / 0.07 | 0.06 / 0.14 | 0.10 / 0.16 | 0.15 / 0.35 | 0.27 / 0.61 | 0.41 / 0.69 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.11 | 0.14 / 0.25 | 0.18 / 0.33 | 0.22 / 0.36 | 0.25 / 0.39 | 0.25 / 0.39 |
| QAE++ full score [trusted set only] | 0.05 / 0.12 | 0.07 / 0.15 | 0.12 / 0.17 | 0.31 / 0.50 | 0.57 / 0.81 | 0.75 / 0.84 |
| QAE++ fidelity only [trusted set only] | 0.14 / 0.25 | 0.22 / 0.29 | 0.33 / 0.51 | 0.36 / 0.59 | 0.39 / 0.59 | 0.39 / 0.59 |
| QSentry-ICA (best d,K) | 0.07 / 0.41 | 0.08 / 0.46 | 0.28 / 0.54 | 0.44 / 0.61 | 0.55 / 0.67 | 0.58 / 0.68 |
| QSentry-PCA (best d,K) | 0.07 / 0.35 | 0.09 / 0.44 | 0.14 / 0.46 | 0.37 / 0.55 | 0.48 / 0.60 | 0.51 / 0.59 |
| Spectral signature | 0.05 / 0.36 | 0.07 / 0.37 | 0.09 / 0.40 | 0.14 / 0.40 | 0.13 / 0.40 | 0.15 / 0.41 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.517 ± 0.054 | 0.701 ± 0.015 | 0.793 ± 0.032 | 0.933 ± 0.029 | 0.984 ± 0.009 | 0.982 ± 0.010 |
| Shadow, input state, Z only + IF  [ablation] | 0.556 ± 0.063 | 0.695 ± 0.034 | 0.813 ± 0.055 | 0.880 ± 0.043 | 0.915 ± 0.027 | 0.944 ± 0.020 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.578 ± 0.093 | 0.717 ± 0.049 | 0.832 ± 0.051 | 0.942 ± 0.032 | 0.987 ± 0.010 | 0.963 ± 0.018 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 ± 0.038 | 0.560 ± 0.059 | 0.628 ± 0.056 | 0.766 ± 0.046 | 0.926 ± 0.015 | 0.964 ± 0.022 |
| Readout (Z, model output) + IF  [reference-set control] | 0.527 ± 0.041 | 0.562 ± 0.058 | 0.669 ± 0.085 | 0.760 ± 0.050 | 0.862 ± 0.025 | 0.865 ± 0.038 |
| QAE++ full score [as designed: clean training set] | 0.584 ± 0.034 | 0.615 ± 0.049 | 0.703 ± 0.032 | 0.822 ± 0.016 | 0.895 ± 0.017 | 0.932 ± 0.008 |
| QAE++ fidelity only [as designed: clean training set] | 0.591 ± 0.040 | 0.656 ± 0.036 | 0.704 ± 0.051 | 0.759 ± 0.026 | 0.766 ± 0.044 | 0.773 ± 0.038 |
| QAE++ full score [poisoned training set] | 0.537 ± 0.081 | 0.583 ± 0.070 | 0.645 ± 0.052 | 0.724 ± 0.055 | 0.817 ± 0.030 | 0.863 ± 0.020 |
| QAE++ fidelity only [poisoned training set] | 0.546 ± 0.039 | 0.580 ± 0.029 | 0.620 ± 0.070 | 0.619 ± 0.069 | 0.614 ± 0.079 | 0.612 ± 0.073 |
| QAE++ full score [trusted set only] | 0.553 ± 0.037 | 0.660 ± 0.042 | 0.771 ± 0.042 | 0.890 ± 0.035 | 0.947 ± 0.018 | 0.966 ± 0.012 |
| QAE++ fidelity only [trusted set only] | 0.617 ± 0.029 | 0.693 ± 0.022 | 0.778 ± 0.049 | 0.815 ± 0.041 | 0.841 ± 0.031 | 0.840 ± 0.035 |
| QSentry-ICA (best d,K) | 0.615 ± 0.047 | 0.598 ± 0.081 | 0.592 ± 0.137 | 0.637 ± 0.035 | 0.669 ± 0.109 | 0.761 ± 0.043 |
| QSentry-PCA (best d,K) | 0.584 ± 0.022 | 0.554 ± 0.049 | 0.634 ± 0.083 | 0.638 ± 0.050 | 0.690 ± 0.055 | 0.684 ± 0.049 |

Transparency check: a detector given the classical amplitude files reaches AUC 1.000.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3Y4> | -6.23 | +0.000 | -0.061 |
| <Y5Z6> | +6.11 | +0.000 | +0.059 |
| <Y4> | -5.28 | +0.000 | -0.055 |
| <Y7> | +4.70 | +0.000 | +0.096 |
| <Y1Z2> | -4.68 | +0.000 | -0.065 |
| <Y7X0> | +2.79 | +0.000 | +0.045 |
| <Y4X5> | -2.76 | +0.000 | -0.030 |
| <X4Y5> | +2.55 | +0.000 | +0.025 |
| <Y4Z5> | -2.49 | +0.000 | -0.029 |
| <Y1X2> | +2.46 | +0.000 | +0.032 |
| <Y5X6> | -2.21 | +0.000 | -0.030 |
| <X0Y1> | +2.21 | +0.000 | +0.047 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

