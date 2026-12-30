# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.926, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.922, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.615 | 0.850 | 0.992 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.546 | 0.697 | 0.873 | 0.937 | 0.962 | 0.959 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.693 | 0.929 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 | 0.556 | 0.718 | 0.937 | 0.990 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 | 0.571 | 0.709 | 0.840 | 0.905 | 0.936 |
| QAE++ full score [as designed: clean training set] | 0.827 | 0.859 | 0.891 | 0.945 | 0.967 | 0.973 |
| QAE++ fidelity only [as designed: clean training set] | 0.903 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.771 | 0.831 | 0.873 | 0.934 | 0.960 | 0.968 |
| QAE++ fidelity only [poisoned training set] | 0.842 | 0.978 | 0.998 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.798 | 0.849 | 0.852 | 0.899 | 0.921 | 0.927 |
| QAE++ fidelity only [trusted set only] | 0.866 | 0.980 | 0.997 | 0.999 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.568 | 0.568 | 0.811 | 0.863 | 0.969 | 0.976 |
| QSentry-PCA (best d,K) | 0.573 | 0.324 | 0.804 | 0.894 | 0.965 | 0.975 |
| Spectral signature | 0.505 | 0.503 | 0.538 | 0.585 | 0.612 | 0.619 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.11 / 0.18 | 0.42 / 0.62 | 0.96 / 0.94 | 1.00 / 0.94 | 1.00 / 0.95 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.08 | 0.20 / 0.39 | 0.37 / 0.65 | 0.56 / 0.83 | 0.74 / 0.90 | 0.69 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.34 | 0.67 / 0.78 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.96 | 1.00 / 0.95 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.13 | 0.07 / 0.14 | 0.23 / 0.28 | 0.71 / 0.71 | 0.96 / 0.93 | 1.00 / 0.93 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.10 | 0.08 / 0.21 | 0.21 / 0.30 | 0.42 / 0.59 | 0.56 / 0.75 | 0.69 / 0.82 |
| QAE++ full score [as designed: clean training set] | 0.11 / 0.11 | 0.09 / 0.18 | 0.08 / 0.70 | 0.11 / 0.58 | 1.00 / 0.96 | 1.00 / 0.96 |
| QAE++ fidelity only [as designed: clean training set] | 0.66 / 0.79 | 0.98 / 0.94 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.92 |
| QAE++ full score [poisoned training set] | 0.08 / 0.31 | 0.07 / 0.15 | 0.06 / 0.10 | 0.04 / 0.07 | 1.00 / 0.71 | 1.00 / 0.96 |
| QAE++ fidelity only [poisoned training set] | 0.48 / 0.46 | 0.88 / 0.90 | 1.00 / 0.94 | 1.00 / 0.93 | 1.00 / 0.94 | 1.00 / 0.93 |
| QAE++ full score [trusted set only] | 0.10 / 0.13 | 0.12 / 0.18 | 0.10 / 0.19 | 0.08 / 0.11 | 0.08 / 0.13 | 0.06 / 0.50 |
| QAE++ fidelity only [trusted set only] | 0.51 / 0.58 | 0.91 / 0.89 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.09 / 0.51 | 0.09 / 0.51 | 0.41 / 0.67 | 0.61 / 0.72 | 0.86 / 0.89 | 0.89 / 0.91 |
| QSentry-PCA (best d,K) | 0.09 / 0.51 | 0.01 / 0.32 | 0.39 / 0.64 | 0.64 / 0.74 | 0.83 / 0.87 | 0.89 / 0.89 |
| Spectral signature | 0.05 / 0.51 | 0.05 / 0.50 | 0.06 / 0.53 | 0.05 / 0.56 | 0.05 / 0.60 | 0.04 / 0.61 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.650 ± 0.028 | 0.891 ± 0.050 | 0.996 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 ± 0.051 | 0.712 ± 0.071 | 0.895 ± 0.026 | 0.972 ± 0.012 | 0.989 ± 0.002 | 0.988 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.700 ± 0.066 | 0.932 ± 0.014 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.538 ± 0.019 | 0.556 ± 0.089 | 0.733 ± 0.084 | 0.909 ± 0.033 | 0.994 ± 0.002 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.542 ± 0.062 | 0.580 ± 0.099 | 0.777 ± 0.059 | 0.916 ± 0.031 | 0.968 ± 0.021 | 0.978 ± 0.010 |
| QAE++ full score [as designed: clean training set] | 0.848 ± 0.025 | 0.892 ± 0.010 | 0.928 ± 0.010 | 0.963 ± 0.006 | 0.979 ± 0.001 | 0.979 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.897 ± 0.037 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.786 ± 0.049 | 0.835 ± 0.012 | 0.910 ± 0.015 | 0.957 ± 0.002 | 0.979 ± 0.001 | 0.983 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.852 ± 0.059 | 0.982 ± 0.013 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.782 ± 0.061 | 0.837 ± 0.013 | 0.879 ± 0.021 | 0.914 ± 0.016 | 0.955 ± 0.009 | 0.961 ± 0.008 |
| QAE++ fidelity only [trusted set only] | 0.837 ± 0.052 | 0.960 ± 0.023 | 0.993 ± 0.006 | 0.997 ± 0.001 | 0.998 ± 0.002 | 0.998 ± 0.001 |
| QSentry-ICA (best d,K) | 0.626 ± 0.054 | 0.718 ± 0.063 | 0.808 ± 0.104 | 0.855 ± 0.110 | 0.825 ± 0.036 | 0.869 ± 0.123 |
| QSentry-PCA (best d,K) | 0.617 ± 0.083 | 0.711 ± 0.107 | 0.822 ± 0.096 | 0.802 ± 0.029 | 0.836 ± 0.038 | 0.821 ± 0.044 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.989.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +20.80 | +0.000 | +0.650 |
| <X3> | -10.41 | +0.847 | +0.434 |
| <Y7> | -6.97 | +0.000 | -0.100 |
| <X2Y3> | +6.62 | +0.000 | +0.332 |
| <Y6X7> | -6.13 | +0.000 | -0.304 |
| <X1Z2> | -5.89 | +0.051 | -0.333 |
| <Y1Z2> | -5.59 | +0.000 | -0.033 |
| <X7> | -4.97 | +0.818 | +0.392 |
| <Y2> | -4.96 | +0.000 | -0.157 |
| <Y2Z3> | -4.73 | +0.000 | -0.068 |
| <Y4Z5> | -4.60 | +0.000 | -0.254 |
| <X6Z7> | -4.52 | +0.004 | -0.157 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

