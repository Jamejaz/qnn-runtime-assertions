# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.854, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.942, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.979, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.625 | 0.832 | 0.986 | 1.000 | 1.000 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.505 | 0.553 | 0.667 | 0.836 | 0.905 | 0.922 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.643 | 0.872 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.524 | 0.531 | 0.694 | 0.870 | 0.983 | 0.995 |
| Readout (Z, model output) + IF  [reference-set control] | 0.526 | 0.588 | 0.710 | 0.849 | 0.900 | 0.931 |
| QAE++ full score [as designed: clean training set] | 0.705 | 0.767 | 0.782 | 0.858 | 0.902 | 0.922 |
| QAE++ fidelity only [as designed: clean training set] | 0.773 | 0.935 | 0.991 | 0.998 | 0.998 | 0.998 |
| QAE++ full score [poisoned training set] | 0.814 | 0.842 | 0.853 | 0.909 | 0.926 | 0.940 |
| QAE++ fidelity only [poisoned training set] | 0.869 | 0.980 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.740 | 0.786 | 0.815 | 0.892 | 0.932 | 0.943 |
| QAE++ fidelity only [trusted set only] | 0.805 | 0.956 | 0.996 | 0.999 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.593 | 0.679 | 0.877 | 0.966 | 0.985 | 0.988 |
| QSentry-PCA (best d,K) | 0.457 | 0.728 | 0.872 | 0.935 | 0.955 | 0.960 |
| Spectral signature | 0.501 | 0.519 | 0.580 | 0.606 | 0.616 | 0.622 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.12 / 0.25 | 0.39 / 0.61 | 0.93 / 0.93 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.06 | 0.06 / 0.21 | 0.12 / 0.21 | 0.28 / 0.53 | 0.38 / 0.62 | 0.46 / 0.75 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.14 / 0.16 | 0.52 / 0.59 | 0.98 / 0.95 | 1.00 / 0.96 | 1.00 / 0.95 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.07 | 0.07 / 0.09 | 0.17 / 0.35 | 0.45 / 0.59 | 0.92 / 0.92 | 0.99 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.08 | 0.12 / 0.10 | 0.22 / 0.44 | 0.46 / 0.57 | 0.59 / 0.77 | 0.68 / 0.80 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.19 | 0.08 / 0.17 | 0.07 / 0.10 | 0.07 / 0.13 | 0.05 / 0.08 | 0.06 / 0.04 |
| QAE++ fidelity only [as designed: clean training set] | 0.35 / 0.55 | 0.68 / 0.77 | 0.98 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.93 |
| QAE++ full score [poisoned training set] | 0.13 / 0.20 | 0.12 / 0.26 | 0.12 / 0.27 | 0.11 / 0.42 | 0.08 / 0.92 | 0.12 / 0.93 |
| QAE++ fidelity only [poisoned training set] | 0.48 / 0.59 | 0.89 / 0.91 | 1.00 / 0.96 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.94 |
| QAE++ full score [trusted set only] | 0.08 / 0.12 | 0.08 / 0.19 | 0.09 / 0.23 | 0.08 / 0.18 | 0.09 / 0.09 | 0.18 / 0.48 |
| QAE++ fidelity only [trusted set only] | 0.40 / 0.59 | 0.77 / 0.83 | 0.99 / 0.95 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.09 / 0.53 | 0.16 / 0.59 | 0.48 / 0.77 | 0.85 / 0.89 | 0.93 / 0.93 | 0.96 / 0.95 |
| QSentry-PCA (best d,K) | 0.04 / 0.42 | 0.20 / 0.63 | 0.55 / 0.76 | 0.75 / 0.83 | 0.83 / 0.87 | 0.83 / 0.87 |
| Spectral signature | 0.06 / 0.50 | 0.06 / 0.51 | 0.12 / 0.54 | 0.18 / 0.55 | 0.22 / 0.56 | 0.24 / 0.56 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.700 ± 0.066 | 0.902 ± 0.035 | 0.996 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.570 ± 0.038 | 0.651 ± 0.065 | 0.790 ± 0.021 | 0.920 ± 0.035 | 0.964 ± 0.018 | 0.970 ± 0.013 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.707 ± 0.027 | 0.866 ± 0.027 | 0.990 ± 0.004 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.499 ± 0.073 | 0.514 ± 0.069 | 0.655 ± 0.053 | 0.825 ± 0.024 | 0.967 ± 0.013 | 0.988 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.577 ± 0.068 | 0.645 ± 0.035 | 0.796 ± 0.035 | 0.931 ± 0.007 | 0.977 ± 0.009 | 0.983 ± 0.006 |
| QAE++ full score [as designed: clean training set] | 0.705 ± 0.036 | 0.737 ± 0.045 | 0.770 ± 0.018 | 0.882 ± 0.015 | 0.921 ± 0.008 | 0.950 ± 0.008 |
| QAE++ fidelity only [as designed: clean training set] | 0.739 ± 0.049 | 0.895 ± 0.035 | 0.973 ± 0.029 | 0.994 ± 0.003 | 0.996 ± 0.001 | 0.997 ± 0.002 |
| QAE++ full score [poisoned training set] | 0.855 ± 0.037 | 0.869 ± 0.016 | 0.907 ± 0.005 | 0.941 ± 0.010 | 0.959 ± 0.005 | 0.968 ± 0.003 |
| QAE++ fidelity only [poisoned training set] | 0.908 ± 0.040 | 0.993 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.721 ± 0.045 | 0.796 ± 0.024 | 0.819 ± 0.027 | 0.913 ± 0.010 | 0.956 ± 0.003 | 0.976 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.789 ± 0.046 | 0.945 ± 0.021 | 0.996 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.612 ± 0.045 | 0.711 ± 0.035 | 0.789 ± 0.101 | 0.933 ± 0.028 | 0.941 ± 0.022 | 0.936 ± 0.009 |
| QSentry-PCA (best d,K) | 0.539 ± 0.057 | 0.702 ± 0.032 | 0.761 ± 0.092 | 0.890 ± 0.041 | 0.929 ± 0.028 | 0.931 ± 0.023 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.991.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y7> | +6.80 | +0.000 | +0.185 |
| <Y6X7> | +5.70 | +0.000 | +0.284 |
| <X7> | -5.61 | +0.819 | +0.506 |
| <X6X7> | -5.47 | +0.494 | +0.052 |
| <X6> | -5.45 | +0.446 | -0.051 |
| <X2> | -5.26 | +0.466 | +0.064 |
| <Y5X6> | -5.16 | +0.000 | -0.136 |
| <X5Z6> | +4.94 | +0.029 | +0.261 |
| <Z7X0> | +4.80 | +0.001 | +0.317 |
| <Y2X3> | -4.75 | +0.000 | -0.271 |
| <Y2> | -4.46 | +0.000 | -0.231 |
| <Y6> | +4.43 | +0.000 | +0.347 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

