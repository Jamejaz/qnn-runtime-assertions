# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.904, "acc_original": 0.999}, "6": {"acc_reconstruction": 0.974, "acc_original": 0.999}, "7": {"acc_reconstruction": 0.999, "acc_original": 0.999}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.811 | 0.972 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.603 | 0.825 | 0.981 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.898 | 0.986 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.527 | 0.520 | 0.647 | 0.952 | 1.000 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.509 | 0.555 | 0.753 | 0.938 | 0.993 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.765 | 0.890 | 0.884 | 0.905 | 0.958 | 0.974 |
| QAE++ fidelity only [as designed: clean training set] | 0.781 | 0.977 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.726 | 0.871 | 0.842 | 0.870 | 0.926 | 0.952 |
| QAE++ fidelity only [poisoned training set] | 0.723 | 0.942 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.909 | 0.938 | 0.916 | 0.951 | 0.989 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.937 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.587 | 0.623 | 0.916 | 0.991 | 0.999 | 0.998 |
| QSentry-PCA (best d,K) | 0.580 | 0.635 | 0.879 | 0.987 | 0.999 | 0.995 |
| Spectral signature | 0.470 | 0.521 | 0.730 | 0.915 | 0.975 | 0.979 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.42 / 0.52 | 0.90 / 0.84 | 0.99 / 0.79 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.24 | 0.48 / 0.55 | 0.92 / 0.83 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.67 / 0.70 | 0.93 / 0.81 | 1.00 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.17 | 0.05 / 0.12 | 0.16 / 0.15 | 0.77 / 0.73 | 1.00 / 0.86 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.10 | 0.07 / 0.11 | 0.28 / 0.39 | 0.69 / 0.71 | 0.99 / 0.90 | 1.00 / 0.87 |
| QAE++ full score [as designed: clean training set] | 0.25 / 0.35 | 0.09 / 0.14 | 0.12 / 0.14 | 0.21 / 0.28 | 0.55 / 0.60 | 0.86 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.59 / 0.68 | 0.93 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.19 / 0.36 | 0.09 / 0.13 | 0.08 / 0.08 | 0.18 / 0.20 | 0.37 / 0.39 | 0.55 / 0.61 |
| QAE++ fidelity only [poisoned training set] | 0.49 / 0.57 | 0.80 / 0.82 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.86 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.70 / 0.73 | 0.27 / 0.11 | 0.11 / 0.10 | 0.65 / 0.74 | 1.00 / 0.91 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.89 / 0.84 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.86 | 1.00 / 0.93 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.09 / 0.29 | 0.13 / 0.32 | 0.62 / 0.63 | 0.95 / 0.90 | 1.00 / 0.98 | 0.98 / 0.99 |
| QSentry-PCA (best d,K) | 0.07 / 0.31 | 0.08 / 0.33 | 0.42 / 0.57 | 0.93 / 0.87 | 0.99 / 0.97 | 0.98 / 0.98 |
| Spectral signature | 0.03 / 0.18 | 0.04 / 0.20 | 0.27 / 0.44 | 0.66 / 0.65 | 0.94 / 0.77 | 0.97 / 0.78 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.842 ± 0.147 | 0.948 ± 0.068 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.567 ± 0.179 | 0.816 ± 0.098 | 0.972 ± 0.063 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.836 ± 0.051 | 0.975 ± 0.049 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.467 ± 0.073 | 0.567 ± 0.143 | 0.717 ± 0.159 | 0.976 ± 0.038 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.640 ± 0.177 | 0.491 ± 0.119 | 0.696 ± 0.169 | 0.948 ± 0.071 | 0.998 ± 0.002 | 0.996 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.772 ± 0.154 | 0.883 ± 0.044 | 0.836 ± 0.029 | 0.955 ± 0.010 | 0.963 ± 0.011 | 0.970 ± 0.017 |
| QAE++ fidelity only [as designed: clean training set] | 0.731 ± 0.189 | 0.934 ± 0.116 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.753 ± 0.164 | 0.900 ± 0.082 | 0.834 ± 0.033 | 0.882 ± 0.052 | 0.934 ± 0.014 | 0.954 ± 0.032 |
| QAE++ fidelity only [poisoned training set] | 0.711 ± 0.185 | 0.894 ± 0.113 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.889 ± 0.090 | 0.927 ± 0.013 | 0.921 ± 0.018 | 0.973 ± 0.010 | 0.996 ± 0.003 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.892 ± 0.088 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.724 ± 0.141 | 0.681 ± 0.116 | 0.791 ± 0.140 | 0.896 ± 0.058 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.764 ± 0.125 | 0.609 ± 0.084 | 0.836 ± 0.095 | 0.903 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z2Y3> | -262.72 | +0.000 | -0.054 |
| <Z2X3> | -227.56 | -0.000 | -0.436 |
| <Z4Y5> | -192.28 | +0.000 | -0.054 |
| <Y2Z3> | -82.42 | +0.000 | -0.081 |
| <X4Z5> | +45.70 | +0.000 | +0.105 |
| <X2Z3> | +34.52 | -0.000 | +0.481 |
| <Y3Z4> | -30.68 | +0.000 | -0.052 |
| <X6Z7> | -28.50 | -0.000 | -0.211 |
| <Z4X5> | -20.09 | -0.000 | -0.281 |
| <X3Z4> | -14.66 | +0.000 | -0.396 |
| <Z5Y6> | +14.24 | +0.000 | +0.005 |
| <Z6X7> | +11.56 | +0.000 | +0.229 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

