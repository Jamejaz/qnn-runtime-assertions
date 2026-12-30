# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 6 (check: {"5": {"acc_reconstruction": 0.963, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.991, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.985, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.815 | 0.975 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.591 | 0.801 | 0.959 | 0.997 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.898 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 | 0.561 | 0.683 | 0.944 | 0.999 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.495 | 0.541 | 0.555 | 0.777 | 0.959 | 0.994 |
| QAE++ full score [as designed: clean training set] | 0.865 | 0.921 | 0.891 | 0.888 | 0.923 | 0.935 |
| QAE++ fidelity only [as designed: clean training set] | 0.893 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.847 | 0.911 | 0.890 | 0.864 | 0.884 | 0.896 |
| QAE++ fidelity only [poisoned training set] | 0.872 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.946 | 0.959 | 0.951 | 0.981 | 0.998 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.966 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.534 | 0.564 | 0.687 | 0.906 | 0.990 | 1.000 |
| QSentry-PCA (best d,K) | 0.537 | 0.587 | 0.689 | 0.904 | 0.995 | 1.000 |
| Spectral signature | 0.477 | 0.455 | 0.493 | 0.673 | 0.789 | 0.840 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.42 / 0.51 | 0.91 / 0.77 | 1.00 / 0.81 | 1.00 / 0.92 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.21 | 0.41 / 0.51 | 0.87 / 0.79 | 0.99 / 0.84 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.65 / 0.68 | 0.96 / 0.84 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.05 | 0.09 / 0.10 | 0.17 / 0.21 | 0.75 / 0.73 | 1.00 / 0.84 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.09 | 0.05 / 0.07 | 0.06 / 0.12 | 0.27 / 0.35 | 0.80 / 0.78 | 1.00 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.57 / 0.65 | 0.12 / 0.23 | 0.09 / 0.11 | 0.07 / 0.11 | 0.13 / 0.17 | 0.15 / 0.22 |
| QAE++ fidelity only [as designed: clean training set] | 0.65 / 0.70 | 0.98 / 0.89 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.45 / 0.62 | 0.08 / 0.12 | 0.09 / 0.17 | 0.09 / 0.12 | 0.06 / 0.12 | 0.06 / 0.10 |
| QAE++ fidelity only [poisoned training set] | 0.61 / 0.67 | 0.96 / 0.91 | 1.00 / 0.90 | 1.00 / 0.88 | 1.00 / 0.94 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.86 / 0.81 | 0.72 / 0.76 | 0.54 / 0.42 | 1.00 / 0.84 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.92 / 0.82 | 1.00 / 0.90 | 1.00 / 0.94 | 1.00 / 0.93 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.04 / 0.28 | 0.08 / 0.29 | 0.12 / 0.37 | 0.54 / 0.63 | 0.94 / 0.90 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.04 / 0.27 | 0.10 / 0.29 | 0.13 / 0.37 | 0.55 / 0.63 | 0.98 / 0.92 | 1.00 / 1.00 |
| Spectral signature | 0.03 / 0.17 | 0.04 / 0.16 | 0.05 / 0.17 | 0.25 / 0.39 | 0.46 / 0.49 | 0.58 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.795 ± 0.132 | 0.983 ± 0.037 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.636 ± 0.142 | 0.825 ± 0.113 | 0.981 ± 0.023 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.888 ± 0.068 | 0.997 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.565 ± 0.134 | 0.568 ± 0.192 | 0.701 ± 0.105 | 0.968 ± 0.033 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.576 ± 0.189 | 0.462 ± 0.146 | 0.704 ± 0.180 | 0.806 ± 0.159 | 0.920 ± 0.093 | 0.992 ± 0.007 |
| QAE++ full score [as designed: clean training set] | 0.844 ± 0.140 | 0.922 ± 0.017 | 0.909 ± 0.017 | 0.905 ± 0.026 | 0.951 ± 0.023 | 0.921 ± 0.019 |
| QAE++ fidelity only [as designed: clean training set] | 0.895 ± 0.111 | 0.995 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.845 ± 0.149 | 0.888 ± 0.019 | 0.907 ± 0.028 | 0.854 ± 0.027 | 0.916 ± 0.028 | 0.902 ± 0.011 |
| QAE++ fidelity only [poisoned training set] | 0.878 ± 0.123 | 0.985 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.949 ± 0.073 | 0.950 ± 0.007 | 0.968 ± 0.017 | 0.980 ± 0.011 | 0.995 ± 0.005 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.976 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.640 ± 0.062 | 0.663 ± 0.131 | 0.610 ± 0.072 | 0.711 ± 0.127 | 0.925 ± 0.059 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.629 ± 0.087 | 0.588 ± 0.171 | 0.702 ± 0.137 | 0.684 ± 0.121 | 0.873 ± 0.197 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X1Z2> | -115.22 | -0.000 | -0.205 |
| <Z7X0> | -33.48 | +0.000 | -0.072 |
| <Z4Y5> | -28.58 | +0.000 | -0.065 |
| <Z1X2> | +23.23 | +0.000 | +0.302 |
| <X3Z4> | +22.25 | +0.000 | +0.126 |
| <Z4X5> | +20.06 | -0.000 | +0.319 |
| <Y7Z0> | +15.81 | +0.000 | +0.027 |
| <Y1Z2> | -11.59 | +0.000 | -0.063 |
| <X7Z0> | +10.34 | -0.000 | +0.117 |
| <Y2Z3> | -9.70 | +0.000 | -0.017 |
| <Y3Z4> | +9.56 | +0.000 | +0.037 |
| <X2Z3> | +8.87 | -0.000 | +0.275 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

