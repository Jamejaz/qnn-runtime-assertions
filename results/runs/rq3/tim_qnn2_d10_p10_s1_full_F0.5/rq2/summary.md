# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 6 (check: {"5": {"acc_reconstruction": 0.967, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.991, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.996, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.849 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.580 | 0.788 | 0.974 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.917 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.516 | 0.604 | 0.780 | 0.987 | 1.000 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.541 | 0.542 | 0.696 | 0.918 | 0.989 | 0.991 |
| QAE++ full score [as designed: clean training set] | 0.939 | 0.953 | 0.927 | 0.917 | 0.945 | 0.953 |
| QAE++ fidelity only [as designed: clean training set] | 0.971 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.945 | 0.956 | 0.951 | 0.978 | 0.994 | 1.000 |
| QAE++ fidelity only [poisoned training set] | 0.973 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.971 | 0.972 | 0.964 | 0.985 | 0.999 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.522 | 0.616 | 0.888 | 0.988 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) | 0.469 | 0.561 | 0.734 | 0.986 | 1.000 | 0.997 |
| Spectral signature | 0.481 | 0.454 | 0.666 | 0.893 | 0.973 | 1.000 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.49 / 0.56 | 0.96 / 0.80 | 1.00 / 0.81 | 1.00 / 0.92 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.21 | 0.40 / 0.50 | 0.88 / 0.81 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.69 / 0.72 | 0.99 / 0.85 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.11 | 0.10 / 0.17 | 0.33 / 0.40 | 0.94 / 0.78 | 1.00 / 0.84 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.10 | 0.07 / 0.14 | 0.13 / 0.27 | 0.58 / 0.63 | 0.96 / 0.88 | 1.00 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.71 / 0.77 | 0.60 / 0.40 | 0.14 / 0.16 | 0.16 / 0.28 | 0.21 / 0.84 | 0.36 / 0.78 |
| QAE++ fidelity only [as designed: clean training set] | 0.89 / 0.89 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.80 / 0.78 | 0.68 / 0.81 | 0.38 / 0.26 | 1.00 / 0.83 | 1.00 / 0.87 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.90 / 0.90 | 1.00 / 0.95 | 1.00 / 0.86 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.93 / 0.82 | 0.96 / 0.86 | 0.70 / 0.84 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.97 / 0.84 | 1.00 / 0.90 | 1.00 / 0.94 | 1.00 / 0.93 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.27 | 0.12 / 0.32 | 0.55 / 0.59 | 0.94 / 0.88 | 1.00 / 1.00 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.03 / 0.23 | 0.05 / 0.28 | 0.14 / 0.41 | 0.93 / 0.86 | 1.00 / 0.97 | 0.99 / 0.89 |
| Spectral signature | 0.02 / 0.17 | 0.02 / 0.16 | 0.23 / 0.37 | 0.68 / 0.62 | 0.86 / 0.74 | 1.00 / 0.80 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.840 ± 0.133 | 0.985 ± 0.038 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.698 ± 0.196 | 0.800 ± 0.070 | 0.992 ± 0.015 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.944 ± 0.048 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.685 ± 0.093 | 0.584 ± 0.030 | 0.772 ± 0.092 | 0.989 ± 0.027 | 1.000 ± 0.000 | 1.000 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.472 ± 0.124 | 0.510 ± 0.127 | 0.601 ± 0.266 | 0.918 ± 0.063 | 0.986 ± 0.020 | 0.988 ± 0.008 |
| QAE++ full score [as designed: clean training set] | 0.897 ± 0.091 | 0.927 ± 0.014 | 0.962 ± 0.008 | 0.945 ± 0.018 | 0.954 ± 0.003 | 0.939 ± 0.016 |
| QAE++ fidelity only [as designed: clean training set] | 0.929 ± 0.120 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.924 ± 0.109 | 0.948 ± 0.007 | 0.928 ± 0.018 | 0.978 ± 0.006 | 0.989 ± 0.002 | 1.000 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.933 ± 0.117 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.955 ± 0.010 | 0.973 ± 0.006 | 0.972 ± 0.012 | 0.988 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.626 ± 0.078 | 0.693 ± 0.120 | 0.773 ± 0.067 | 0.844 ± 0.155 | 0.978 ± 0.062 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.548 ± 0.060 | 0.690 ± 0.139 | 0.779 ± 0.214 | 0.832 ± 0.143 | 0.997 ± 0.005 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X1Z2> | -80.31 | -0.000 | -0.226 |
| <Y7Z0> | +25.35 | +0.000 | +0.055 |
| <Z4X5> | +24.79 | -0.000 | +0.432 |
| <Z7Y0> | -20.68 | +0.000 | -0.073 |
| <Z1X2> | +18.86 | +0.000 | +0.406 |
| <X7Z0> | +14.96 | -0.000 | +0.181 |
| <Z1Y2> | -14.30 | +0.000 | -0.077 |
| <Z4Y5> | -13.53 | +0.000 | -0.065 |
| <X3Z4> | +11.80 | +0.000 | +0.140 |
| <X0X1> | -10.83 | +0.918 | +0.131 |
| <Y1Z2> | -10.40 | +0.000 | -0.138 |
| <Y0Y1> | +10.11 | -0.294 | +0.062 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

