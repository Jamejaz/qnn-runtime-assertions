# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.917, "acc_original": 0.988}, "6": {"acc_reconstruction": 0.757, "acc_original": 0.988}, "7": {"acc_reconstruction": 0.992, "acc_original": 0.988}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.736 | 0.875 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.606 | 0.808 | 0.968 | 0.993 | 0.998 | 0.997 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.768 | 0.964 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.491 | 0.527 | 0.618 | 0.834 | 0.966 | 0.994 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.551 | 0.654 | 0.740 | 0.815 | 0.841 |
| QAE++ full score [as designed: clean training set] | 0.850 | 0.874 | 0.907 | 0.956 | 0.971 | 0.979 |
| QAE++ fidelity only [as designed: clean training set] | 0.906 | 0.978 | 0.994 | 0.997 | 0.998 | 0.998 |
| QAE++ full score [poisoned training set] | 0.822 | 0.860 | 0.890 | 0.929 | 0.941 | 0.953 |
| QAE++ fidelity only [poisoned training set] | 0.877 | 0.975 | 0.996 | 0.999 | 0.999 | 0.999 |
| QAE++ full score [trusted set only] | 0.894 | 0.910 | 0.950 | 0.980 | 0.987 | 0.990 |
| QAE++ fidelity only [trusted set only] | 0.952 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.576 | 0.617 | 0.747 | 0.832 | 0.856 | 0.880 |
| QSentry-PCA (best d,K) | 0.574 | 0.578 | 0.744 | 0.808 | 0.832 | 0.837 |
| Spectral signature | 0.492 | 0.488 | 0.513 | 0.474 | 0.475 | 0.481 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.21 / 0.36 | 0.50 / 0.65 | 0.99 / 0.93 | 1.00 / 0.95 | 1.00 / 0.93 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.11 / 0.13 | 0.37 / 0.54 | 0.82 / 0.85 | 0.99 / 0.90 | 1.00 / 0.90 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.30 / 0.43 | 0.82 / 0.83 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.07 | 0.06 / 0.15 | 0.09 / 0.19 | 0.36 / 0.51 | 0.80 / 0.86 | 0.99 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.09 | 0.08 / 0.18 | 0.17 / 0.35 | 0.30 / 0.40 | 0.41 / 0.55 | 0.46 / 0.62 |
| QAE++ full score [as designed: clean training set] | 0.22 / 0.21 | 0.15 / 0.33 | 0.23 / 0.31 | 0.59 / 0.84 | 0.91 / 0.91 | 0.96 / 0.91 |
| QAE++ fidelity only [as designed: clean training set] | 0.58 / 0.62 | 0.87 / 0.88 | 0.98 / 0.93 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.18 / 0.19 | 0.11 / 0.17 | 0.14 / 0.27 | 0.19 / 0.34 | 0.24 / 0.75 | 0.55 / 0.89 |
| QAE++ fidelity only [poisoned training set] | 0.54 / 0.64 | 0.87 / 0.88 | 0.99 / 0.93 | 1.00 / 0.93 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [trusted set only] | 0.29 / 0.16 | 0.16 / 0.22 | 0.38 / 0.48 | 1.00 / 0.92 | 1.00 / 0.94 | 1.00 / 0.94 |
| QAE++ fidelity only [trusted set only] | 0.80 / 0.85 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.08 / 0.43 | 0.10 / 0.46 | 0.26 / 0.55 | 0.43 / 0.63 | 0.58 / 0.67 | 0.63 / 0.66 |
| QSentry-PCA (best d,K) | 0.08 / 0.43 | 0.07 / 0.43 | 0.28 / 0.55 | 0.45 / 0.60 | 0.53 / 0.61 | 0.54 / 0.63 |
| Spectral signature | 0.04 / 0.35 | 0.05 / 0.34 | 0.07 / 0.36 | 0.05 / 0.32 | 0.05 / 0.33 | 0.05 / 0.34 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.760 ± 0.070 | 0.894 ± 0.027 | 0.997 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.560 ± 0.064 | 0.815 ± 0.036 | 0.971 ± 0.006 | 0.994 ± 0.002 | 0.998 ± 0.001 | 0.997 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.775 ± 0.066 | 0.972 ± 0.020 | 0.999 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.499 ± 0.050 | 0.504 ± 0.083 | 0.591 ± 0.102 | 0.810 ± 0.024 | 0.965 ± 0.008 | 0.993 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.587 ± 0.050 | 0.533 ± 0.069 | 0.682 ± 0.069 | 0.726 ± 0.041 | 0.805 ± 0.021 | 0.817 ± 0.033 |
| QAE++ full score [as designed: clean training set] | 0.837 ± 0.029 | 0.873 ± 0.008 | 0.927 ± 0.009 | 0.953 ± 0.002 | 0.976 ± 0.003 | 0.978 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.888 ± 0.019 | 0.968 ± 0.008 | 0.995 ± 0.004 | 0.996 ± 0.002 | 0.997 ± 0.001 | 0.997 ± 0.001 |
| QAE++ full score [poisoned training set] | 0.813 ± 0.028 | 0.852 ± 0.013 | 0.900 ± 0.012 | 0.930 ± 0.005 | 0.949 ± 0.003 | 0.961 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.846 ± 0.034 | 0.964 ± 0.009 | 0.996 ± 0.002 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.901 ± 0.026 | 0.904 ± 0.007 | 0.955 ± 0.006 | 0.985 ± 0.002 | 0.995 ± 0.000 | 0.997 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.941 ± 0.027 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.561 ± 0.036 | 0.638 ± 0.034 | 0.706 ± 0.060 | 0.722 ± 0.048 | 0.759 ± 0.080 | 0.760 ± 0.061 |
| QSentry-PCA (best d,K) | 0.504 ± 0.087 | 0.586 ± 0.076 | 0.636 ± 0.080 | 0.658 ± 0.085 | 0.721 ± 0.057 | 0.687 ± 0.089 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.993.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -9.10 | +0.818 | +0.150 |
| <Y3> | +7.72 | +0.000 | +0.179 |
| <X3> | -5.90 | +0.848 | +0.295 |
| <Z7> | +5.59 | +0.002 | +0.486 |
| <X6X7> | -5.44 | +0.494 | +0.072 |
| <Y7> | -5.00 | +0.000 | -0.316 |
| <Z3> | -4.43 | +0.012 | -0.316 |
| <X2Y3> | +3.85 | +0.000 | +0.123 |
| <Y6X7> | +3.85 | +0.000 | +0.161 |
| <Y5Z6> | +3.74 | +0.000 | +0.200 |
| <Z4Y5> | -3.61 | +0.000 | -0.245 |
| <Y4X5> | +3.37 | +0.000 | +0.155 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

