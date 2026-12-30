# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.939, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.946, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.731 | 0.939 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.579 | 0.728 | 0.877 | 0.953 | 0.979 | 0.988 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.851 | 0.976 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.506 | 0.585 | 0.710 | 0.933 | 0.995 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.580 | 0.698 | 0.861 | 0.955 | 0.972 | 0.971 |
| QAE++ full score [as designed: clean training set] | 0.889 | 0.942 | 0.980 | 0.986 | 0.988 | 0.988 |
| QAE++ fidelity only [as designed: clean training set] | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.789 | 0.865 | 0.943 | 0.968 | 0.973 | 0.976 |
| QAE++ fidelity only [poisoned training set] | 0.896 | 0.986 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.899 | 0.945 | 0.976 | 0.981 | 0.985 | 0.984 |
| QAE++ fidelity only [trusted set only] | 0.989 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.705 | 0.883 | 0.972 | 0.997 | 0.999 | 0.999 |
| QSentry-PCA (best d,K) | 0.705 | 0.885 | 0.974 | 0.996 | 0.998 | 0.999 |
| Spectral signature | 0.530 | 0.641 | 0.761 | 0.832 | 0.852 | 0.862 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.21 / 0.37 | 0.70 / 0.79 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.09 | 0.21 / 0.44 | 0.50 / 0.63 | 0.74 / 0.82 | 0.88 / 0.88 | 0.95 / 0.89 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.45 / 0.49 | 0.87 / 0.87 | 1.00 / 0.92 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.09 / 0.14 | 0.17 / 0.35 | 0.65 / 0.78 | 0.99 / 0.89 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.19 | 0.18 / 0.21 | 0.50 / 0.64 | 0.79 / 0.83 | 0.83 / 0.85 | 0.84 / 0.87 |
| QAE++ full score [as designed: clean training set] | 0.35 / 0.54 | 0.50 / 0.60 | 0.92 / 0.91 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.94 / 0.92 | 1.00 / 0.96 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.20 / 0.34 | 0.30 / 0.44 | 0.49 / 0.83 | 0.78 / 0.89 | 0.93 / 0.90 | 0.95 / 0.89 |
| QAE++ fidelity only [poisoned training set] | 0.58 / 0.72 | 0.93 / 0.91 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.93 |
| QAE++ full score [trusted set only] | 0.36 / 0.53 | 0.48 / 0.58 | 0.90 / 0.91 | 1.00 / 0.88 | 1.00 / 0.88 | 1.00 / 0.90 |
| QAE++ fidelity only [trusted set only] | 0.96 / 0.92 | 1.00 / 0.96 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.18 / 0.50 | 0.53 / 0.71 | 0.87 / 0.88 | 0.99 / 0.96 | 1.00 / 0.97 | 1.00 / 0.98 |
| QSentry-PCA (best d,K) | 0.16 / 0.53 | 0.50 / 0.72 | 0.86 / 0.87 | 0.98 / 0.93 | 1.00 / 0.95 | 1.00 / 0.96 |
| Spectral signature | 0.07 / 0.38 | 0.15 / 0.47 | 0.30 / 0.57 | 0.45 / 0.62 | 0.50 / 0.63 | 0.52 / 0.63 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.740 ± 0.035 | 0.951 ± 0.013 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.629 ± 0.033 | 0.760 ± 0.039 | 0.905 ± 0.025 | 0.958 ± 0.014 | 0.980 ± 0.009 | 0.987 ± 0.004 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.839 ± 0.026 | 0.976 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.549 ± 0.080 | 0.584 ± 0.118 | 0.700 ± 0.043 | 0.940 ± 0.014 | 0.996 ± 0.002 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.616 ± 0.030 | 0.714 ± 0.036 | 0.892 ± 0.041 | 0.964 ± 0.021 | 0.983 ± 0.007 | 0.985 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.874 ± 0.016 | 0.960 ± 0.008 | 0.981 ± 0.003 | 0.994 ± 0.001 | 0.997 ± 0.000 | 0.996 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.983 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.772 ± 0.029 | 0.882 ± 0.034 | 0.955 ± 0.008 | 0.979 ± 0.002 | 0.988 ± 0.001 | 0.992 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.877 ± 0.022 | 0.984 ± 0.008 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.916 ± 0.012 | 0.943 ± 0.003 | 0.976 ± 0.003 | 0.994 ± 0.001 | 0.994 ± 0.001 | 0.995 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.989 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.692 ± 0.075 | 0.769 ± 0.106 | 0.928 ± 0.026 | 0.982 ± 0.015 | 0.983 ± 0.008 | 0.986 ± 0.008 |
| QSentry-PCA (best d,K) | 0.640 ± 0.035 | 0.748 ± 0.153 | 0.939 ± 0.019 | 0.984 ± 0.013 | 0.979 ± 0.011 | 0.985 ± 0.004 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -16.70 | +0.848 | -0.123 |
| <Z3X4> | -8.14 | -0.001 | -0.356 |
| <Y5Z6> | -6.76 | +0.000 | -0.130 |
| <Z3Y4> | -6.28 | +0.000 | -0.165 |
| <Y3> | -5.47 | +0.000 | -0.297 |
| <X2> | -5.20 | +0.465 | -0.132 |
| <X2Y3> | +4.91 | +0.000 | +0.276 |
| <Y2Y3> | -4.78 | +0.131 | -0.146 |
| <X0X1> | -4.76 | +0.358 | -0.166 |
| <X1X2> | -4.75 | +0.291 | -0.224 |
| <X2X3> | -4.61 | +0.486 | +0.085 |
| <Y1Y2> | -4.59 | +0.285 | -0.146 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

