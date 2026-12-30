# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.997, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.983, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.993, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.772 | 0.928 | 0.980 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.605 | 0.811 | 0.958 | 0.994 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.871 | 0.953 | 0.991 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.512 | 0.552 | 0.663 | 0.932 | 0.987 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.585 | 0.687 | 0.928 | 0.986 | 0.997 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.794 | 0.893 | 0.895 | 0.836 | 0.820 | 0.912 |
| QAE++ fidelity only [as designed: clean training set] | 0.807 | 0.935 | 0.980 | 0.996 | 0.999 | 1.000 |
| QAE++ full score [poisoned training set] | 0.802 | 0.895 | 0.894 | 0.837 | 0.769 | 0.922 |
| QAE++ fidelity only [poisoned training set] | 0.807 | 0.936 | 0.981 | 0.998 | 0.998 | 1.000 |
| QAE++ full score [trusted set only] | 0.942 | 0.970 | 0.954 | 0.937 | 0.956 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.955 | 0.996 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.610 | 0.883 | 0.972 | 0.995 | 0.997 | 0.998 |
| QSentry-PCA (best d,K) | 0.407 | 0.857 | 0.967 | 0.989 | 0.997 | 0.997 |
| Spectral signature | 0.558 | 0.731 | 0.899 | 0.941 | 0.960 | 0.967 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.35 / 0.46 | 0.77 / 0.76 | 0.92 / 0.76 | 0.99 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.23 | 0.51 / 0.55 | 0.87 / 0.80 | 0.97 / 0.90 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.61 / 0.65 | 0.84 / 0.77 | 0.96 / 0.90 | 0.99 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.07 | 0.08 / 0.12 | 0.14 / 0.21 | 0.78 / 0.76 | 0.94 / 0.85 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.12 / 0.19 | 0.23 / 0.32 | 0.76 / 0.75 | 0.94 / 0.86 | 0.99 / 0.87 | 1.00 / 0.88 |
| QAE++ full score [as designed: clean training set] | 0.38 / 0.42 | 0.46 / 0.66 | 0.12 / 0.19 | 0.06 / 0.07 | 0.05 / 0.12 | 0.07 / 0.11 |
| QAE++ fidelity only [as designed: clean training set] | 0.43 / 0.55 | 0.74 / 0.76 | 0.93 / 0.85 | 0.99 / 0.83 | 0.99 / 0.86 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.38 / 0.44 | 0.55 / 0.12 | 0.10 / 0.09 | 0.09 / 0.19 | 0.05 / 0.10 | 0.10 / 0.15 |
| QAE++ fidelity only [poisoned training set] | 0.44 / 0.55 | 0.75 / 0.76 | 0.91 / 0.80 | 0.99 / 0.89 | 0.99 / 0.86 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.83 / 0.80 | 0.86 / 0.81 | 0.63 / 0.75 | 0.54 / 0.57 | 0.69 / 0.68 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.86 / 0.86 | 0.98 / 0.91 | 1.00 / 0.90 | 1.00 / 0.93 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.10 / 0.33 | 0.52 / 0.60 | 0.88 / 0.84 | 0.97 / 0.92 | 0.98 / 0.95 | 0.97 / 0.89 |
| QSentry-PCA (best d,K) | 0.03 / 0.19 | 0.45 / 0.55 | 0.86 / 0.81 | 0.94 / 0.91 | 0.98 / 0.95 | 0.97 / 0.91 |
| Spectral signature | 0.09 / 0.24 | 0.30 / 0.41 | 0.69 / 0.64 | 0.85 / 0.71 | 0.90 / 0.73 | 0.93 / 0.75 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.906 ± 0.067 | 0.907 ± 0.091 | 0.989 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.642 ± 0.133 | 0.815 ± 0.092 | 0.987 ± 0.017 | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.820 ± 0.221 | 0.964 ± 0.042 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.502 ± 0.144 | 0.526 ± 0.042 | 0.722 ± 0.189 | 0.907 ± 0.188 | 0.972 ± 0.077 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.635 ± 0.101 | 0.627 ± 0.172 | 0.880 ± 0.170 | 0.994 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.768 ± 0.147 | 0.883 ± 0.098 | 0.893 ± 0.038 | 0.837 ± 0.032 | 0.831 ± 0.025 | 0.924 ± 0.010 |
| QAE++ fidelity only [as designed: clean training set] | 0.776 ± 0.130 | 0.929 ± 0.072 | 0.992 ± 0.015 | 0.999 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.786 ± 0.163 | 0.918 ± 0.061 | 0.913 ± 0.037 | 0.813 ± 0.041 | 0.823 ± 0.036 | 0.929 ± 0.007 |
| QAE++ fidelity only [poisoned training set] | 0.776 ± 0.130 | 0.931 ± 0.070 | 0.992 ± 0.015 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.933 ± 0.089 | 0.962 ± 0.014 | 0.967 ± 0.020 | 0.951 ± 0.052 | 0.958 ± 0.027 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.949 ± 0.072 | 0.998 ± 0.003 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.740 ± 0.073 | 0.775 ± 0.095 | 0.886 ± 0.197 | 0.993 ± 0.015 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.675 ± 0.191 | 0.770 ± 0.071 | 0.798 ± 0.159 | 0.994 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | -42.43 | -0.000 | -0.052 |
| <Z4Y5> | -26.78 | +0.000 | -0.001 |
| <Z4X5> | -19.82 | -0.000 | -0.043 |
| <X3Z4> | -16.12 | +0.000 | -0.052 |
| <Y3Z4> | -15.09 | +0.000 | -0.002 |
| <Z6Y7> | +14.46 | +0.000 | +0.001 |
| <X2Z3> | +12.83 | -0.000 | +0.115 |
| <Z2X3> | -11.71 | -0.000 | -0.065 |
| <Y2Z3> | -9.99 | +0.000 | -0.002 |
| <Z2Y3> | -7.77 | +0.000 | -0.003 |
| <Z6X7> | +6.44 | +0.000 | +0.069 |
| <Z5X6> | -5.88 | -0.000 | -0.040 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

