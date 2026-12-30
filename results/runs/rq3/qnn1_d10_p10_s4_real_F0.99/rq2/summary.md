# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.481, "acc_original": 0.962}, "6": {"acc_reconstruction": 0.684, "acc_original": 0.962}, "7": {"acc_reconstruction": 0.946, "acc_original": 0.962}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.563 | 0.649 | 0.792 | 0.866 | 0.931 | 0.976 |
| Shadow, input state, Z only + IF  [ablation] | 0.569 | 0.694 | 0.829 | 0.887 | 0.912 | 0.921 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.595 | 0.673 | 0.787 | 0.890 | 0.898 | 0.950 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.504 | 0.531 | 0.593 | 0.739 | 0.933 | 0.975 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 | 0.575 | 0.712 | 0.854 | 0.911 | 0.943 |
| QAE++ full score [as designed: clean training set] | 0.514 | 0.525 | 0.581 | 0.698 | 0.798 | 0.843 |
| QAE++ fidelity only [as designed: clean training set] | 0.500 | 0.511 | 0.517 | 0.511 | 0.513 | 0.514 |
| QAE++ full score [poisoned training set] | 0.504 | 0.535 | 0.584 | 0.711 | 0.821 | 0.876 |
| QAE++ fidelity only [poisoned training set] | 0.498 | 0.501 | 0.494 | 0.493 | 0.493 | 0.493 |
| QAE++ full score [trusted set only] | 0.585 | 0.628 | 0.679 | 0.784 | 0.862 | 0.897 |
| QAE++ fidelity only [trusted set only] | 0.601 | 0.685 | 0.736 | 0.752 | 0.757 | 0.760 |
| QSentry-ICA (best d,K) | 0.531 | 0.641 | 0.730 | 0.797 | 0.817 | 0.834 |
| QSentry-PCA (best d,K) | 0.523 | 0.414 | 0.709 | 0.737 | 0.765 | 0.764 |
| Spectral signature | 0.497 | 0.501 | 0.522 | 0.533 | 0.521 | 0.524 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.12 | 0.17 / 0.33 | 0.35 / 0.53 | 0.46 / 0.64 | 0.65 / 0.74 | 0.87 / 0.85 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.14 | 0.22 / 0.37 | 0.40 / 0.53 | 0.53 / 0.71 | 0.60 / 0.74 | 0.61 / 0.77 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.13 / 0.23 | 0.20 / 0.34 | 0.35 / 0.53 | 0.53 / 0.69 | 0.50 / 0.69 | 0.71 / 0.81 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.05 / 0.11 | 0.09 / 0.12 | 0.21 / 0.40 | 0.65 / 0.79 | 0.88 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.08 | 0.09 / 0.21 | 0.20 / 0.28 | 0.41 / 0.59 | 0.54 / 0.75 | 0.68 / 0.80 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.07 | 0.05 / 0.12 | 0.07 / 0.14 | 0.10 / 0.19 | 0.17 / 0.20 | 0.19 / 0.37 |
| QAE++ fidelity only [as designed: clean training set] | 0.06 / 0.05 | 0.06 / 0.09 | 0.05 / 0.10 | 0.05 / 0.07 | 0.05 / 0.08 | 0.05 / 0.09 |
| QAE++ full score [poisoned training set] | 0.06 / 0.08 | 0.05 / 0.10 | 0.06 / 0.13 | 0.13 / 0.20 | 0.24 / 0.23 | 0.35 / 0.38 |
| QAE++ fidelity only [poisoned training set] | 0.06 / 0.04 | 0.06 / 0.09 | 0.05 / 0.09 | 0.05 / 0.05 | 0.05 / 0.07 | 0.05 / 0.07 |
| QAE++ full score [trusted set only] | 0.06 / 0.11 | 0.06 / 0.12 | 0.09 / 0.10 | 0.15 / 0.24 | 0.24 / 0.38 | 0.31 / 0.56 |
| QAE++ fidelity only [trusted set only] | 0.15 / 0.27 | 0.25 / 0.35 | 0.32 / 0.44 | 0.34 / 0.47 | 0.36 / 0.49 | 0.36 / 0.48 |
| QSentry-ICA (best d,K) | 0.05 / 0.39 | 0.11 / 0.48 | 0.27 / 0.55 | 0.41 / 0.62 | 0.50 / 0.67 | 0.56 / 0.69 |
| QSentry-PCA (best d,K) | 0.05 / 0.39 | 0.03 / 0.30 | 0.22 / 0.51 | 0.34 / 0.57 | 0.39 / 0.61 | 0.42 / 0.61 |
| Spectral signature | 0.04 / 0.35 | 0.05 / 0.35 | 0.06 / 0.36 | 0.07 / 0.38 | 0.07 / 0.37 | 0.08 / 0.38 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.598 ± 0.064 | 0.718 ± 0.049 | 0.820 ± 0.074 | 0.880 ± 0.048 | 0.927 ± 0.027 | 0.981 ± 0.007 |
| Shadow, input state, Z only + IF  [ablation] | 0.585 ± 0.037 | 0.668 ± 0.071 | 0.840 ± 0.051 | 0.897 ± 0.034 | 0.910 ± 0.036 | 0.933 ± 0.026 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.655 ± 0.068 | 0.725 ± 0.061 | 0.798 ± 0.072 | 0.912 ± 0.033 | 0.899 ± 0.064 | 0.958 ± 0.019 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.527 ± 0.081 | 0.504 ± 0.096 | 0.619 ± 0.049 | 0.739 ± 0.047 | 0.947 ± 0.025 | 0.975 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 ± 0.030 | 0.520 ± 0.030 | 0.721 ± 0.053 | 0.839 ± 0.040 | 0.896 ± 0.029 | 0.920 ± 0.011 |
| QAE++ full score [as designed: clean training set] | 0.452 ± 0.036 | 0.501 ± 0.074 | 0.536 ± 0.044 | 0.730 ± 0.045 | 0.854 ± 0.023 | 0.886 ± 0.024 |
| QAE++ fidelity only [as designed: clean training set] | 0.505 ± 0.019 | 0.501 ± 0.040 | 0.478 ± 0.032 | 0.485 ± 0.038 | 0.491 ± 0.053 | 0.492 ± 0.056 |
| QAE++ full score [poisoned training set] | 0.508 ± 0.055 | 0.515 ± 0.040 | 0.547 ± 0.034 | 0.733 ± 0.029 | 0.886 ± 0.017 | 0.914 ± 0.028 |
| QAE++ fidelity only [poisoned training set] | 0.490 ± 0.014 | 0.490 ± 0.040 | 0.455 ± 0.032 | 0.469 ± 0.067 | 0.466 ± 0.052 | 0.467 ± 0.057 |
| QAE++ full score [trusted set only] | 0.563 ± 0.080 | 0.623 ± 0.043 | 0.688 ± 0.051 | 0.808 ± 0.043 | 0.902 ± 0.013 | 0.923 ± 0.016 |
| QAE++ fidelity only [trusted set only] | 0.612 ± 0.056 | 0.692 ± 0.075 | 0.737 ± 0.092 | 0.773 ± 0.062 | 0.762 ± 0.071 | 0.770 ± 0.064 |
| QSentry-ICA (best d,K) | 0.597 ± 0.044 | 0.598 ± 0.054 | 0.669 ± 0.084 | 0.758 ± 0.070 | 0.802 ± 0.097 | 0.833 ± 0.047 |
| QSentry-PCA (best d,K) | 0.576 ± 0.085 | 0.560 ± 0.090 | 0.645 ± 0.084 | 0.721 ± 0.091 | 0.838 ± 0.047 | 0.822 ± 0.074 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +1.92 | -0.001 | +0.038 |
| <Z5Z6> | +1.88 | -0.216 | +0.380 |
| <Z5> | +1.33 | -0.079 | +0.176 |
| <X4> | -1.28 | +0.224 | +0.062 |
| <X3X4> | -1.27 | +0.222 | +0.065 |
| <Z4Z5> | -1.21 | -0.669 | -0.904 |
| <X1> | +1.20 | +0.160 | +0.326 |
| <X4Z5> | +1.04 | -0.096 | +0.004 |
| <X3Z4> | -1.02 | -0.020 | -0.171 |
| <Z4> | -1.01 | -0.040 | -0.187 |
| <X6Z7> | -0.93 | +0.003 | -0.045 |
| <X1Z2> | -0.91 | +0.051 | -0.035 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

