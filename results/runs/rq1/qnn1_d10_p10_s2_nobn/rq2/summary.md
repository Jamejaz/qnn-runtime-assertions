# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.631, "acc_original": 0.978}, "6": {"acc_reconstruction": 0.781, "acc_original": 0.978}, "7": {"acc_reconstruction": 0.908, "acc_original": 0.978}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.820 | 0.975 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.642 | 0.863 | 0.980 | 0.997 | 0.998 | 0.999 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.850 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 | 0.566 | 0.718 | 0.903 | 0.988 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.541 | 0.649 | 0.755 | 0.891 | 0.922 | 0.936 |
| QAE++ full score [as designed: clean training set] | 0.825 | 0.872 | 0.934 | 0.960 | 0.966 | 0.967 |
| QAE++ fidelity only [as designed: clean training set] | 0.922 | 0.994 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.785 | 0.856 | 0.925 | 0.943 | 0.948 | 0.951 |
| QAE++ fidelity only [poisoned training set] | 0.897 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.828 | 0.890 | 0.943 | 0.964 | 0.965 | 0.967 |
| QAE++ fidelity only [trusted set only] | 0.936 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.638 | 0.820 | 0.944 | 0.988 | 0.993 | 0.995 |
| QSentry-PCA (best d,K) | 0.693 | 0.818 | 0.947 | 0.985 | 0.992 | 0.994 |
| Spectral signature | 0.460 | 0.558 | 0.708 | 0.791 | 0.823 | 0.831 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.36 / 0.50 | 0.86 / 0.87 | 1.00 / 0.87 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.17 | 0.48 / 0.68 | 0.90 / 0.89 | 0.99 / 0.89 | 1.00 / 0.89 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.46 / 0.55 | 0.99 / 0.93 | 1.00 / 0.93 | 1.00 / 0.97 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.10 | 0.08 / 0.16 | 0.23 / 0.33 | 0.55 / 0.72 | 0.95 / 0.89 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.13 | 0.15 / 0.17 | 0.20 / 0.44 | 0.45 / 0.73 | 0.56 / 0.78 | 0.63 / 0.80 |
| QAE++ full score [as designed: clean training set] | 0.27 / 0.36 | 0.35 / 0.46 | 0.46 / 0.57 | 0.62 / 0.89 | 0.76 / 0.89 | 0.84 / 0.89 |
| QAE++ fidelity only [as designed: clean training set] | 0.65 / 0.71 | 0.98 / 0.94 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.19 / 0.31 | 0.26 / 0.44 | 0.34 / 0.65 | 0.42 / 0.87 | 0.44 / 0.88 | 0.48 / 0.89 |
| QAE++ fidelity only [poisoned training set] | 0.63 / 0.60 | 0.97 / 0.93 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.88 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.24 / 0.38 | 0.35 / 0.47 | 0.45 / 0.61 | 0.69 / 0.87 | 0.78 / 0.89 | 0.87 / 0.89 |
| QAE++ fidelity only [trusted set only] | 0.79 / 0.83 | 0.99 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.13 / 0.47 | 0.37 / 0.64 | 0.77 / 0.82 | 0.94 / 0.92 | 0.97 / 0.94 | 0.97 / 0.95 |
| QSentry-PCA (best d,K) | 0.18 / 0.49 | 0.38 / 0.62 | 0.76 / 0.82 | 0.92 / 0.90 | 0.96 / 0.92 | 0.97 / 0.93 |
| Spectral signature | 0.03 / 0.31 | 0.08 / 0.40 | 0.24 / 0.53 | 0.42 / 0.60 | 0.52 / 0.61 | 0.54 / 0.62 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.809 ± 0.051 | 0.975 ± 0.014 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.641 ± 0.067 | 0.896 ± 0.027 | 0.983 ± 0.005 | 0.999 ± 0.001 | 0.998 ± 0.001 | 0.999 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.840 ± 0.067 | 0.995 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 ± 0.065 | 0.535 ± 0.056 | 0.750 ± 0.037 | 0.900 ± 0.032 | 0.992 ± 0.002 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.554 ± 0.040 | 0.665 ± 0.053 | 0.732 ± 0.060 | 0.909 ± 0.029 | 0.947 ± 0.014 | 0.958 ± 0.021 |
| QAE++ full score [as designed: clean training set] | 0.782 ± 0.033 | 0.872 ± 0.012 | 0.937 ± 0.014 | 0.968 ± 0.002 | 0.976 ± 0.001 | 0.979 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.900 ± 0.032 | 0.992 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.783 ± 0.038 | 0.856 ± 0.029 | 0.937 ± 0.010 | 0.958 ± 0.007 | 0.972 ± 0.004 | 0.975 ± 0.003 |
| QAE++ fidelity only [poisoned training set] | 0.878 ± 0.039 | 0.991 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.831 ± 0.035 | 0.887 ± 0.012 | 0.947 ± 0.008 | 0.972 ± 0.006 | 0.983 ± 0.003 | 0.983 ± 0.003 |
| QAE++ fidelity only [trusted set only] | 0.923 ± 0.029 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.668 ± 0.081 | 0.755 ± 0.050 | 0.886 ± 0.068 | 0.953 ± 0.022 | 0.966 ± 0.019 | 0.979 ± 0.010 |
| QSentry-PCA (best d,K) | 0.635 ± 0.031 | 0.740 ± 0.073 | 0.903 ± 0.039 | 0.952 ± 0.021 | 0.960 ± 0.022 | 0.980 ± 0.018 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -12.17 | +0.848 | +0.203 |
| <X7> | -12.03 | +0.818 | -0.127 |
| <Y3> | +11.77 | +0.000 | +0.478 |
| <X6X7> | -6.95 | +0.494 | -0.087 |
| <Z3Z4> | +6.67 | +0.016 | +0.367 |
| <Y4Z5> | -6.22 | +0.000 | -0.091 |
| <Y4X5> | -6.20 | +0.000 | -0.193 |
| <Z4Y5> | -6.08 | +0.000 | -0.199 |
| <Y7> | -5.82 | +0.000 | -0.554 |
| <Z7> | +5.59 | +0.002 | +0.436 |
| <Y1Z2> | +5.42 | +0.000 | +0.234 |
| <Z4X5> | -5.00 | -0.031 | -0.432 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

