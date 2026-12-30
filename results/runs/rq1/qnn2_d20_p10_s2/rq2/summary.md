# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.585, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.801, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.902, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.664 | 0.859 | 0.989 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.596 | 0.779 | 0.936 | 0.990 | 0.995 | 0.997 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.682 | 0.914 | 0.997 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 | 0.525 | 0.688 | 0.899 | 0.988 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.525 | 0.594 | 0.720 | 0.850 | 0.897 | 0.926 |
| QAE++ full score [as designed: clean training set] | 0.883 | 0.903 | 0.926 | 0.958 | 0.975 | 0.982 |
| QAE++ fidelity only [as designed: clean training set] | 0.929 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.843 | 0.875 | 0.917 | 0.961 | 0.974 | 0.981 |
| QAE++ fidelity only [poisoned training set] | 0.897 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.863 | 0.901 | 0.935 | 0.971 | 0.985 | 0.986 |
| QAE++ fidelity only [trusted set only] | 0.925 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.569 | 0.724 | 0.860 | 0.951 | 0.974 | 0.982 |
| QSentry-PCA (best d,K) | 0.535 | 0.420 | 0.868 | 0.944 | 0.968 | 0.976 |
| Spectral signature | 0.495 | 0.548 | 0.662 | 0.736 | 0.760 | 0.778 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.15 / 0.24 | 0.46 / 0.65 | 0.95 / 0.86 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.11 / 0.13 | 0.30 / 0.55 | 0.69 / 0.78 | 0.97 / 0.88 | 0.99 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.25 | 0.61 / 0.72 | 0.99 / 0.93 | 1.00 / 0.97 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.16 | 0.07 / 0.12 | 0.16 / 0.34 | 0.53 / 0.73 | 0.95 / 0.84 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.13 | 0.10 / 0.30 | 0.23 / 0.33 | 0.45 / 0.56 | 0.57 / 0.69 | 0.68 / 0.78 |
| QAE++ full score [as designed: clean training set] | 0.31 / 0.58 | 0.16 / 0.21 | 0.25 / 0.40 | 0.48 / 0.87 | 1.00 / 0.89 | 1.00 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.68 / 0.73 | 0.99 / 0.94 | 1.00 / 0.96 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.17 / 0.47 | 0.11 / 0.30 | 0.16 / 0.79 | 0.89 / 0.89 | 1.00 / 0.86 | 1.00 / 0.86 |
| QAE++ fidelity only [poisoned training set] | 0.65 / 0.59 | 0.97 / 0.94 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.90 | 1.00 / 0.89 |
| QAE++ full score [trusted set only] | 0.20 / 0.44 | 0.14 / 0.25 | 0.21 / 0.88 | 1.00 / 0.92 | 1.00 / 0.85 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.75 / 0.81 | 0.99 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.09 / 0.42 | 0.19 / 0.55 | 0.48 / 0.69 | 0.80 / 0.84 | 0.88 / 0.88 | 0.92 / 0.90 |
| QSentry-PCA (best d,K) | 0.07 / 0.39 | 0.02 / 0.23 | 0.50 / 0.70 | 0.77 / 0.81 | 0.86 / 0.87 | 0.89 / 0.88 |
| Spectral signature | 0.04 / 0.35 | 0.09 / 0.39 | 0.19 / 0.49 | 0.30 / 0.56 | 0.38 / 0.57 | 0.42 / 0.58 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.681 ± 0.059 | 0.910 ± 0.037 | 0.991 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.594 ± 0.102 | 0.800 ± 0.078 | 0.940 ± 0.016 | 0.996 ± 0.001 | 0.996 ± 0.001 | 0.997 ± 0.001 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.695 ± 0.080 | 0.926 ± 0.032 | 0.997 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.497 ± 0.040 | 0.534 ± 0.077 | 0.714 ± 0.054 | 0.894 ± 0.035 | 0.989 ± 0.008 | 0.996 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.510 ± 0.086 | 0.600 ± 0.062 | 0.697 ± 0.042 | 0.860 ± 0.061 | 0.898 ± 0.019 | 0.920 ± 0.019 |
| QAE++ full score [as designed: clean training set] | 0.860 ± 0.036 | 0.903 ± 0.016 | 0.924 ± 0.007 | 0.963 ± 0.005 | 0.987 ± 0.001 | 0.991 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.908 ± 0.035 | 0.994 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.823 ± 0.054 | 0.885 ± 0.003 | 0.907 ± 0.008 | 0.957 ± 0.002 | 0.988 ± 0.000 | 0.985 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.877 ± 0.046 | 0.992 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.839 ± 0.024 | 0.898 ± 0.008 | 0.937 ± 0.005 | 0.975 ± 0.001 | 0.993 ± 0.000 | 0.990 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.903 ± 0.031 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.599 ± 0.090 | 0.654 ± 0.061 | 0.744 ± 0.070 | 0.760 ± 0.070 | 0.807 ± 0.076 | 0.816 ± 0.102 |
| QSentry-PCA (best d,K) | 0.575 ± 0.059 | 0.566 ± 0.062 | 0.689 ± 0.077 | 0.637 ± 0.059 | 0.717 ± 0.179 | 0.586 ± 0.037 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | -8.03 | +0.000 | -0.229 |
| <X3> | -7.79 | +0.848 | +0.394 |
| <X4X5> | -6.07 | +0.390 | -0.368 |
| <X7> | -4.82 | +0.818 | +0.429 |
| <Z3Z4> | +4.80 | +0.016 | +0.297 |
| <X4Y5> | -4.42 | +0.000 | -0.163 |
| <Y4Z5> | -3.58 | +0.000 | -0.291 |
| <Z4Z5> | +3.52 | -0.669 | -0.004 |
| <Y5Z6> | +3.47 | +0.000 | +0.113 |
| <Y2> | -3.41 | +0.000 | -0.078 |
| <Y1X2> | +3.33 | +0.000 | +0.209 |
| <X2Z3> | +3.23 | +0.009 | +0.292 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

