# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.798, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.806, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.574 | 0.680 | 0.908 | 0.991 | 1.000 | 0.996 |
| Shadow, input state, Z only + IF  [ablation] | 0.553 | 0.677 | 0.840 | 0.914 | 0.943 | 0.953 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.605 | 0.714 | 0.915 | 0.996 | 0.999 | 0.979 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.530 | 0.543 | 0.651 | 0.842 | 0.938 | 0.978 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 | 0.583 | 0.702 | 0.843 | 0.900 | 0.925 |
| QAE++ full score [as designed: clean training set] | 0.622 | 0.687 | 0.789 | 0.895 | 0.926 | 0.937 |
| QAE++ fidelity only [as designed: clean training set] | 0.633 | 0.750 | 0.843 | 0.887 | 0.902 | 0.906 |
| QAE++ full score [poisoned training set] | 0.602 | 0.683 | 0.806 | 0.895 | 0.922 | 0.930 |
| QAE++ fidelity only [poisoned training set] | 0.614 | 0.717 | 0.808 | 0.852 | 0.870 | 0.873 |
| QAE++ full score [trusted set only] | 0.672 | 0.750 | 0.828 | 0.913 | 0.942 | 0.951 |
| QAE++ fidelity only [trusted set only] | 0.713 | 0.862 | 0.943 | 0.967 | 0.973 | 0.975 |
| QSentry-ICA (best d,K) | 0.572 | 0.675 | 0.776 | 0.890 | 0.926 | 0.946 |
| QSentry-PCA (best d,K) | 0.441 | 0.428 | 0.691 | 0.666 | 0.800 | 0.808 |
| Spectral signature | 0.496 | 0.519 | 0.596 | 0.680 | 0.713 | 0.728 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.12 | 0.20 / 0.38 | 0.60 / 0.74 | 0.96 / 0.90 | 1.00 / 0.94 | 0.99 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.11 | 0.20 / 0.34 | 0.41 / 0.54 | 0.60 / 0.75 | 0.69 / 0.79 | 0.72 / 0.82 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.14 / 0.23 | 0.23 / 0.37 | 0.61 / 0.74 | 0.99 / 0.91 | 1.00 / 0.91 | 0.87 / 0.87 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.20 | 0.06 / 0.10 | 0.12 / 0.15 | 0.38 / 0.47 | 0.68 / 0.77 | 0.88 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.19 | 0.09 / 0.12 | 0.20 / 0.34 | 0.39 / 0.57 | 0.51 / 0.67 | 0.56 / 0.73 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.17 | 0.08 / 0.14 | 0.13 / 0.30 | 0.31 / 0.68 | 0.47 / 0.74 | 0.55 / 0.75 |
| QAE++ fidelity only [as designed: clean training set] | 0.14 / 0.14 | 0.23 / 0.33 | 0.30 / 0.45 | 0.34 / 0.42 | 0.36 / 0.45 | 0.38 / 0.48 |
| QAE++ full score [poisoned training set] | 0.06 / 0.11 | 0.07 / 0.12 | 0.16 / 0.27 | 0.40 / 0.68 | 0.56 / 0.74 | 0.61 / 0.75 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.12 | 0.20 / 0.28 | 0.25 / 0.36 | 0.30 / 0.40 | 0.31 / 0.37 | 0.32 / 0.39 |
| QAE++ full score [trusted set only] | 0.07 / 0.07 | 0.08 / 0.14 | 0.12 / 0.17 | 0.26 / 0.50 | 0.46 / 0.81 | 0.59 / 0.83 |
| QAE++ fidelity only [trusted set only] | 0.26 / 0.43 | 0.47 / 0.58 | 0.67 / 0.74 | 0.77 / 0.81 | 0.81 / 0.86 | 0.84 / 0.86 |
| QSentry-ICA (best d,K) | 0.07 / 0.43 | 0.16 / 0.47 | 0.23 / 0.59 | 0.49 / 0.71 | 0.69 / 0.77 | 0.75 / 0.80 |
| QSentry-PCA (best d,K) | 0.03 / 0.33 | 0.02 / 0.32 | 0.11 / 0.52 | 0.09 / 0.50 | 0.48 / 0.64 | 0.51 / 0.66 |
| Spectral signature | 0.04 / 0.36 | 0.07 / 0.37 | 0.11 / 0.44 | 0.20 / 0.51 | 0.24 / 0.53 | 0.28 / 0.54 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.556 ± 0.049 | 0.646 ± 0.042 | 0.888 ± 0.033 | 0.994 ± 0.004 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.529 ± 0.072 | 0.699 ± 0.064 | 0.857 ± 0.059 | 0.922 ± 0.040 | 0.937 ± 0.032 | 0.950 ± 0.020 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.595 ± 0.022 | 0.729 ± 0.034 | 0.923 ± 0.026 | 0.996 ± 0.002 | 0.999 ± 0.001 | 0.983 ± 0.003 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.589 ± 0.046 | 0.529 ± 0.073 | 0.689 ± 0.068 | 0.844 ± 0.075 | 0.953 ± 0.025 | 0.983 ± 0.007 |
| Readout (Z, model output) + IF  [reference-set control] | 0.572 ± 0.044 | 0.598 ± 0.086 | 0.717 ± 0.039 | 0.842 ± 0.059 | 0.916 ± 0.011 | 0.931 ± 0.015 |
| QAE++ full score [as designed: clean training set] | 0.652 ± 0.052 | 0.684 ± 0.035 | 0.804 ± 0.029 | 0.902 ± 0.022 | 0.943 ± 0.017 | 0.957 ± 0.009 |
| QAE++ fidelity only [as designed: clean training set] | 0.635 ± 0.039 | 0.727 ± 0.040 | 0.830 ± 0.016 | 0.885 ± 0.015 | 0.895 ± 0.020 | 0.903 ± 0.022 |
| QAE++ full score [poisoned training set] | 0.595 ± 0.035 | 0.667 ± 0.034 | 0.796 ± 0.020 | 0.871 ± 0.016 | 0.921 ± 0.023 | 0.928 ± 0.019 |
| QAE++ fidelity only [poisoned training set] | 0.624 ± 0.037 | 0.685 ± 0.034 | 0.805 ± 0.045 | 0.821 ± 0.025 | 0.846 ± 0.038 | 0.853 ± 0.029 |
| QAE++ full score [trusted set only] | 0.660 ± 0.046 | 0.741 ± 0.047 | 0.833 ± 0.023 | 0.909 ± 0.010 | 0.945 ± 0.008 | 0.967 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.696 ± 0.039 | 0.845 ± 0.014 | 0.944 ± 0.022 | 0.964 ± 0.010 | 0.970 ± 0.010 | 0.973 ± 0.007 |
| QSentry-ICA (best d,K) | 0.587 ± 0.092 | 0.632 ± 0.072 | 0.779 ± 0.023 | 0.825 ± 0.123 | 0.758 ± 0.050 | 0.795 ± 0.049 |
| QSentry-PCA (best d,K) | 0.577 ± 0.064 | 0.502 ± 0.070 | 0.634 ± 0.090 | 0.654 ± 0.058 | 0.698 ± 0.092 | 0.728 ± 0.045 |

Transparency check: a detector given the classical amplitude files reaches AUC 1.000.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | -10.45 | +0.000 | -0.262 |
| <Z3X4> | -6.32 | -0.001 | -0.190 |
| <Y3> | +5.84 | +0.000 | +0.131 |
| <Y7> | -5.60 | +0.000 | -0.248 |
| <X2Y3> | +3.90 | +0.000 | +0.091 |
| <Z4Y5> | +3.61 | +0.000 | +0.098 |
| <Y1X2> | +3.51 | +0.000 | +0.088 |
| <X3Y4> | -3.32 | +0.000 | -0.152 |
| <Z0Y1> | -3.25 | +0.000 | -0.084 |
| <X6Y7> | -2.91 | +0.000 | -0.128 |
| <X1Y2> | -2.87 | +0.000 | -0.088 |
| <Z4X5> | -2.81 | -0.031 | -0.190 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

