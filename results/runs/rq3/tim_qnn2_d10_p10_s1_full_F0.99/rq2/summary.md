# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.987, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.935, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.975, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.754 | 0.914 | 0.967 | 0.998 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.608 | 0.821 | 0.957 | 0.991 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.851 | 0.946 | 0.985 | 0.999 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.506 | 0.582 | 0.752 | 0.925 | 0.988 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.506 | 0.518 | 0.617 | 0.803 | 0.964 | 0.983 |
| QAE++ full score [as designed: clean training set] | 0.675 | 0.815 | 0.882 | 0.841 | 0.853 | 0.946 |
| QAE++ fidelity only [as designed: clean training set] | 0.681 | 0.846 | 0.966 | 0.996 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.669 | 0.798 | 0.859 | 0.844 | 0.833 | 0.934 |
| QAE++ fidelity only [poisoned training set] | 0.675 | 0.834 | 0.955 | 0.994 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.848 | 0.925 | 0.934 | 0.895 | 0.896 | 0.964 |
| QAE++ fidelity only [trusted set only] | 0.855 | 0.948 | 0.992 | 0.999 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.564 | 0.576 | 0.781 | 0.943 | 0.992 | 1.000 |
| QSentry-PCA (best d,K) | 0.551 | 0.527 | 0.800 | 0.947 | 0.994 | 1.000 |
| Spectral signature | 0.452 | 0.467 | 0.580 | 0.831 | 0.950 | 0.994 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.32 / 0.42 | 0.76 / 0.70 | 0.89 / 0.76 | 0.98 / 0.91 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.17 / 0.25 | 0.49 / 0.57 | 0.86 / 0.79 | 0.96 / 0.82 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.57 / 0.63 | 0.83 / 0.77 | 0.94 / 0.86 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.07 | 0.08 / 0.17 | 0.28 / 0.40 | 0.75 / 0.74 | 0.94 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.08 | 0.06 / 0.12 | 0.10 / 0.16 | 0.33 / 0.47 | 0.85 / 0.81 | 0.94 / 0.79 |
| QAE++ full score [as designed: clean training set] | 0.19 / 0.26 | 0.32 / 0.41 | 0.08 / 0.34 | 0.05 / 0.05 | 0.04 / 0.07 | 0.40 / 0.52 |
| QAE++ fidelity only [as designed: clean training set] | 0.28 / 0.26 | 0.56 / 0.59 | 0.87 / 0.84 | 0.99 / 0.89 | 1.00 / 0.88 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.21 / 0.25 | 0.30 / 0.51 | 0.07 / 0.60 | 0.06 / 0.07 | 0.03 / 0.06 | 0.19 / 0.34 |
| QAE++ fidelity only [poisoned training set] | 0.27 / 0.24 | 0.53 / 0.56 | 0.83 / 0.81 | 0.98 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.66 / 0.72 | 0.81 / 0.78 | 0.46 / 0.21 | 0.06 / 0.45 | 0.03 / 0.46 | 0.76 / 0.77 |
| QAE++ fidelity only [trusted set only] | 0.73 / 0.74 | 0.86 / 0.85 | 0.96 / 0.82 | 0.99 / 0.92 | 1.00 / 0.85 | 1.00 / 0.93 |
| QSentry-ICA (best d,K) | 0.08 / 0.28 | 0.07 / 0.30 | 0.26 / 0.47 | 0.69 / 0.70 | 0.97 / 0.90 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.07 / 0.26 | 0.04 / 0.26 | 0.30 / 0.48 | 0.69 / 0.69 | 0.97 / 0.89 | 1.00 / 1.00 |
| Spectral signature | 0.02 / 0.15 | 0.03 / 0.18 | 0.10 / 0.28 | 0.44 / 0.53 | 0.82 / 0.71 | 0.96 / 0.78 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.730 ± 0.102 | 0.914 ± 0.160 | 0.986 ± 0.025 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.636 ± 0.070 | 0.797 ± 0.140 | 0.970 ± 0.045 | 0.998 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.804 ± 0.165 | 0.944 ± 0.138 | 0.968 ± 0.089 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.608 ± 0.035 | 0.592 ± 0.188 | 0.814 ± 0.066 | 0.966 ± 0.052 | 0.990 ± 0.025 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.653 ± 0.197 | 0.530 ± 0.225 | 0.687 ± 0.099 | 0.831 ± 0.174 | 0.948 ± 0.095 | 0.985 ± 0.009 |
| QAE++ full score [as designed: clean training set] | 0.635 ± 0.166 | 0.805 ± 0.043 | 0.863 ± 0.082 | 0.847 ± 0.013 | 0.874 ± 0.010 | 0.928 ± 0.013 |
| QAE++ fidelity only [as designed: clean training set] | 0.637 ± 0.116 | 0.830 ± 0.085 | 0.958 ± 0.077 | 0.996 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.591 ± 0.129 | 0.785 ± 0.078 | 0.841 ± 0.091 | 0.836 ± 0.016 | 0.864 ± 0.015 | 0.920 ± 0.011 |
| QAE++ fidelity only [poisoned training set] | 0.632 ± 0.118 | 0.807 ± 0.063 | 0.953 ± 0.085 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.741 ± 0.171 | 0.959 ± 0.019 | 0.950 ± 0.022 | 0.904 ± 0.030 | 0.882 ± 0.023 | 0.957 ± 0.011 |
| QAE++ fidelity only [trusted set only] | 0.772 ± 0.162 | 0.989 ± 0.012 | 0.999 ± 0.002 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.683 ± 0.110 | 0.687 ± 0.103 | 0.705 ± 0.112 | 0.837 ± 0.206 | 0.950 ± 0.105 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.613 ± 0.099 | 0.541 ± 0.131 | 0.697 ± 0.178 | 0.896 ± 0.062 | 0.990 ± 0.012 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | +31.28 | -0.000 | +0.068 |
| <X2Z3> | +20.39 | -0.000 | +0.092 |
| <Y2Z3> | -13.33 | +0.000 | -0.005 |
| <Z1Y2> | -11.07 | +0.000 | -0.005 |
| <Z1X2> | +11.00 | +0.000 | +0.088 |
| <Z7Y0> | -6.84 | +0.000 | -0.001 |
| <Y5Z6> | +6.83 | +0.000 | +0.001 |
| <X6Z7> | +6.74 | -0.000 | +0.107 |
| <Z7X0> | -5.44 | +0.000 | -0.051 |
| <Y6Z7> | -5.33 | +0.000 | -0.002 |
| <Z5X6> | +5.22 | -0.000 | +0.102 |
| <Y0Z1> | -4.95 | +0.000 | -0.001 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

