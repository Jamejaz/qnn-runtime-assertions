# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.908, "acc_original": 0.988}, "6": {"acc_reconstruction": 0.94, "acc_original": 0.988}, "7": {"acc_reconstruction": 0.987, "acc_original": 0.988}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.693 | 0.959 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.613 | 0.825 | 0.958 | 0.985 | 0.996 | 0.996 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.803 | 0.979 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.510 | 0.528 | 0.679 | 0.873 | 0.991 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.526 | 0.596 | 0.713 | 0.822 | 0.871 | 0.899 |
| QAE++ full score [as designed: clean training set] | 0.816 | 0.854 | 0.885 | 0.941 | 0.962 | 0.969 |
| QAE++ fidelity only [as designed: clean training set] | 0.891 | 0.989 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.643 | 0.685 | 0.674 | 0.710 | 0.738 | 0.754 |
| QAE++ fidelity only [poisoned training set] | 0.685 | 0.796 | 0.876 | 0.906 | 0.917 | 0.919 |
| QAE++ full score [trusted set only] | 0.821 | 0.859 | 0.890 | 0.955 | 0.966 | 0.973 |
| QAE++ fidelity only [trusted set only] | 0.889 | 0.989 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.605 | 0.713 | 0.860 | 0.938 | 0.964 | 0.973 |
| QSentry-PCA (best d,K) | 0.575 | 0.728 | 0.867 | 0.938 | 0.957 | 0.965 |
| Spectral signature | 0.488 | 0.533 | 0.641 | 0.676 | 0.691 | 0.693 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.18 / 0.34 | 0.81 / 0.84 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.11 / 0.11 | 0.37 / 0.60 | 0.75 / 0.81 | 0.93 / 0.89 | 0.99 / 0.92 | 0.99 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.35 / 0.38 | 0.89 / 0.88 | 1.00 / 0.92 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.12 | 0.06 / 0.16 | 0.15 / 0.33 | 0.47 / 0.56 | 0.96 / 0.90 | 1.00 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.20 | 0.11 / 0.20 | 0.23 / 0.36 | 0.43 / 0.60 | 0.55 / 0.68 | 0.61 / 0.73 |
| QAE++ full score [as designed: clean training set] | 0.11 / 0.54 | 0.13 / 0.21 | 0.15 / 0.37 | 0.24 / 0.49 | 0.89 / 0.89 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.62 / 0.74 | 0.96 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.06 / 0.21 | 0.07 / 0.13 | 0.08 / 0.18 | 0.08 / 0.17 | 0.08 / 0.09 | 0.07 / 0.11 |
| QAE++ fidelity only [poisoned training set] | 0.17 / 0.25 | 0.31 / 0.47 | 0.51 / 0.67 | 0.59 / 0.70 | 0.62 / 0.72 | 0.65 / 0.74 |
| QAE++ full score [trusted set only] | 0.12 / 0.09 | 0.13 / 0.23 | 0.17 / 0.37 | 0.46 / 0.58 | 0.98 / 0.86 | 1.00 / 0.84 |
| QAE++ fidelity only [trusted set only] | 0.61 / 0.73 | 0.95 / 0.93 | 1.00 / 0.91 | 1.00 / 0.86 | 1.00 / 0.89 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.07 / 0.45 | 0.16 / 0.54 | 0.48 / 0.68 | 0.74 / 0.80 | 0.84 / 0.85 | 0.87 / 0.87 |
| QSentry-PCA (best d,K) | 0.06 / 0.43 | 0.21 / 0.53 | 0.49 / 0.70 | 0.72 / 0.81 | 0.80 / 0.84 | 0.83 / 0.86 |
| Spectral signature | 0.05 / 0.34 | 0.08 / 0.37 | 0.21 / 0.47 | 0.31 / 0.49 | 0.36 / 0.50 | 0.39 / 0.50 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.669 ± 0.051 | 0.953 ± 0.033 | 0.998 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.626 ± 0.047 | 0.845 ± 0.024 | 0.974 ± 0.006 | 0.985 ± 0.008 | 0.995 ± 0.003 | 0.995 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.801 ± 0.010 | 0.978 ± 0.008 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.475 ± 0.036 | 0.470 ± 0.057 | 0.715 ± 0.052 | 0.869 ± 0.046 | 0.991 ± 0.008 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.542 ± 0.048 | 0.595 ± 0.106 | 0.718 ± 0.021 | 0.824 ± 0.024 | 0.865 ± 0.040 | 0.901 ± 0.035 |
| QAE++ full score [as designed: clean training set] | 0.774 ± 0.044 | 0.855 ± 0.010 | 0.883 ± 0.016 | 0.950 ± 0.006 | 0.975 ± 0.001 | 0.983 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.860 ± 0.053 | 0.990 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.599 ± 0.041 | 0.612 ± 0.044 | 0.682 ± 0.019 | 0.716 ± 0.054 | 0.733 ± 0.047 | 0.751 ± 0.041 |
| QAE++ fidelity only [poisoned training set] | 0.660 ± 0.037 | 0.779 ± 0.031 | 0.859 ± 0.049 | 0.911 ± 0.023 | 0.916 ± 0.025 | 0.920 ± 0.025 |
| QAE++ full score [trusted set only] | 0.793 ± 0.036 | 0.860 ± 0.017 | 0.900 ± 0.015 | 0.957 ± 0.004 | 0.981 ± 0.001 | 0.986 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.858 ± 0.056 | 0.988 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.629 ± 0.055 | 0.638 ± 0.079 | 0.807 ± 0.039 | 0.900 ± 0.031 | 0.903 ± 0.029 | 0.898 ± 0.024 |
| QSentry-PCA (best d,K) | 0.567 ± 0.063 | 0.570 ± 0.042 | 0.703 ± 0.203 | 0.895 ± 0.027 | 0.892 ± 0.031 | 0.874 ± 0.053 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -12.45 | +0.818 | +0.051 |
| <Y5Z6> | -11.45 | +0.000 | -0.419 |
| <X5Z6> | -6.33 | +0.029 | -0.590 |
| <Y7> | -5.92 | +0.000 | -0.517 |
| <X3> | -5.88 | +0.848 | +0.448 |
| <Z3Y4> | +5.58 | +0.000 | +0.116 |
| <X6> | -5.10 | +0.444 | -0.038 |
| <Y2Z3> | +5.01 | +0.000 | +0.104 |
| <X6X7> | -4.92 | +0.494 | +0.081 |
| <Z3X4> | +4.39 | -0.001 | +0.184 |
| <Z3> | +4.34 | +0.012 | +0.373 |
| <Y2> | +3.95 | +0.000 | +0.105 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

