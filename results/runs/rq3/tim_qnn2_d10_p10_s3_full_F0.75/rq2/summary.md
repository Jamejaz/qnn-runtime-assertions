# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.951, "acc_original": 0.999}, "6": {"acc_reconstruction": 0.956, "acc_original": 0.999}, "7": {"acc_reconstruction": 0.961, "acc_original": 0.999}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.742 | 0.944 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.566 | 0.805 | 0.970 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.865 | 0.982 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.583 | 0.712 | 0.956 | 0.998 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.525 | 0.530 | 0.668 | 0.860 | 0.948 |
| QAE++ full score [as designed: clean training set] | 0.776 | 0.904 | 0.886 | 0.866 | 0.889 | 0.883 |
| QAE++ fidelity only [as designed: clean training set] | 0.793 | 0.964 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.656 | 0.847 | 0.865 | 0.899 | 0.963 | 0.996 |
| QAE++ fidelity only [poisoned training set] | 0.679 | 0.909 | 0.997 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.827 | 0.931 | 0.907 | 0.865 | 0.915 | 0.949 |
| QAE++ fidelity only [trusted set only] | 0.856 | 0.994 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.502 | 0.533 | 0.665 | 0.800 | 0.930 | 1.000 |
| QSentry-PCA (best d,K) | 0.497 | 0.517 | 0.580 | 0.750 | 0.905 | 0.956 |
| Spectral signature | 0.492 | 0.479 | 0.552 | 0.624 | 0.573 | 0.623 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.30 / 0.25 | 0.78 / 0.77 | 1.00 / 0.83 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.18 | 0.40 / 0.51 | 0.88 / 0.79 | 1.00 / 0.91 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.56 / 0.62 | 0.92 / 0.81 | 1.00 / 0.90 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.06 | 0.09 / 0.21 | 0.23 / 0.31 | 0.80 / 0.78 | 0.99 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.10 | 0.07 / 0.11 | 0.05 / 0.06 | 0.17 / 0.22 | 0.53 / 0.62 | 0.78 / 0.77 |
| QAE++ full score [as designed: clean training set] | 0.34 / 0.42 | 0.17 / 0.26 | 0.08 / 0.13 | 0.05 / 0.09 | 0.04 / 0.06 | 0.03 / 0.04 |
| QAE++ fidelity only [as designed: clean training set] | 0.40 / 0.44 | 0.85 / 0.82 | 1.00 / 0.93 | 1.00 / 0.88 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.32 / 0.20 | 0.06 / 0.43 | 0.07 / 0.15 | 0.16 / 0.25 | 0.60 / 0.77 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.40 / 0.51 | 0.73 / 0.73 | 0.99 / 0.87 | 1.00 / 0.96 | 1.00 / 0.88 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.73 / 0.73 | 0.19 / 0.33 | 0.07 / 0.11 | 0.05 / 0.10 | 0.02 / 0.03 | 0.14 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.73 / 0.83 | 0.99 / 0.99 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.06 / 0.25 | 0.06 / 0.27 | 0.17 / 0.37 | 0.44 / 0.50 | 0.78 / 0.81 | 1.00 / 0.93 |
| QSentry-PCA (best d,K) | 0.04 / 0.26 | 0.03 / 0.25 | 0.10 / 0.30 | 0.29 / 0.44 | 0.75 / 0.79 | 0.85 / 0.85 |
| Spectral signature | 0.02 / 0.19 | 0.03 / 0.18 | 0.07 / 0.25 | 0.19 / 0.32 | 0.07 / 0.27 | 0.01 / 0.39 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.723 ± 0.033 | 0.944 ± 0.052 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.567 ± 0.123 | 0.764 ± 0.127 | 0.980 ± 0.033 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.864 ± 0.140 | 0.982 ± 0.033 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.393 ± 0.191 | 0.416 ± 0.119 | 0.768 ± 0.151 | 0.966 ± 0.021 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.551 ± 0.039 | 0.502 ± 0.170 | 0.380 ± 0.059 | 0.684 ± 0.120 | 0.885 ± 0.096 | 0.953 ± 0.047 |
| QAE++ full score [as designed: clean training set] | 0.813 ± 0.107 | 0.874 ± 0.105 | 0.896 ± 0.007 | 0.869 ± 0.016 | 0.930 ± 0.007 | 0.893 ± 0.005 |
| QAE++ fidelity only [as designed: clean training set] | 0.775 ± 0.114 | 0.930 ± 0.084 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.654 ± 0.187 | 0.879 ± 0.062 | 0.877 ± 0.008 | 0.870 ± 0.024 | 0.962 ± 0.008 | 0.995 ± 0.009 |
| QAE++ fidelity only [poisoned training set] | 0.691 ± 0.153 | 0.890 ± 0.155 | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.773 ± 0.130 | 0.936 ± 0.032 | 0.885 ± 0.033 | 0.826 ± 0.011 | 0.950 ± 0.004 | 0.933 ± 0.011 |
| QAE++ fidelity only [trusted set only] | 0.820 ± 0.104 | 0.980 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.718 ± 0.165 | 0.680 ± 0.181 | 0.694 ± 0.149 | 0.754 ± 0.109 | 0.798 ± 0.108 | 0.962 ± 0.104 |
| QSentry-PCA (best d,K) | 0.737 ± 0.087 | 0.653 ± 0.174 | 0.634 ± 0.118 | 0.709 ± 0.080 | 0.523 ± 0.244 | 0.519 ± 0.295 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X0Z1> | -58.50 | -0.000 | -0.238 |
| <Z0X1> | +28.96 | -0.000 | +0.334 |
| <Z4X5> | +22.18 | -0.000 | +0.333 |
| <Z2X3> | -17.25 | -0.000 | -0.183 |
| <Z5X6> | -16.56 | -0.000 | -0.159 |
| <Y2Z3> | -15.03 | +0.000 | -0.022 |
| <Y0Z1> | +11.75 | +0.000 | +0.019 |
| <X2Z3> | +11.45 | -0.000 | +0.306 |
| <Z0Y1> | -10.49 | +0.000 | -0.011 |
| <X5Z6> | +9.86 | +0.000 | +0.315 |
| <X4Z5> | -9.29 | +0.000 | -0.148 |
| <Z4Y5> | -6.37 | +0.000 | -0.007 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

