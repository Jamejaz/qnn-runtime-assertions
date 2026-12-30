# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.691, "acc_original": 0.987}, "6": {"acc_reconstruction": 0.818, "acc_original": 0.987}, "7": {"acc_reconstruction": 0.862, "acc_original": 0.987}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.552 | 0.637 | 0.769 | 0.893 | 0.957 | 0.986 |
| Shadow, input state, Z only + IF  [ablation] | 0.554 | 0.679 | 0.790 | 0.903 | 0.909 | 0.916 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.577 | 0.678 | 0.804 | 0.897 | 0.921 | 0.943 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.497 | 0.520 | 0.637 | 0.796 | 0.927 | 0.967 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.561 | 0.669 | 0.806 | 0.880 | 0.905 |
| QAE++ full score [as designed: clean training set] | 0.629 | 0.689 | 0.761 | 0.872 | 0.922 | 0.941 |
| QAE++ fidelity only [as designed: clean training set] | 0.643 | 0.727 | 0.779 | 0.803 | 0.809 | 0.811 |
| QAE++ full score [poisoned training set] | 0.626 | 0.672 | 0.739 | 0.846 | 0.896 | 0.913 |
| QAE++ fidelity only [poisoned training set] | 0.643 | 0.725 | 0.768 | 0.793 | 0.798 | 0.800 |
| QAE++ full score [trusted set only] | 0.601 | 0.657 | 0.731 | 0.821 | 0.854 | 0.864 |
| QAE++ fidelity only [trusted set only] | 0.612 | 0.711 | 0.785 | 0.830 | 0.841 | 0.846 |
| QSentry-ICA (best d,K) | 0.510 | 0.512 | 0.611 | 0.649 | 0.660 | 0.710 |
| QSentry-PCA (best d,K) | 0.522 | 0.566 | 0.613 | 0.601 | 0.618 | 0.626 |
| Spectral signature | 0.495 | 0.516 | 0.579 | 0.666 | 0.720 | 0.737 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.12 / 0.29 | 0.29 / 0.53 | 0.55 / 0.66 | 0.78 / 0.83 | 0.93 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.11 | 0.20 / 0.42 | 0.33 / 0.48 | 0.57 / 0.73 | 0.56 / 0.74 | 0.60 / 0.72 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.14 | 0.18 / 0.28 | 0.35 / 0.51 | 0.55 / 0.59 | 0.61 / 0.74 | 0.67 / 0.79 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.13 | 0.06 / 0.11 | 0.13 / 0.26 | 0.32 / 0.47 | 0.65 / 0.73 | 0.78 / 0.84 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.18 | 0.08 / 0.22 | 0.16 / 0.27 | 0.28 / 0.44 | 0.45 / 0.61 | 0.53 / 0.73 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.19 | 0.08 / 0.14 | 0.12 / 0.32 | 0.35 / 0.47 | 0.61 / 0.78 | 0.73 / 0.80 |
| QAE++ fidelity only [as designed: clean training set] | 0.15 / 0.18 | 0.22 / 0.31 | 0.28 / 0.36 | 0.32 / 0.53 | 0.33 / 0.53 | 0.34 / 0.56 |
| QAE++ full score [poisoned training set] | 0.08 / 0.20 | 0.07 / 0.10 | 0.12 / 0.26 | 0.26 / 0.46 | 0.44 / 0.74 | 0.56 / 0.76 |
| QAE++ fidelity only [poisoned training set] | 0.15 / 0.19 | 0.24 / 0.40 | 0.31 / 0.51 | 0.36 / 0.57 | 0.38 / 0.57 | 0.38 / 0.57 |
| QAE++ full score [trusted set only] | 0.06 / 0.23 | 0.07 / 0.09 | 0.09 / 0.21 | 0.19 / 0.29 | 0.33 / 0.63 | 0.41 / 0.69 |
| QAE++ fidelity only [trusted set only] | 0.16 / 0.25 | 0.24 / 0.41 | 0.34 / 0.55 | 0.43 / 0.61 | 0.44 / 0.64 | 0.45 / 0.64 |
| QSentry-ICA (best d,K) | 0.05 / 0.38 | 0.07 / 0.38 | 0.07 / 0.46 | 0.06 / 0.50 | 0.03 / 0.51 | 0.35 / 0.50 |
| QSentry-PCA (best d,K) | 0.05 / 0.39 | 0.08 / 0.42 | 0.16 / 0.43 | 0.28 / 0.44 | 0.34 / 0.47 | 0.37 / 0.49 |
| Spectral signature | 0.04 / 0.34 | 0.06 / 0.36 | 0.11 / 0.42 | 0.19 / 0.49 | 0.27 / 0.54 | 0.31 / 0.55 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.572 ± 0.091 | 0.647 ± 0.047 | 0.803 ± 0.042 | 0.910 ± 0.027 | 0.968 ± 0.022 | 0.989 ± 0.006 |
| Shadow, input state, Z only + IF  [ablation] | 0.569 ± 0.045 | 0.713 ± 0.059 | 0.803 ± 0.048 | 0.933 ± 0.029 | 0.937 ± 0.025 | 0.937 ± 0.018 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.601 ± 0.049 | 0.682 ± 0.055 | 0.807 ± 0.037 | 0.878 ± 0.044 | 0.905 ± 0.020 | 0.939 ± 0.021 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 ± 0.074 | 0.471 ± 0.045 | 0.658 ± 0.054 | 0.805 ± 0.065 | 0.914 ± 0.054 | 0.962 ± 0.015 |
| Readout (Z, model output) + IF  [reference-set control] | 0.577 ± 0.060 | 0.586 ± 0.062 | 0.662 ± 0.055 | 0.762 ± 0.030 | 0.856 ± 0.012 | 0.882 ± 0.011 |
| QAE++ full score [as designed: clean training set] | 0.661 ± 0.082 | 0.655 ± 0.038 | 0.763 ± 0.044 | 0.849 ± 0.034 | 0.910 ± 0.025 | 0.938 ± 0.018 |
| QAE++ fidelity only [as designed: clean training set] | 0.644 ± 0.047 | 0.718 ± 0.047 | 0.769 ± 0.034 | 0.796 ± 0.038 | 0.812 ± 0.030 | 0.805 ± 0.038 |
| QAE++ full score [poisoned training set] | 0.640 ± 0.061 | 0.690 ± 0.040 | 0.747 ± 0.035 | 0.870 ± 0.022 | 0.912 ± 0.037 | 0.914 ± 0.027 |
| QAE++ fidelity only [poisoned training set] | 0.633 ± 0.054 | 0.705 ± 0.043 | 0.769 ± 0.052 | 0.789 ± 0.054 | 0.794 ± 0.036 | 0.793 ± 0.044 |
| QAE++ full score [trusted set only] | 0.613 ± 0.057 | 0.621 ± 0.039 | 0.711 ± 0.074 | 0.823 ± 0.027 | 0.845 ± 0.018 | 0.861 ± 0.019 |
| QAE++ fidelity only [trusted set only] | 0.611 ± 0.030 | 0.684 ± 0.066 | 0.772 ± 0.061 | 0.818 ± 0.020 | 0.827 ± 0.033 | 0.830 ± 0.029 |
| QSentry-ICA (best d,K) | 0.560 ± 0.067 | 0.614 ± 0.045 | 0.633 ± 0.056 | 0.660 ± 0.046 | 0.681 ± 0.024 | 0.708 ± 0.038 |
| QSentry-PCA (best d,K) | 0.539 ± 0.066 | 0.591 ± 0.027 | 0.584 ± 0.067 | 0.629 ± 0.072 | 0.628 ± 0.065 | 0.662 ± 0.073 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -3.68 | -0.001 | -0.099 |
| <X3X4> | -1.97 | +0.222 | -0.027 |
| <Z5Z6> | +1.90 | -0.216 | +0.367 |
| <Z7X0> | -1.82 | +0.001 | -0.126 |
| <X4> | -1.68 | +0.224 | +0.006 |
| <Z4X5> | -1.59 | -0.031 | -0.160 |
| <X5Z6> | +1.36 | +0.029 | +0.134 |
| <Z0X1> | +1.13 | -0.053 | +0.075 |
| <X3Z4> | -1.13 | -0.020 | -0.183 |
| <Z5> | +1.13 | -0.079 | +0.134 |
| <Z4Z5> | -1.03 | -0.669 | -0.867 |
| <X0> | -1.00 | +0.329 | +0.170 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

