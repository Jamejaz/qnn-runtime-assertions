# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.863, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.934, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.550 | 0.642 | 0.819 | 0.943 | 0.972 | 0.994 |
| Shadow, input state, Z only + IF  [ablation] | 0.569 | 0.689 | 0.843 | 0.911 | 0.943 | 0.960 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.563 | 0.682 | 0.813 | 0.912 | 0.927 | 0.951 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.516 | 0.540 | 0.663 | 0.842 | 0.959 | 0.982 |
| Readout (Z, model output) + IF  [reference-set control] | 0.533 | 0.593 | 0.741 | 0.859 | 0.909 | 0.927 |
| QAE++ full score [as designed: clean training set] | 0.569 | 0.614 | 0.700 | 0.792 | 0.847 | 0.873 |
| QAE++ fidelity only [as designed: clean training set] | 0.578 | 0.660 | 0.728 | 0.765 | 0.781 | 0.785 |
| QAE++ full score [poisoned training set] | 0.560 | 0.602 | 0.680 | 0.780 | 0.830 | 0.855 |
| QAE++ fidelity only [poisoned training set] | 0.569 | 0.643 | 0.704 | 0.737 | 0.750 | 0.752 |
| QAE++ full score [trusted set only] | 0.614 | 0.660 | 0.729 | 0.821 | 0.864 | 0.874 |
| QAE++ fidelity only [trusted set only] | 0.635 | 0.742 | 0.826 | 0.857 | 0.871 | 0.874 |
| QSentry-ICA (best d,K) | 0.548 | 0.660 | 0.791 | 0.834 | 0.850 | 0.834 |
| QSentry-PCA (best d,K) | 0.580 | 0.672 | 0.771 | 0.789 | 0.803 | 0.800 |
| Spectral signature | 0.503 | 0.560 | 0.628 | 0.678 | 0.686 | 0.689 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.13 | 0.19 / 0.31 | 0.42 / 0.58 | 0.69 / 0.79 | 0.85 / 0.86 | 0.99 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.23 / 0.40 | 0.41 / 0.60 | 0.58 / 0.74 | 0.69 / 0.80 | 0.77 / 0.84 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.18 | 0.21 / 0.33 | 0.37 / 0.55 | 0.57 / 0.72 | 0.61 / 0.73 | 0.70 / 0.80 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.07 / 0.07 | 0.17 / 0.30 | 0.42 / 0.55 | 0.78 / 0.83 | 0.90 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.05 | 0.10 / 0.15 | 0.26 / 0.36 | 0.49 / 0.60 | 0.60 / 0.73 | 0.67 / 0.77 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.11 | 0.06 / 0.10 | 0.08 / 0.16 | 0.19 / 0.30 | 0.30 / 0.40 | 0.38 / 0.56 |
| QAE++ fidelity only [as designed: clean training set] | 0.12 / 0.19 | 0.17 / 0.33 | 0.23 / 0.43 | 0.26 / 0.47 | 0.27 / 0.49 | 0.27 / 0.51 |
| QAE++ full score [poisoned training set] | 0.06 / 0.18 | 0.06 / 0.23 | 0.09 / 0.19 | 0.17 / 0.33 | 0.27 / 0.42 | 0.33 / 0.53 |
| QAE++ fidelity only [poisoned training set] | 0.11 / 0.19 | 0.16 / 0.20 | 0.21 / 0.39 | 0.22 / 0.42 | 0.25 / 0.45 | 0.26 / 0.48 |
| QAE++ full score [trusted set only] | 0.07 / 0.20 | 0.06 / 0.10 | 0.08 / 0.18 | 0.13 / 0.15 | 0.20 / 0.45 | 0.26 / 0.55 |
| QAE++ fidelity only [trusted set only] | 0.16 / 0.17 | 0.25 / 0.29 | 0.34 / 0.47 | 0.38 / 0.50 | 0.40 / 0.53 | 0.40 / 0.52 |
| QSentry-ICA (best d,K) | 0.06 / 0.41 | 0.11 / 0.50 | 0.35 / 0.59 | 0.50 / 0.63 | 0.53 / 0.59 | 0.53 / 0.63 |
| QSentry-PCA (best d,K) | 0.08 / 0.43 | 0.15 / 0.50 | 0.32 / 0.59 | 0.48 / 0.61 | 0.49 / 0.62 | 0.53 / 0.65 |
| Spectral signature | 0.06 / 0.36 | 0.09 / 0.40 | 0.19 / 0.46 | 0.31 / 0.49 | 0.36 / 0.49 | 0.39 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.535 ± 0.040 | 0.654 ± 0.076 | 0.845 ± 0.034 | 0.939 ± 0.033 | 0.980 ± 0.010 | 0.994 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.572 ± 0.052 | 0.701 ± 0.113 | 0.827 ± 0.054 | 0.902 ± 0.033 | 0.941 ± 0.013 | 0.956 ± 0.019 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.627 ± 0.066 | 0.710 ± 0.087 | 0.828 ± 0.048 | 0.909 ± 0.038 | 0.909 ± 0.034 | 0.943 ± 0.036 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.501 ± 0.036 | 0.504 ± 0.067 | 0.632 ± 0.060 | 0.862 ± 0.069 | 0.959 ± 0.031 | 0.987 ± 0.007 |
| Readout (Z, model output) + IF  [reference-set control] | 0.524 ± 0.049 | 0.565 ± 0.063 | 0.760 ± 0.068 | 0.861 ± 0.049 | 0.926 ± 0.025 | 0.929 ± 0.027 |
| QAE++ full score [as designed: clean training set] | 0.601 ± 0.050 | 0.632 ± 0.027 | 0.644 ± 0.060 | 0.824 ± 0.042 | 0.885 ± 0.037 | 0.902 ± 0.033 |
| QAE++ fidelity only [as designed: clean training set] | 0.590 ± 0.048 | 0.637 ± 0.056 | 0.697 ± 0.078 | 0.770 ± 0.065 | 0.764 ± 0.059 | 0.775 ± 0.061 |
| QAE++ full score [poisoned training set] | 0.582 ± 0.047 | 0.589 ± 0.061 | 0.662 ± 0.082 | 0.803 ± 0.040 | 0.869 ± 0.047 | 0.889 ± 0.038 |
| QAE++ fidelity only [poisoned training set] | 0.583 ± 0.046 | 0.624 ± 0.063 | 0.669 ± 0.090 | 0.739 ± 0.066 | 0.740 ± 0.066 | 0.742 ± 0.069 |
| QAE++ full score [trusted set only] | 0.603 ± 0.045 | 0.666 ± 0.012 | 0.746 ± 0.039 | 0.847 ± 0.018 | 0.889 ± 0.015 | 0.902 ± 0.020 |
| QAE++ fidelity only [trusted set only] | 0.656 ± 0.047 | 0.755 ± 0.061 | 0.847 ± 0.044 | 0.895 ± 0.038 | 0.904 ± 0.027 | 0.904 ± 0.031 |
| QSentry-ICA (best d,K) | 0.603 ± 0.044 | 0.604 ± 0.033 | 0.700 ± 0.055 | 0.715 ± 0.110 | 0.766 ± 0.037 | 0.774 ± 0.065 |
| QSentry-PCA (best d,K) | 0.574 ± 0.051 | 0.573 ± 0.069 | 0.616 ± 0.090 | 0.692 ± 0.160 | 0.715 ± 0.069 | 0.660 ± 0.103 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | -4.09 | -0.031 | -0.291 |
| <Z3X4> | +3.60 | -0.001 | +0.094 |
| <X2Z3> | -2.53 | +0.009 | -0.136 |
| <Z3> | -2.29 | +0.012 | -0.138 |
| <Z5Z6> | +2.18 | -0.216 | +0.404 |
| <X5Z6> | +1.88 | +0.029 | +0.183 |
| <X1> | +1.65 | +0.160 | +0.393 |
| <X4> | -1.58 | +0.224 | +0.023 |
| <X3X4> | -1.41 | +0.222 | +0.048 |
| <X5X6> | -1.27 | +0.173 | +0.007 |
| <Z7X0> | +1.20 | +0.001 | +0.102 |
| <X6Z7> | -1.14 | +0.003 | -0.081 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

