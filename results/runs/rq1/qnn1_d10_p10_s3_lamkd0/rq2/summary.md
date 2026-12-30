# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.926, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.926, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.667 | 0.891 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.580 | 0.763 | 0.906 | 0.961 | 0.974 | 0.984 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.700 | 0.918 | 0.999 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.529 | 0.598 | 0.828 | 0.975 | 0.990 |
| Readout (Z, model output) + IF  [reference-set control] | 0.508 | 0.549 | 0.592 | 0.721 | 0.768 | 0.801 |
| QAE++ full score [as designed: clean training set] | 0.796 | 0.843 | 0.885 | 0.954 | 0.977 | 0.983 |
| QAE++ fidelity only [as designed: clean training set] | 0.861 | 0.981 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.760 | 0.823 | 0.875 | 0.951 | 0.969 | 0.974 |
| QAE++ fidelity only [poisoned training set] | 0.819 | 0.961 | 0.996 | 0.999 | 0.999 | 0.999 |
| QAE++ full score [trusted set only] | 0.826 | 0.867 | 0.912 | 0.973 | 0.986 | 0.988 |
| QAE++ fidelity only [trusted set only] | 0.894 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.559 | 0.553 | 0.620 | 0.837 | 0.869 | 0.875 |
| QSentry-PCA (best d,K) | 0.547 | 0.632 | 0.713 | 0.380 | 0.364 | 0.332 |
| Spectral signature | 0.465 | 0.469 | 0.455 | 0.446 | 0.444 | 0.446 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.15 / 0.30 | 0.56 / 0.70 | 0.99 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.10 | 0.28 / 0.51 | 0.53 / 0.65 | 0.77 / 0.83 | 0.84 / 0.87 | 0.91 / 0.88 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.20 / 0.23 | 0.63 / 0.71 | 1.00 / 0.92 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.06 / 0.18 | 0.09 / 0.29 | 0.38 / 0.57 | 0.85 / 0.86 | 0.97 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.13 | 0.08 / 0.24 | 0.10 / 0.20 | 0.25 / 0.27 | 0.26 / 0.44 | 0.35 / 0.52 |
| QAE++ full score [as designed: clean training set] | 0.12 / 0.20 | 0.10 / 0.16 | 0.12 / 0.42 | 0.52 / 0.91 | 1.00 / 0.87 | 1.00 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.55 / 0.69 | 0.91 / 0.90 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.10 / 0.10 | 0.10 / 0.17 | 0.11 / 0.23 | 0.41 / 0.88 | 1.00 / 0.86 | 1.00 / 0.91 |
| QAE++ fidelity only [poisoned training set] | 0.44 / 0.61 | 0.81 / 0.83 | 0.99 / 0.88 | 1.00 / 0.88 | 1.00 / 0.86 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.12 / 0.14 | 0.12 / 0.19 | 0.19 / 0.35 | 1.00 / 0.93 | 1.00 / 0.90 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.63 / 0.75 | 0.96 / 0.93 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.89 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.09 / 0.41 | 0.05 / 0.41 | 0.09 / 0.46 | 0.50 / 0.68 | 0.63 / 0.73 | 0.66 / 0.74 |
| QSentry-PCA (best d,K) | 0.08 / 0.36 | 0.12 / 0.44 | 0.21 / 0.51 | 0.01 / 0.24 | 0.01 / 0.22 | 0.01 / 0.17 |
| Spectral signature | 0.02 / 0.32 | 0.03 / 0.33 | 0.02 / 0.32 | 0.02 / 0.31 | 0.01 / 0.31 | 0.01 / 0.32 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.670 ± 0.104 | 0.914 ± 0.024 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.553 ± 0.049 | 0.767 ± 0.047 | 0.900 ± 0.040 | 0.956 ± 0.013 | 0.973 ± 0.010 | 0.985 ± 0.007 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.726 ± 0.054 | 0.935 ± 0.025 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.528 ± 0.075 | 0.539 ± 0.021 | 0.596 ± 0.019 | 0.822 ± 0.036 | 0.976 ± 0.010 | 0.991 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.505 ± 0.073 | 0.507 ± 0.045 | 0.594 ± 0.047 | 0.743 ± 0.067 | 0.779 ± 0.074 | 0.801 ± 0.077 |
| QAE++ full score [as designed: clean training set] | 0.745 ± 0.028 | 0.823 ± 0.027 | 0.921 ± 0.005 | 0.969 ± 0.002 | 0.983 ± 0.001 | 0.994 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.834 ± 0.036 | 0.981 ± 0.006 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.738 ± 0.053 | 0.807 ± 0.023 | 0.899 ± 0.010 | 0.965 ± 0.002 | 0.973 ± 0.001 | 0.984 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.797 ± 0.041 | 0.962 ± 0.016 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.817 ± 0.030 | 0.879 ± 0.015 | 0.928 ± 0.012 | 0.976 ± 0.003 | 0.989 ± 0.001 | 0.998 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.880 ± 0.035 | 0.991 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.590 ± 0.089 | 0.634 ± 0.040 | 0.636 ± 0.050 | 0.734 ± 0.061 | 0.791 ± 0.033 | 0.811 ± 0.016 |
| QSentry-PCA (best d,K) | 0.591 ± 0.064 | 0.591 ± 0.027 | 0.604 ± 0.050 | 0.737 ± 0.053 | 0.774 ± 0.023 | 0.787 ± 0.024 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3> | -6.73 | +0.012 | -0.435 |
| <Y3> | +6.06 | +0.000 | +0.220 |
| <X3> | -5.71 | +0.848 | +0.507 |
| <Y2X3> | -4.18 | +0.000 | -0.248 |
| <X6X7> | -3.86 | +0.494 | +0.142 |
| <X7> | -3.53 | +0.818 | +0.529 |
| <X2Y3> | +3.50 | +0.000 | +0.191 |
| <X1Y2> | -3.42 | +0.000 | -0.273 |
| <Y2> | -3.29 | +0.000 | -0.242 |
| <Y7> | +3.25 | +0.000 | +0.199 |
| <X6> | -3.10 | +0.444 | +0.089 |
| <Z4Y5> | -2.87 | +0.000 | -0.298 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

