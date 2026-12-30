# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.65, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.834, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.917, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.660 | 0.854 | 0.984 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 | 0.741 | 0.885 | 0.976 | 0.983 | 0.983 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.672 | 0.911 | 0.997 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.492 | 0.542 | 0.609 | 0.872 | 0.984 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 | 0.559 | 0.659 | 0.763 | 0.827 | 0.857 |
| QAE++ full score [as designed: clean training set] | 0.867 | 0.885 | 0.892 | 0.947 | 0.963 | 0.973 |
| QAE++ fidelity only [as designed: clean training set] | 0.925 | 0.994 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.754 | 0.784 | 0.812 | 0.857 | 0.884 | 0.896 |
| QAE++ fidelity only [poisoned training set] | 0.809 | 0.923 | 0.966 | 0.979 | 0.983 | 0.984 |
| QAE++ full score [trusted set only] | 0.850 | 0.873 | 0.902 | 0.956 | 0.974 | 0.978 |
| QAE++ fidelity only [trusted set only] | 0.923 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.530 | 0.659 | 0.793 | 0.900 | 0.890 | 0.897 |
| QSentry-PCA (best d,K) | 0.493 | 0.547 | 0.805 | 0.884 | 0.894 | 0.902 |
| Spectral signature | 0.468 | 0.455 | 0.426 | 0.430 | 0.439 | 0.449 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.15 / 0.24 | 0.44 / 0.64 | 0.92 / 0.85 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.26 / 0.49 | 0.51 / 0.64 | 0.86 / 0.86 | 0.91 / 0.88 | 0.90 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.18 / 0.25 | 0.61 / 0.71 | 0.99 / 0.93 | 1.00 / 0.97 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.08 | 0.06 / 0.16 | 0.10 / 0.20 | 0.45 / 0.57 | 0.91 / 0.89 | 0.99 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.08 | 0.07 / 0.15 | 0.15 / 0.34 | 0.32 / 0.50 | 0.44 / 0.60 | 0.53 / 0.68 |
| QAE++ full score [as designed: clean training set] | 0.22 / 0.57 | 0.18 / 0.28 | 0.25 / 0.36 | 0.46 / 0.69 | 0.60 / 0.88 | 0.85 / 0.90 |
| QAE++ fidelity only [as designed: clean training set] | 0.66 / 0.72 | 0.98 / 0.94 | 1.00 / 0.96 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.12 / 0.40 | 0.10 / 0.21 | 0.13 / 0.27 | 0.13 / 0.19 | 0.13 / 0.33 | 0.12 / 0.67 |
| QAE++ fidelity only [poisoned training set] | 0.32 / 0.32 | 0.55 / 0.59 | 0.78 / 0.86 | 0.90 / 0.90 | 0.94 / 0.91 | 0.95 / 0.92 |
| QAE++ full score [trusted set only] | 0.13 / 0.47 | 0.15 / 0.23 | 0.22 / 0.55 | 0.47 / 0.88 | 1.00 / 0.87 | 1.00 / 0.86 |
| QAE++ fidelity only [trusted set only] | 0.75 / 0.80 | 0.99 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.90 | 1.00 / 0.89 |
| QSentry-ICA (best d,K) | 0.06 / 0.39 | 0.14 / 0.46 | 0.35 / 0.60 | 0.63 / 0.74 | 0.64 / 0.75 | 0.68 / 0.76 |
| QSentry-PCA (best d,K) | 0.03 / 0.36 | 0.04 / 0.41 | 0.35 / 0.61 | 0.55 / 0.71 | 0.64 / 0.75 | 0.68 / 0.76 |
| Spectral signature | 0.02 / 0.33 | 0.02 / 0.32 | 0.02 / 0.29 | 0.01 / 0.30 | 0.01 / 0.30 | 0.01 / 0.30 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.685 ± 0.062 | 0.866 ± 0.063 | 0.989 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.544 ± 0.064 | 0.722 ± 0.044 | 0.877 ± 0.020 | 0.981 ± 0.009 | 0.985 ± 0.004 | 0.983 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.698 ± 0.058 | 0.927 ± 0.021 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.460 ± 0.084 | 0.555 ± 0.052 | 0.619 ± 0.035 | 0.881 ± 0.019 | 0.987 ± 0.004 | 0.996 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.577 ± 0.049 | 0.578 ± 0.061 | 0.722 ± 0.060 | 0.769 ± 0.068 | 0.835 ± 0.066 | 0.857 ± 0.062 |
| QAE++ full score [as designed: clean training set] | 0.871 ± 0.020 | 0.887 ± 0.013 | 0.911 ± 0.009 | 0.943 ± 0.009 | 0.964 ± 0.002 | 0.981 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.907 ± 0.038 | 0.994 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.775 ± 0.043 | 0.796 ± 0.017 | 0.769 ± 0.026 | 0.853 ± 0.011 | 0.877 ± 0.009 | 0.888 ± 0.005 |
| QAE++ fidelity only [poisoned training set] | 0.789 ± 0.043 | 0.908 ± 0.025 | 0.963 ± 0.009 | 0.972 ± 0.006 | 0.975 ± 0.006 | 0.976 ± 0.005 |
| QAE++ full score [trusted set only] | 0.851 ± 0.020 | 0.865 ± 0.012 | 0.908 ± 0.007 | 0.967 ± 0.005 | 0.988 ± 0.001 | 0.988 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.904 ± 0.034 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.572 ± 0.096 | 0.567 ± 0.072 | 0.747 ± 0.058 | 0.805 ± 0.072 | 0.847 ± 0.064 | 0.817 ± 0.109 |
| QSentry-PCA (best d,K) | 0.539 ± 0.090 | 0.602 ± 0.069 | 0.746 ± 0.012 | 0.822 ± 0.024 | 0.855 ± 0.062 | 0.843 ± 0.078 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.992.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +11.34 | +0.000 | +0.311 |
| <X3> | -8.94 | +0.848 | +0.403 |
| <X5Z6> | +6.68 | +0.029 | +0.308 |
| <Z3Z4> | -6.33 | +0.016 | -0.456 |
| <Z3X4> | +5.83 | -0.001 | +0.289 |
| <X2X3> | -4.58 | +0.486 | +0.113 |
| <X4Z5> | -4.03 | -0.096 | -0.525 |
| <Y2Z3> | -4.00 | +0.000 | -0.105 |
| <Y2> | -3.85 | +0.000 | -0.199 |
| <Y6X7> | +3.66 | +0.000 | +0.167 |
| <X0> | -3.29 | +0.329 | -0.028 |
| <X1Y2> | +3.22 | +0.000 | +0.211 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

