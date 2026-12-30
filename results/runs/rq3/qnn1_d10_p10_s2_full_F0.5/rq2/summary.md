# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.507, "acc_original": 0.985}, "6": {"acc_reconstruction": 0.804, "acc_original": 0.985}, "7": {"acc_reconstruction": 0.914, "acc_original": 0.985}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.598 | 0.755 | 0.922 | 0.998 | 1.000 | 0.998 |
| Shadow, input state, Z only + IF  [ablation] | 0.548 | 0.679 | 0.813 | 0.922 | 0.941 | 0.957 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.608 | 0.776 | 0.967 | 0.999 | 1.000 | 0.983 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.512 | 0.543 | 0.655 | 0.834 | 0.953 | 0.989 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 | 0.554 | 0.659 | 0.805 | 0.877 | 0.910 |
| QAE++ full score [as designed: clean training set] | 0.799 | 0.833 | 0.841 | 0.888 | 0.920 | 0.932 |
| QAE++ fidelity only [as designed: clean training set] | 0.850 | 0.964 | 0.993 | 0.998 | 0.998 | 0.999 |
| QAE++ full score [poisoned training set] | 0.714 | 0.770 | 0.805 | 0.876 | 0.915 | 0.935 |
| QAE++ fidelity only [poisoned training set] | 0.763 | 0.923 | 0.987 | 0.996 | 0.997 | 0.998 |
| QAE++ full score [trusted set only] | 0.760 | 0.806 | 0.859 | 0.925 | 0.954 | 0.964 |
| QAE++ fidelity only [trusted set only] | 0.818 | 0.965 | 0.997 | 0.999 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.601 | 0.709 | 0.823 | 0.912 | 0.944 | 0.955 |
| QSentry-PCA (best d,K) | 0.599 | 0.712 | 0.440 | 0.862 | 0.885 | 0.895 |
| Spectral signature | 0.510 | 0.537 | 0.570 | 0.590 | 0.601 | 0.605 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.17 | 0.25 / 0.47 | 0.65 / 0.76 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.09 | 0.18 / 0.39 | 0.36 / 0.52 | 0.62 / 0.76 | 0.69 / 0.81 | 0.75 / 0.83 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.12 / 0.16 | 0.30 / 0.44 | 0.82 / 0.85 | 1.00 / 0.97 | 1.00 / 0.93 | 0.90 / 0.87 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.08 | 0.08 / 0.12 | 0.14 / 0.24 | 0.36 / 0.36 | 0.72 / 0.82 | 0.95 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.08 / 0.21 | 0.15 / 0.20 | 0.36 / 0.51 | 0.52 / 0.68 | 0.60 / 0.73 |
| QAE++ full score [as designed: clean training set] | 0.17 / 0.27 | 0.12 / 0.23 | 0.16 / 0.25 | 0.26 / 0.49 | 0.33 / 0.55 | 0.37 / 0.76 |
| QAE++ fidelity only [as designed: clean training set] | 0.44 / 0.52 | 0.81 / 0.84 | 0.98 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.07 / 0.16 | 0.09 / 0.13 | 0.12 / 0.21 | 0.17 / 0.34 | 0.25 / 0.50 | 0.32 / 0.52 |
| QAE++ fidelity only [poisoned training set] | 0.32 / 0.32 | 0.65 / 0.69 | 0.94 / 0.89 | 1.00 / 0.86 | 1.00 / 0.88 | 1.00 / 0.89 |
| QAE++ full score [trusted set only] | 0.10 / 0.17 | 0.08 / 0.13 | 0.16 / 0.36 | 0.28 / 0.28 | 0.45 / 0.59 | 0.72 / 0.56 |
| QAE++ fidelity only [trusted set only] | 0.49 / 0.61 | 0.83 / 0.86 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.09 / 0.40 | 0.16 / 0.54 | 0.36 / 0.62 | 0.61 / 0.76 | 0.74 / 0.81 | 0.79 / 0.83 |
| QSentry-PCA (best d,K) | 0.09 / 0.45 | 0.18 / 0.54 | 0.02 / 0.26 | 0.45 / 0.65 | 0.51 / 0.68 | 0.55 / 0.68 |
| Spectral signature | 0.05 / 0.37 | 0.07 / 0.39 | 0.09 / 0.42 | 0.11 / 0.44 | 0.12 / 0.44 | 0.13 / 0.44 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.579 ± 0.087 | 0.821 ± 0.033 | 0.927 ± 0.012 | 0.998 ± 0.001 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.545 ± 0.082 | 0.712 ± 0.064 | 0.833 ± 0.033 | 0.914 ± 0.019 | 0.928 ± 0.015 | 0.950 ± 0.010 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.607 ± 0.060 | 0.806 ± 0.037 | 0.968 ± 0.019 | 0.999 ± 0.000 | 1.000 ± 0.000 | 0.985 ± 0.003 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 ± 0.064 | 0.554 ± 0.065 | 0.634 ± 0.054 | 0.878 ± 0.049 | 0.956 ± 0.013 | 0.990 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.546 ± 0.032 | 0.548 ± 0.062 | 0.683 ± 0.060 | 0.807 ± 0.042 | 0.867 ± 0.036 | 0.887 ± 0.038 |
| QAE++ full score [as designed: clean training set] | 0.783 ± 0.027 | 0.832 ± 0.021 | 0.859 ± 0.026 | 0.922 ± 0.007 | 0.946 ± 0.005 | 0.953 ± 0.005 |
| QAE++ fidelity only [as designed: clean training set] | 0.824 ± 0.035 | 0.955 ± 0.012 | 0.994 ± 0.003 | 0.997 ± 0.001 | 0.998 ± 0.001 | 0.998 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.726 ± 0.040 | 0.752 ± 0.029 | 0.785 ± 0.020 | 0.876 ± 0.012 | 0.941 ± 0.005 | 0.957 ± 0.005 |
| QAE++ fidelity only [poisoned training set] | 0.740 ± 0.050 | 0.903 ± 0.033 | 0.985 ± 0.010 | 0.997 ± 0.001 | 0.999 ± 0.001 | 0.999 ± 0.000 |
| QAE++ full score [trusted set only] | 0.737 ± 0.034 | 0.814 ± 0.028 | 0.867 ± 0.009 | 0.932 ± 0.003 | 0.966 ± 0.002 | 0.979 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.784 ± 0.049 | 0.954 ± 0.020 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.572 ± 0.060 | 0.619 ± 0.041 | 0.733 ± 0.088 | 0.800 ± 0.062 | 0.838 ± 0.052 | 0.826 ± 0.047 |
| QSentry-PCA (best d,K) | 0.588 ± 0.056 | 0.627 ± 0.075 | 0.774 ± 0.045 | 0.811 ± 0.022 | 0.799 ± 0.046 | 0.814 ± 0.041 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y7> | +8.25 | +0.000 | +0.150 |
| <Z3X4> | +8.13 | -0.001 | +0.450 |
| <Y3> | +7.64 | +0.000 | +0.115 |
| <X2Y3> | +6.11 | +0.000 | +0.098 |
| <X6Y7> | +4.80 | +0.000 | +0.124 |
| <X3> | -4.67 | +0.848 | +0.585 |
| <Z3Y4> | +3.97 | +0.000 | +0.109 |
| <Z1Y2> | +3.75 | +0.000 | +0.110 |
| <Y5Z6> | -3.62 | +0.000 | -0.407 |
| <X1Y2> | +3.55 | +0.000 | +0.163 |
| <Z4Y5> | +2.89 | +0.000 | +0.369 |
| <Z7Y0> | +2.62 | +0.000 | +0.103 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

