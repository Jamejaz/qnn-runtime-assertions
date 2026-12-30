# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.937, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.926, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.669 | 0.922 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.575 | 0.739 | 0.915 | 0.975 | 0.988 | 0.987 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.734 | 0.961 | 0.999 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.523 | 0.552 | 0.683 | 0.881 | 0.984 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 | 0.582 | 0.689 | 0.832 | 0.897 | 0.923 |
| QAE++ full score [as designed: clean training set] | 0.879 | 0.895 | 0.924 | 0.963 | 0.982 | 0.986 |
| QAE++ fidelity only [as designed: clean training set] | 0.951 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.785 | 0.842 | 0.877 | 0.944 | 0.967 | 0.974 |
| QAE++ fidelity only [poisoned training set] | 0.842 | 0.974 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.779 | 0.838 | 0.894 | 0.943 | 0.962 | 0.967 |
| QAE++ fidelity only [trusted set only] | 0.836 | 0.961 | 0.991 | 0.995 | 0.996 | 0.996 |
| QSentry-ICA (best d,K) | 0.533 | 0.692 | 0.820 | 0.935 | 0.962 | 0.969 |
| QSentry-PCA (best d,K) | 0.569 | 0.662 | 0.794 | 0.928 | 0.957 | 0.967 |
| Spectral signature | 0.495 | 0.527 | 0.591 | 0.682 | 0.718 | 0.734 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.14 / 0.22 | 0.66 / 0.75 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.09 | 0.27 / 0.46 | 0.59 / 0.75 | 0.86 / 0.87 | 0.95 / 0.90 | 0.94 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.22 / 0.38 | 0.80 / 0.84 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.13 | 0.08 / 0.13 | 0.18 / 0.31 | 0.50 / 0.66 | 0.91 / 0.88 | 1.00 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.11 | 0.09 / 0.18 | 0.21 / 0.35 | 0.40 / 0.62 | 0.54 / 0.70 | 0.63 / 0.77 |
| QAE++ full score [as designed: clean training set] | 0.17 / 0.54 | 0.15 / 0.32 | 0.22 / 0.63 | 0.88 / 0.91 | 1.00 / 0.87 | 1.00 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.83 / 0.85 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.88 | 1.00 / 0.88 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.08 / 0.33 | 0.09 / 0.23 | 0.09 / 0.30 | 0.17 / 0.69 | 1.00 / 0.87 | 1.00 / 0.89 |
| QAE++ fidelity only [poisoned training set] | 0.49 / 0.46 | 0.88 / 0.88 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.11 / 0.16 | 0.11 / 0.21 | 0.14 / 0.34 | 0.30 / 0.61 | 0.85 / 0.90 | 0.91 / 0.91 |
| QAE++ fidelity only [trusted set only] | 0.45 / 0.51 | 0.81 / 0.81 | 0.96 / 0.93 | 0.99 / 0.94 | 1.00 / 0.94 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.07 / 0.40 | 0.17 / 0.49 | 0.37 / 0.63 | 0.73 / 0.80 | 0.84 / 0.86 | 0.86 / 0.87 |
| QSentry-PCA (best d,K) | 0.07 / 0.42 | 0.14 / 0.50 | 0.29 / 0.60 | 0.71 / 0.77 | 0.82 / 0.83 | 0.86 / 0.84 |
| Spectral signature | 0.05 / 0.35 | 0.08 / 0.37 | 0.12 / 0.43 | 0.17 / 0.51 | 0.21 / 0.54 | 0.21 / 0.56 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.656 ± 0.054 | 0.916 ± 0.022 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.556 ± 0.054 | 0.708 ± 0.056 | 0.890 ± 0.009 | 0.976 ± 0.005 | 0.990 ± 0.004 | 0.987 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.710 ± 0.066 | 0.957 ± 0.018 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.557 ± 0.074 | 0.540 ± 0.054 | 0.684 ± 0.031 | 0.862 ± 0.029 | 0.980 ± 0.011 | 0.996 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.544 ± 0.026 | 0.548 ± 0.040 | 0.681 ± 0.042 | 0.869 ± 0.054 | 0.924 ± 0.023 | 0.945 ± 0.026 |
| QAE++ full score [as designed: clean training set] | 0.878 ± 0.026 | 0.895 ± 0.007 | 0.918 ± 0.008 | 0.973 ± 0.001 | 0.986 ± 0.001 | 0.993 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.933 ± 0.031 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.772 ± 0.056 | 0.844 ± 0.024 | 0.883 ± 0.007 | 0.940 ± 0.003 | 0.977 ± 0.001 | 0.988 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.834 ± 0.045 | 0.975 ± 0.015 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.757 ± 0.069 | 0.839 ± 0.024 | 0.878 ± 0.017 | 0.957 ± 0.004 | 0.969 ± 0.003 | 0.980 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.815 ± 0.056 | 0.961 ± 0.028 | 0.992 ± 0.005 | 0.996 ± 0.003 | 0.996 ± 0.003 | 0.997 ± 0.002 |
| QSentry-ICA (best d,K) | 0.585 ± 0.075 | 0.635 ± 0.047 | 0.694 ± 0.058 | 0.800 ± 0.021 | 0.796 ± 0.087 | 0.769 ± 0.030 |
| QSentry-PCA (best d,K) | 0.578 ± 0.057 | 0.566 ± 0.073 | 0.624 ± 0.126 | 0.813 ± 0.016 | 0.698 ± 0.110 | 0.719 ± 0.126 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -15.11 | +0.848 | +0.263 |
| <Y3> | +11.64 | +0.000 | +0.653 |
| <Z4X5> | -6.30 | -0.031 | -0.778 |
| <Z4Y5> | +5.78 | +0.000 | +0.082 |
| <X2X3> | -5.38 | +0.486 | +0.059 |
| <Y2Y3> | -5.06 | +0.131 | -0.212 |
| <Y6Z7> | +4.65 | +0.000 | +0.225 |
| <X2Y3> | +4.63 | +0.000 | +0.403 |
| <Y2> | -3.97 | +0.000 | -0.229 |
| <Y2Z3> | -3.94 | +0.000 | -0.099 |
| <Y7> | -3.84 | +0.000 | -0.129 |
| <X4X5> | -3.83 | +0.390 | -0.011 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

