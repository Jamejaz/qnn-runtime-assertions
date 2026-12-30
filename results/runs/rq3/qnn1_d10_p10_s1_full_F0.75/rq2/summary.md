# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.906, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.837, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.984, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.556 | 0.663 | 0.887 | 0.986 | 1.000 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.574 | 0.736 | 0.891 | 0.958 | 0.978 | 0.979 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.590 | 0.738 | 0.913 | 0.988 | 0.999 | 0.994 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 | 0.527 | 0.617 | 0.801 | 0.937 | 0.984 |
| Readout (Z, model output) + IF  [reference-set control] | 0.501 | 0.562 | 0.651 | 0.778 | 0.842 | 0.868 |
| QAE++ full score [as designed: clean training set] | 0.645 | 0.717 | 0.819 | 0.924 | 0.957 | 0.970 |
| QAE++ fidelity only [as designed: clean training set] | 0.669 | 0.813 | 0.913 | 0.951 | 0.960 | 0.962 |
| QAE++ full score [poisoned training set] | 0.579 | 0.624 | 0.692 | 0.790 | 0.834 | 0.854 |
| QAE++ fidelity only [poisoned training set] | 0.602 | 0.692 | 0.787 | 0.834 | 0.849 | 0.856 |
| QAE++ full score [trusted set only] | 0.635 | 0.699 | 0.788 | 0.866 | 0.895 | 0.904 |
| QAE++ fidelity only [trusted set only] | 0.673 | 0.797 | 0.879 | 0.910 | 0.919 | 0.922 |
| QSentry-ICA (best d,K) | 0.530 | 0.526 | 0.609 | 0.728 | 0.792 | 0.606 |
| QSentry-PCA (best d,K) | 0.486 | 0.555 | 0.631 | 0.679 | 0.662 | 0.694 |
| Spectral signature | 0.502 | 0.486 | 0.487 | 0.448 | 0.432 | 0.425 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.21 / 0.34 | 0.56 / 0.69 | 0.92 / 0.88 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.10 | 0.28 / 0.46 | 0.52 / 0.70 | 0.77 / 0.83 | 0.89 / 0.87 | 0.90 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.20 | 0.25 / 0.38 | 0.59 / 0.73 | 0.94 / 0.90 | 1.00 / 0.93 | 0.99 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.12 | 0.06 / 0.08 | 0.13 / 0.24 | 0.33 / 0.52 | 0.68 / 0.78 | 0.91 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.06 | 0.07 / 0.19 | 0.14 / 0.33 | 0.28 / 0.52 | 0.36 / 0.63 | 0.44 / 0.66 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.06 | 0.08 / 0.22 | 0.14 / 0.21 | 0.35 / 0.63 | 0.64 / 0.84 | 0.82 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.22 / 0.33 | 0.36 / 0.56 | 0.52 / 0.73 | 0.67 / 0.82 | 0.68 / 0.85 | 0.70 / 0.85 |
| QAE++ full score [poisoned training set] | 0.06 / 0.10 | 0.07 / 0.08 | 0.08 / 0.17 | 0.13 / 0.31 | 0.20 / 0.48 | 0.25 / 0.49 |
| QAE++ fidelity only [poisoned training set] | 0.11 / 0.11 | 0.18 / 0.27 | 0.25 / 0.36 | 0.29 / 0.35 | 0.28 / 0.42 | 0.29 / 0.44 |
| QAE++ full score [trusted set only] | 0.06 / 0.07 | 0.08 / 0.11 | 0.11 / 0.09 | 0.20 / 0.52 | 0.37 / 0.62 | 0.44 / 0.62 |
| QAE++ fidelity only [trusted set only] | 0.19 / 0.22 | 0.34 / 0.38 | 0.46 / 0.59 | 0.50 / 0.62 | 0.52 / 0.65 | 0.52 / 0.63 |
| QSentry-ICA (best d,K) | 0.07 / 0.39 | 0.06 / 0.40 | 0.08 / 0.45 | 0.16 / 0.55 | 0.20 / 0.62 | 0.40 / 0.52 |
| QSentry-PCA (best d,K) | 0.05 / 0.36 | 0.09 / 0.36 | 0.25 / 0.46 | 0.36 / 0.50 | 0.39 / 0.52 | 0.40 / 0.53 |
| Spectral signature | 0.05 / 0.36 | 0.03 / 0.34 | 0.04 / 0.34 | 0.03 / 0.31 | 0.02 / 0.30 | 0.02 / 0.29 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.517 ± 0.045 | 0.647 ± 0.075 | 0.910 ± 0.028 | 0.991 ± 0.003 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.554 ± 0.041 | 0.730 ± 0.071 | 0.913 ± 0.039 | 0.957 ± 0.018 | 0.973 ± 0.004 | 0.974 ± 0.004 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.570 ± 0.060 | 0.697 ± 0.083 | 0.915 ± 0.019 | 0.982 ± 0.011 | 0.998 ± 0.002 | 0.992 ± 0.002 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.532 ± 0.072 | 0.499 ± 0.064 | 0.585 ± 0.068 | 0.782 ± 0.034 | 0.938 ± 0.027 | 0.987 ± 0.005 |
| Readout (Z, model output) + IF  [reference-set control] | 0.490 ± 0.042 | 0.551 ± 0.068 | 0.691 ± 0.049 | 0.737 ± 0.085 | 0.794 ± 0.051 | 0.832 ± 0.049 |
| QAE++ full score [as designed: clean training set] | 0.670 ± 0.061 | 0.710 ± 0.054 | 0.868 ± 0.033 | 0.930 ± 0.012 | 0.967 ± 0.002 | 0.975 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.678 ± 0.029 | 0.820 ± 0.044 | 0.917 ± 0.026 | 0.952 ± 0.009 | 0.959 ± 0.014 | 0.964 ± 0.011 |
| QAE++ full score [poisoned training set] | 0.591 ± 0.073 | 0.579 ± 0.035 | 0.711 ± 0.069 | 0.798 ± 0.010 | 0.843 ± 0.029 | 0.855 ± 0.029 |
| QAE++ fidelity only [poisoned training set] | 0.588 ± 0.030 | 0.676 ± 0.034 | 0.775 ± 0.024 | 0.809 ± 0.027 | 0.844 ± 0.030 | 0.843 ± 0.026 |
| QAE++ full score [trusted set only] | 0.653 ± 0.036 | 0.654 ± 0.011 | 0.794 ± 0.054 | 0.873 ± 0.014 | 0.900 ± 0.023 | 0.906 ± 0.022 |
| QAE++ fidelity only [trusted set only] | 0.661 ± 0.019 | 0.772 ± 0.028 | 0.882 ± 0.020 | 0.909 ± 0.023 | 0.921 ± 0.021 | 0.921 ± 0.018 |
| QSentry-ICA (best d,K) | 0.582 ± 0.070 | 0.593 ± 0.037 | 0.618 ± 0.055 | 0.698 ± 0.067 | 0.745 ± 0.076 | 0.712 ± 0.095 |
| QSentry-PCA (best d,K) | 0.579 ± 0.075 | 0.598 ± 0.059 | 0.620 ± 0.024 | 0.582 ± 0.167 | 0.623 ± 0.088 | 0.636 ± 0.195 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +7.99 | -0.001 | +0.183 |
| <Z3Y4> | -5.39 | +0.000 | -0.158 |
| <Y1Z2> | +5.09 | +0.000 | +0.188 |
| <Z4X5> | -3.70 | -0.031 | -0.263 |
| <Y1X2> | -3.54 | +0.000 | -0.050 |
| <X6Z7> | -3.33 | +0.003 | -0.180 |
| <X3Y4> | +3.32 | +0.000 | +0.119 |
| <X2Z3> | +3.12 | +0.009 | +0.177 |
| <Z3> | +3.00 | +0.012 | +0.211 |
| <Y2Z3> | -2.97 | +0.000 | -0.066 |
| <X2Y3> | +2.95 | +0.000 | +0.081 |
| <Y3> | +2.86 | +0.000 | +0.075 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

