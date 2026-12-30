# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.673, "acc_original": 0.985}, "6": {"acc_reconstruction": 0.896, "acc_original": 0.985}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.985}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.712 | 0.935 | 0.992 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.490 | 0.524 | 0.565 | 0.644 | 0.706 | 0.789 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.816 | 0.984 | 0.995 | 1.000 | 1.000 | 0.990 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.489 | 0.542 | 0.626 | 0.835 | 0.985 | 0.995 |
| Readout (Z, model output) + IF  [reference-set control] | 0.513 | 0.559 | 0.645 | 0.738 | 0.793 | 0.833 |
| QAE++ full score [as designed: clean training set] | 0.932 | 0.925 | 0.942 | 0.969 | 0.980 | 0.981 |
| QAE++ fidelity only [as designed: clean training set] | 0.980 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.909 | 0.911 | 0.933 | 0.973 | 0.984 | 0.989 |
| QAE++ fidelity only [poisoned training set] | 0.964 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.929 | 0.924 | 0.938 | 0.970 | 0.979 | 0.986 |
| QAE++ fidelity only [trusted set only] | 0.984 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.528 | 0.646 | 0.770 | 0.935 | 0.964 | 0.970 |
| QSentry-PCA (best d,K) | 0.522 | 0.585 | 0.778 | 0.885 | 0.920 | 0.930 |
| Spectral signature | 0.536 | 0.540 | 0.528 | 0.565 | 0.585 | 0.597 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.20 / 0.27 | 0.66 / 0.82 | 0.96 / 0.94 | 1.00 / 0.94 | 1.00 / 0.96 | 1.00 / 0.93 |
| Shadow, input state, Z only + IF  [ablation] | 0.04 / 0.06 | 0.05 / 0.14 | 0.07 / 0.11 | 0.10 / 0.27 | 0.12 / 0.28 | 0.18 / 0.47 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.33 / 0.53 | 0.92 / 0.92 | 0.98 / 0.95 | 1.00 / 0.94 | 1.00 / 0.94 | 0.98 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.13 | 0.07 / 0.15 | 0.11 / 0.19 | 0.35 / 0.53 | 0.91 / 0.93 | 1.00 / 0.93 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.09 | 0.08 / 0.18 | 0.15 / 0.34 | 0.24 / 0.43 | 0.31 / 0.60 | 0.36 / 0.61 |
| QAE++ full score [as designed: clean training set] | 0.40 / 0.41 | 0.25 / 0.55 | 0.35 / 0.52 | 0.91 / 0.60 | 1.00 / 0.96 | 1.00 / 0.95 |
| QAE++ fidelity only [as designed: clean training set] | 0.91 / 0.92 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.97 | 1.00 / 0.97 |
| QAE++ full score [poisoned training set] | 0.30 / 0.57 | 0.21 / 0.62 | 0.32 / 0.61 | 0.89 / 0.95 | 1.00 / 0.96 | 1.00 / 0.95 |
| QAE++ fidelity only [poisoned training set] | 0.84 / 0.87 | 1.00 / 0.98 | 1.00 / 0.98 | 1.00 / 0.96 | 1.00 / 0.96 | 1.00 / 0.97 |
| QAE++ full score [trusted set only] | 0.38 / 0.50 | 0.23 / 0.38 | 0.27 / 0.73 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ fidelity only [trusted set only] | 0.94 / 0.94 | 1.00 / 0.97 | 1.00 / 0.97 | 1.00 / 0.97 | 1.00 / 0.95 | 1.00 / 0.97 |
| QSentry-ICA (best d,K) | 0.06 / 0.48 | 0.13 / 0.56 | 0.24 / 0.67 | 0.68 / 0.84 | 0.86 / 0.89 | 0.88 / 0.90 |
| QSentry-PCA (best d,K) | 0.07 / 0.47 | 0.09 / 0.52 | 0.25 / 0.67 | 0.45 / 0.78 | 0.57 / 0.82 | 0.59 / 0.83 |
| Spectral signature | 0.06 / 0.53 | 0.07 / 0.52 | 0.07 / 0.52 | 0.10 / 0.54 | 0.12 / 0.55 | 0.12 / 0.56 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.707 ± 0.059 | 0.967 ± 0.012 | 0.997 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.530 ± 0.076 | 0.661 ± 0.084 | 0.822 ± 0.067 | 0.898 ± 0.012 | 0.927 ± 0.016 | 0.945 ± 0.007 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.858 ± 0.033 | 0.987 ± 0.009 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.543 ± 0.055 | 0.539 ± 0.061 | 0.666 ± 0.061 | 0.851 ± 0.043 | 0.985 ± 0.006 | 0.997 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.587 ± 0.061 | 0.618 ± 0.065 | 0.772 ± 0.028 | 0.903 ± 0.017 | 0.939 ± 0.018 | 0.954 ± 0.010 |
| QAE++ full score [as designed: clean training set] | 0.923 ± 0.022 | 0.940 ± 0.012 | 0.955 ± 0.005 | 0.978 ± 0.007 | 0.991 ± 0.003 | 0.995 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.976 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.901 ± 0.035 | 0.926 ± 0.017 | 0.942 ± 0.005 | 0.978 ± 0.005 | 0.988 ± 0.002 | 0.990 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.957 ± 0.034 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.931 ± 0.017 | 0.933 ± 0.012 | 0.958 ± 0.006 | 0.982 ± 0.002 | 0.992 ± 0.001 | 0.994 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.972 ± 0.030 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.624 ± 0.026 | 0.633 ± 0.074 | 0.776 ± 0.046 | 0.843 ± 0.047 | 0.868 ± 0.028 | 0.877 ± 0.034 |
| QSentry-PCA (best d,K) | 0.644 ± 0.070 | 0.564 ± 0.049 | 0.796 ± 0.021 | 0.861 ± 0.028 | 0.890 ± 0.017 | 0.891 ± 0.014 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.959.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -19.67 | +0.819 | -0.283 |
| <X3> | -16.16 | +0.848 | +0.168 |
| <Y3> | +13.97 | +0.000 | +0.567 |
| <Y7> | -10.89 | +0.000 | -0.617 |
| <X2Y3> | +7.65 | +0.000 | +0.374 |
| <X6Y7> | -6.58 | +0.000 | -0.288 |
| <Y2> | -6.36 | +0.000 | -0.190 |
| <X2X3> | -5.78 | +0.486 | +0.085 |
| <Y2Y3> | -5.23 | +0.131 | -0.119 |
| <X6X7> | -5.14 | +0.494 | +0.041 |
| <Z7X0> | +5.07 | +0.001 | +0.178 |
| <Z3Y4> | -4.88 | +0.000 | -0.056 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

