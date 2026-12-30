# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.897, "acc_original": 0.952}, "6": {"acc_reconstruction": 0.745, "acc_original": 0.952}, "7": {"acc_reconstruction": 0.938, "acc_original": 0.952}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.541 | 0.655 | 0.771 | 0.903 | 0.949 | 0.974 |
| Shadow, input state, Z only + IF  [ablation] | 0.585 | 0.713 | 0.813 | 0.898 | 0.932 | 0.945 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.566 | 0.692 | 0.843 | 0.913 | 0.961 | 0.958 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 | 0.515 | 0.598 | 0.762 | 0.907 | 0.965 |
| Readout (Z, model output) + IF  [reference-set control] | 0.539 | 0.610 | 0.776 | 0.917 | 0.967 | 0.968 |
| QAE++ full score [as designed: clean training set] | 0.381 | 0.357 | 0.386 | 0.468 | 0.582 | 0.666 |
| QAE++ fidelity only [as designed: clean training set] | 0.354 | 0.271 | 0.224 | 0.210 | 0.202 | 0.199 |
| QAE++ full score [poisoned training set] | 0.414 | 0.373 | 0.394 | 0.498 | 0.608 | 0.684 |
| QAE++ fidelity only [poisoned training set] | 0.375 | 0.289 | 0.238 | 0.222 | 0.216 | 0.214 |
| QAE++ full score [trusted set only] | 0.581 | 0.617 | 0.681 | 0.807 | 0.901 | 0.937 |
| QAE++ fidelity only [trusted set only] | 0.587 | 0.665 | 0.719 | 0.753 | 0.760 | 0.764 |
| QSentry-ICA (best d,K) | 0.609 | 0.693 | 0.869 | 0.932 | 0.964 | 0.969 |
| QSentry-PCA (best d,K) | 0.582 | 0.658 | 0.831 | 0.892 | 0.915 | 0.915 |
| Spectral signature | 0.511 | 0.555 | 0.648 | 0.711 | 0.732 | 0.738 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.06 / 0.13 | 0.15 / 0.28 | 0.33 / 0.46 | 0.58 / 0.67 | 0.70 / 0.79 | 0.84 / 0.86 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.13 | 0.25 / 0.40 | 0.35 / 0.53 | 0.55 / 0.71 | 0.67 / 0.78 | 0.69 / 0.80 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.17 | 0.21 / 0.29 | 0.42 / 0.54 | 0.58 / 0.68 | 0.78 / 0.84 | 0.75 / 0.82 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.10 | 0.05 / 0.11 | 0.10 / 0.20 | 0.24 / 0.39 | 0.54 / 0.68 | 0.79 / 0.83 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.16 | 0.12 / 0.14 | 0.29 / 0.43 | 0.66 / 0.76 | 0.84 / 0.86 | 0.84 / 0.86 |
| QAE++ full score [as designed: clean training set] | 0.04 / 0.07 | 0.04 / 0.05 | 0.03 / 0.11 | 0.03 / 0.08 | 0.05 / 0.29 | 0.07 / 0.28 |
| QAE++ fidelity only [as designed: clean training set] | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [poisoned training set] | 0.05 / 0.12 | 0.04 / 0.06 | 0.03 / 0.06 | 0.07 / 0.17 | 0.16 / 0.40 | 0.30 / 0.52 |
| QAE++ fidelity only [poisoned training set] | 0.01 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [trusted set only] | 0.06 / 0.12 | 0.06 / 0.15 | 0.08 / 0.17 | 0.16 / 0.34 | 0.44 / 0.68 | 0.67 / 0.81 |
| QAE++ fidelity only [trusted set only] | 0.11 / 0.22 | 0.15 / 0.16 | 0.18 / 0.19 | 0.21 / 0.26 | 0.22 / 0.27 | 0.22 / 0.27 |
| QSentry-ICA (best d,K) | 0.09 / 0.45 | 0.18 / 0.49 | 0.41 / 0.68 | 0.58 / 0.77 | 0.79 / 0.84 | 0.82 / 0.86 |
| QSentry-PCA (best d,K) | 0.08 / 0.43 | 0.12 / 0.50 | 0.43 / 0.64 | 0.63 / 0.73 | 0.69 / 0.76 | 0.70 / 0.77 |
| Spectral signature | 0.05 / 0.37 | 0.09 / 0.40 | 0.20 / 0.48 | 0.33 / 0.53 | 0.41 / 0.54 | 0.43 / 0.54 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.552 ± 0.045 | 0.649 ± 0.067 | 0.781 ± 0.063 | 0.924 ± 0.036 | 0.953 ± 0.020 | 0.978 ± 0.005 |
| Shadow, input state, Z only + IF  [ablation] | 0.584 ± 0.058 | 0.720 ± 0.081 | 0.832 ± 0.042 | 0.899 ± 0.021 | 0.930 ± 0.013 | 0.943 ± 0.013 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.564 ± 0.040 | 0.647 ± 0.069 | 0.843 ± 0.037 | 0.931 ± 0.017 | 0.962 ± 0.016 | 0.958 ± 0.014 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.528 ± 0.068 | 0.506 ± 0.088 | 0.637 ± 0.054 | 0.795 ± 0.043 | 0.887 ± 0.036 | 0.964 ± 0.021 |
| Readout (Z, model output) + IF  [reference-set control] | 0.553 ± 0.083 | 0.630 ± 0.068 | 0.782 ± 0.060 | 0.921 ± 0.042 | 0.977 ± 0.009 | 0.977 ± 0.011 |
| QAE++ full score [as designed: clean training set] | 0.421 ± 0.047 | 0.375 ± 0.062 | 0.383 ± 0.072 | 0.398 ± 0.049 | 0.589 ± 0.108 | 0.679 ± 0.082 |
| QAE++ fidelity only [as designed: clean training set] | 0.377 ± 0.041 | 0.274 ± 0.028 | 0.220 ± 0.041 | 0.185 ± 0.058 | 0.180 ± 0.059 | 0.175 ± 0.056 |
| QAE++ full score [poisoned training set] | 0.438 ± 0.053 | 0.425 ± 0.022 | 0.387 ± 0.111 | 0.467 ± 0.069 | 0.628 ± 0.102 | 0.673 ± 0.089 |
| QAE++ fidelity only [poisoned training set] | 0.395 ± 0.043 | 0.288 ± 0.036 | 0.218 ± 0.054 | 0.189 ± 0.069 | 0.190 ± 0.063 | 0.187 ± 0.064 |
| QAE++ full score [trusted set only] | 0.565 ± 0.049 | 0.617 ± 0.065 | 0.675 ± 0.035 | 0.803 ± 0.014 | 0.926 ± 0.021 | 0.947 ± 0.012 |
| QAE++ fidelity only [trusted set only] | 0.590 ± 0.055 | 0.654 ± 0.071 | 0.705 ± 0.041 | 0.738 ± 0.062 | 0.752 ± 0.053 | 0.758 ± 0.047 |
| QSentry-ICA (best d,K) | 0.624 ± 0.052 | 0.717 ± 0.083 | 0.771 ± 0.064 | 0.912 ± 0.023 | 0.879 ± 0.060 | 0.895 ± 0.042 |
| QSentry-PCA (best d,K) | 0.615 ± 0.053 | 0.729 ± 0.049 | 0.534 ± 0.233 | 0.895 ± 0.009 | 0.880 ± 0.043 | 0.877 ± 0.057 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.986.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +12.04 | +0.000 | +0.026 |
| <Y7> | -9.16 | +0.000 | -0.051 |
| <Y4Z5> | +8.71 | +0.000 | +0.015 |
| <Z3Y4> | -5.19 | +0.000 | -0.006 |
| <Z4Y5> | +5.12 | +0.000 | +0.010 |
| <Y2X3> | -3.92 | +0.000 | -0.021 |
| <X2Y3> | +3.88 | +0.000 | +0.019 |
| <Y2> | -3.48 | +0.000 | -0.017 |
| <Y1X2> | -2.88 | +0.000 | -0.016 |
| <X1Y2> | +2.63 | +0.000 | +0.014 |
| <Y1> | -2.44 | +0.000 | -0.026 |
| <Y6> | -2.29 | +0.000 | -0.012 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

