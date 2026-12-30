# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.9, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.914, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.979, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.651 | 0.902 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.569 | 0.737 | 0.906 | 0.972 | 0.985 | 0.984 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.712 | 0.937 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.515 | 0.555 | 0.678 | 0.872 | 0.971 | 0.994 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 | 0.548 | 0.632 | 0.734 | 0.802 | 0.827 |
| QAE++ full score [as designed: clean training set] | 0.841 | 0.880 | 0.916 | 0.971 | 0.981 | 0.985 |
| QAE++ fidelity only [as designed: clean training set] | 0.911 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.758 | 0.819 | 0.851 | 0.936 | 0.959 | 0.971 |
| QAE++ fidelity only [poisoned training set] | 0.820 | 0.967 | 0.997 | 0.999 | 0.999 | 0.999 |
| QAE++ full score [trusted set only] | 0.793 | 0.826 | 0.862 | 0.929 | 0.955 | 0.963 |
| QAE++ fidelity only [trusted set only] | 0.849 | 0.967 | 0.993 | 0.996 | 0.997 | 0.997 |
| QSentry-ICA (best d,K) | 0.525 | 0.588 | 0.639 | 0.797 | 0.829 | 0.846 |
| QSentry-PCA (best d,K) | 0.463 | 0.538 | 0.638 | 0.702 | 0.712 | 0.730 |
| Spectral signature | 0.489 | 0.508 | 0.544 | 0.573 | 0.578 | 0.582 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.13 / 0.20 | 0.60 / 0.72 | 0.99 / 0.91 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.09 | 0.27 / 0.45 | 0.57 / 0.73 | 0.83 / 0.86 | 0.93 / 0.89 | 0.92 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.34 | 0.71 / 0.78 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.10 | 0.07 / 0.13 | 0.16 / 0.30 | 0.49 / 0.62 | 0.84 / 0.85 | 0.99 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.07 | 0.08 / 0.18 | 0.15 / 0.26 | 0.27 / 0.40 | 0.37 / 0.50 | 0.39 / 0.58 |
| QAE++ full score [as designed: clean training set] | 0.12 / 0.59 | 0.13 / 0.23 | 0.22 / 0.51 | 1.00 / 0.93 | 1.00 / 0.84 | 1.00 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.72 / 0.79 | 0.98 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.08 / 0.17 | 0.08 / 0.20 | 0.06 / 0.17 | 0.10 / 0.43 | 0.96 / 0.85 | 1.00 / 0.90 |
| QAE++ fidelity only [poisoned training set] | 0.47 / 0.39 | 0.84 / 0.86 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.88 | 1.00 / 0.89 |
| QAE++ full score [trusted set only] | 0.16 / 0.38 | 0.09 / 0.16 | 0.09 / 0.14 | 0.13 / 0.17 | 0.72 / 0.88 | 0.87 / 0.91 |
| QAE++ fidelity only [trusted set only] | 0.48 / 0.54 | 0.84 / 0.83 | 0.97 / 0.93 | 0.99 / 0.94 | 1.00 / 0.94 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.05 / 0.39 | 0.09 / 0.44 | 0.11 / 0.48 | 0.27 / 0.61 | 0.35 / 0.64 | 0.41 / 0.66 |
| QSentry-PCA (best d,K) | 0.03 / 0.34 | 0.10 / 0.35 | 0.10 / 0.48 | 0.09 / 0.55 | 0.09 / 0.55 | 0.18 / 0.55 |
| Spectral signature | 0.05 / 0.34 | 0.07 / 0.36 | 0.10 / 0.39 | 0.15 / 0.41 | 0.18 / 0.41 | 0.18 / 0.41 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.650 ± 0.058 | 0.933 ± 0.034 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.544 ± 0.076 | 0.712 ± 0.079 | 0.909 ± 0.023 | 0.970 ± 0.011 | 0.986 ± 0.004 | 0.985 ± 0.004 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.714 ± 0.078 | 0.932 ± 0.024 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 ± 0.026 | 0.512 ± 0.050 | 0.650 ± 0.055 | 0.844 ± 0.036 | 0.969 ± 0.015 | 0.997 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.508 ± 0.056 | 0.582 ± 0.022 | 0.666 ± 0.065 | 0.720 ± 0.023 | 0.819 ± 0.045 | 0.851 ± 0.041 |
| QAE++ full score [as designed: clean training set] | 0.829 ± 0.050 | 0.881 ± 0.009 | 0.932 ± 0.007 | 0.974 ± 0.005 | 0.986 ± 0.002 | 0.990 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.889 ± 0.038 | 0.995 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.748 ± 0.037 | 0.815 ± 0.030 | 0.878 ± 0.010 | 0.940 ± 0.003 | 0.971 ± 0.002 | 0.984 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.800 ± 0.055 | 0.959 ± 0.021 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.804 ± 0.020 | 0.837 ± 0.013 | 0.875 ± 0.017 | 0.932 ± 0.004 | 0.974 ± 0.002 | 0.980 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.837 ± 0.056 | 0.963 ± 0.023 | 0.994 ± 0.002 | 0.997 ± 0.001 | 0.998 ± 0.001 | 0.998 ± 0.001 |
| QSentry-ICA (best d,K) | 0.576 ± 0.051 | 0.586 ± 0.047 | 0.662 ± 0.052 | 0.589 ± 0.063 | 0.636 ± 0.117 | 0.665 ± 0.145 |
| QSentry-PCA (best d,K) | 0.592 ± 0.028 | 0.587 ± 0.070 | 0.658 ± 0.084 | 0.532 ± 0.099 | 0.506 ± 0.117 | 0.541 ± 0.078 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +12.37 | +0.000 | +0.648 |
| <Z4Y5> | -10.37 | +0.000 | -0.089 |
| <X3> | -9.66 | +0.848 | +0.428 |
| <Z4X5> | -5.54 | -0.031 | -0.752 |
| <Y7> | -4.89 | +0.000 | -0.133 |
| <Y6Z7> | +4.65 | +0.000 | +0.266 |
| <X2Y3> | +4.25 | +0.000 | +0.356 |
| <Y5Z6> | +4.16 | +0.000 | +0.047 |
| <Y2Y3> | -4.16 | +0.131 | -0.141 |
| <X2X3> | -3.94 | +0.486 | +0.156 |
| <Y2> | -3.69 | +0.000 | -0.195 |
| <Z3X4> | -3.68 | -0.001 | -0.076 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

