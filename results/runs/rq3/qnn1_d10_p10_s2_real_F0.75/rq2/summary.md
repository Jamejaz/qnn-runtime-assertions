# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.543, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.722, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.797, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.590 | 0.710 | 0.893 | 0.985 | 0.996 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 | 0.709 | 0.866 | 0.965 | 0.975 | 0.986 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.613 | 0.764 | 0.942 | 0.988 | 0.993 | 0.995 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.499 | 0.505 | 0.583 | 0.718 | 0.930 | 0.977 |
| Readout (Z, model output) + IF  [reference-set control] | 0.501 | 0.572 | 0.681 | 0.851 | 0.892 | 0.910 |
| QAE++ full score [as designed: clean training set] | 0.681 | 0.724 | 0.777 | 0.858 | 0.896 | 0.918 |
| QAE++ fidelity only [as designed: clean training set] | 0.706 | 0.823 | 0.883 | 0.912 | 0.917 | 0.919 |
| QAE++ full score [poisoned training set] | 0.494 | 0.495 | 0.516 | 0.544 | 0.574 | 0.595 |
| QAE++ fidelity only [poisoned training set] | 0.494 | 0.501 | 0.498 | 0.496 | 0.498 | 0.497 |
| QAE++ full score [trusted set only] | 0.670 | 0.725 | 0.802 | 0.887 | 0.925 | 0.939 |
| QAE++ fidelity only [trusted set only] | 0.698 | 0.843 | 0.931 | 0.964 | 0.973 | 0.974 |
| QSentry-ICA (best d,K) | 0.594 | 0.688 | 0.813 | 0.878 | 0.905 | 0.910 |
| QSentry-PCA (best d,K) | 0.525 | 0.681 | 0.792 | 0.848 | 0.863 | 0.871 |
| Spectral signature | 0.493 | 0.566 | 0.643 | 0.706 | 0.732 | 0.741 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.09 / 0.15 | 0.19 / 0.39 | 0.57 / 0.72 | 0.93 / 0.91 | 0.99 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.11 | 0.21 / 0.44 | 0.48 / 0.62 | 0.84 / 0.84 | 0.88 / 0.86 | 0.94 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.12 / 0.17 | 0.27 / 0.41 | 0.72 / 0.79 | 0.94 / 0.92 | 0.97 / 0.92 | 0.99 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.10 | 0.06 / 0.11 | 0.10 / 0.15 | 0.20 / 0.42 | 0.64 / 0.75 | 0.86 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.05 | 0.08 / 0.13 | 0.19 / 0.34 | 0.45 / 0.61 | 0.55 / 0.71 | 0.60 / 0.74 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.33 | 0.09 / 0.15 | 0.13 / 0.21 | 0.21 / 0.40 | 0.29 / 0.37 | 0.39 / 0.61 |
| QAE++ fidelity only [as designed: clean training set] | 0.21 / 0.26 | 0.36 / 0.47 | 0.47 / 0.57 | 0.55 / 0.71 | 0.58 / 0.72 | 0.58 / 0.73 |
| QAE++ full score [poisoned training set] | 0.04 / 0.10 | 0.04 / 0.05 | 0.05 / 0.14 | 0.07 / 0.10 | 0.07 / 0.20 | 0.07 / 0.05 |
| QAE++ fidelity only [poisoned training set] | 0.04 / 0.04 | 0.02 / 0.03 | 0.00 / 0.01 | 0.00 / 0.01 | 0.00 / 0.01 | 0.00 / 0.00 |
| QAE++ full score [trusted set only] | 0.07 / 0.08 | 0.08 / 0.12 | 0.10 / 0.19 | 0.17 / 0.30 | 0.26 / 0.75 | 0.39 / 0.85 |
| QAE++ fidelity only [trusted set only] | 0.27 / 0.38 | 0.44 / 0.62 | 0.67 / 0.78 | 0.78 / 0.84 | 0.83 / 0.85 | 0.84 / 0.85 |
| QSentry-ICA (best d,K) | 0.09 / 0.44 | 0.18 / 0.51 | 0.33 / 0.63 | 0.62 / 0.73 | 0.69 / 0.76 | 0.72 / 0.78 |
| QSentry-PCA (best d,K) | 0.05 / 0.39 | 0.17 / 0.50 | 0.35 / 0.61 | 0.49 / 0.67 | 0.54 / 0.69 | 0.55 / 0.70 |
| Spectral signature | 0.04 / 0.35 | 0.11 / 0.41 | 0.20 / 0.46 | 0.28 / 0.52 | 0.34 / 0.55 | 0.34 / 0.55 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.645 ± 0.059 | 0.761 ± 0.064 | 0.917 ± 0.026 | 0.983 ± 0.013 | 0.997 ± 0.002 | 0.999 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 ± 0.073 | 0.727 ± 0.056 | 0.875 ± 0.041 | 0.969 ± 0.033 | 0.980 ± 0.018 | 0.991 ± 0.007 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.618 ± 0.064 | 0.789 ± 0.064 | 0.950 ± 0.024 | 0.988 ± 0.007 | 0.992 ± 0.011 | 0.996 ± 0.003 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.525 ± 0.057 | 0.446 ± 0.061 | 0.588 ± 0.055 | 0.720 ± 0.024 | 0.920 ± 0.016 | 0.973 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.509 ± 0.067 | 0.574 ± 0.042 | 0.746 ± 0.041 | 0.867 ± 0.068 | 0.902 ± 0.046 | 0.920 ± 0.048 |
| QAE++ full score [as designed: clean training set] | 0.681 ± 0.028 | 0.712 ± 0.036 | 0.779 ± 0.039 | 0.859 ± 0.011 | 0.917 ± 0.017 | 0.924 ± 0.017 |
| QAE++ fidelity only [as designed: clean training set] | 0.689 ± 0.049 | 0.808 ± 0.047 | 0.878 ± 0.028 | 0.907 ± 0.021 | 0.913 ± 0.023 | 0.914 ± 0.023 |
| QAE++ full score [poisoned training set] | 0.477 ± 0.046 | 0.473 ± 0.045 | 0.473 ± 0.039 | 0.546 ± 0.058 | 0.615 ± 0.042 | 0.614 ± 0.050 |
| QAE++ fidelity only [poisoned training set] | 0.502 ± 0.026 | 0.492 ± 0.021 | 0.494 ± 0.020 | 0.504 ± 0.025 | 0.496 ± 0.023 | 0.501 ± 0.025 |
| QAE++ full score [trusted set only] | 0.633 ± 0.054 | 0.701 ± 0.029 | 0.809 ± 0.033 | 0.889 ± 0.021 | 0.945 ± 0.013 | 0.966 ± 0.007 |
| QAE++ fidelity only [trusted set only] | 0.666 ± 0.031 | 0.810 ± 0.016 | 0.928 ± 0.030 | 0.954 ± 0.012 | 0.967 ± 0.010 | 0.970 ± 0.009 |
| QSentry-ICA (best d,K) | 0.618 ± 0.033 | 0.604 ± 0.028 | 0.758 ± 0.080 | 0.790 ± 0.066 | 0.816 ± 0.047 | 0.869 ± 0.024 |
| QSentry-PCA (best d,K) | 0.578 ± 0.061 | 0.574 ± 0.048 | 0.736 ± 0.105 | 0.803 ± 0.097 | 0.789 ± 0.040 | 0.813 ± 0.062 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.993.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +3.37 | -0.001 | +0.139 |
| <X3X4> | -3.17 | +0.222 | -0.183 |
| <X7> | -2.99 | +0.818 | +0.602 |
| <X4> | -2.91 | +0.224 | -0.150 |
| <X5Z6> | +2.58 | +0.029 | +0.185 |
| <Z0X1> | +2.24 | -0.053 | +0.173 |
| <X6Z7> | +2.19 | +0.003 | +0.150 |
| <Z3> | -2.04 | +0.012 | -0.146 |
| <Z3Z4> | +2.01 | +0.016 | +0.149 |
| <Z5Z6> | +2.01 | -0.216 | +0.343 |
| <X3> | -1.81 | +0.848 | +0.721 |
| <X5X6> | -1.67 | +0.173 | -0.019 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

