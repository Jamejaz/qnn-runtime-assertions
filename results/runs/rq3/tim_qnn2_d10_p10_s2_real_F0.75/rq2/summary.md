# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.971, "acc_original": 0.972}, "6": {"acc_reconstruction": 0.923, "acc_original": 0.972}, "7": {"acc_reconstruction": 0.966, "acc_original": 0.972}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.808 | 0.955 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.570 | 0.832 | 0.988 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.900 | 0.978 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 | 0.561 | 0.743 | 0.963 | 1.000 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.532 | 0.520 | 0.569 | 0.705 | 0.925 | 0.960 |
| QAE++ full score [as designed: clean training set] | 0.906 | 0.959 | 0.949 | 0.966 | 0.986 | 1.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.921 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.895 | 0.954 | 0.930 | 0.944 | 0.969 | 0.977 |
| QAE++ fidelity only [poisoned training set] | 0.917 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.963 | 0.973 | 0.939 | 0.918 | 0.933 | 0.939 |
| QAE++ fidelity only [trusted set only] | 0.976 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.538 | 0.547 | 0.692 | 0.887 | 0.992 | 0.983 |
| QSentry-PCA (best d,K) | 0.524 | 0.548 | 0.647 | 0.840 | 0.988 | 0.993 |
| Spectral signature | 0.495 | 0.496 | 0.490 | 0.533 | 0.644 | 0.768 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.43 / 0.49 | 0.84 / 0.77 | 0.99 / 0.81 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.17 | 0.45 / 0.55 | 0.94 / 0.84 | 1.00 / 0.84 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.69 / 0.67 | 0.92 / 0.82 | 1.00 / 0.91 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.15 | 0.08 / 0.12 | 0.25 / 0.35 | 0.84 / 0.81 | 1.00 / 0.87 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.09 | 0.05 / 0.07 | 0.09 / 0.19 | 0.22 / 0.26 | 0.65 / 0.70 | 0.86 / 0.82 |
| QAE++ full score [as designed: clean training set] | 0.62 / 0.62 | 0.87 / 0.66 | 0.42 / 0.10 | 0.99 / 0.85 | 1.00 / 0.84 | 1.00 / 0.85 |
| QAE++ fidelity only [as designed: clean training set] | 0.73 / 0.74 | 0.99 / 0.89 | 1.00 / 0.85 | 1.00 / 0.80 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.66 / 0.69 | 0.72 / 0.66 | 0.12 / 0.78 | 0.16 / 0.21 | 1.00 / 0.88 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.72 / 0.75 | 0.99 / 0.95 | 1.00 / 0.87 | 1.00 / 0.87 | 1.00 / 0.86 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.91 / 0.82 | 0.96 / 0.75 | 0.34 / 0.75 | 0.08 / 0.70 | 0.23 / 0.23 | 0.30 / 0.07 |
| QAE++ fidelity only [trusted set only] | 0.96 / 0.89 | 1.00 / 0.95 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.03 / 0.27 | 0.07 / 0.28 | 0.15 / 0.36 | 0.54 / 0.58 | 0.96 / 0.87 | 0.97 / 0.98 |
| QSentry-PCA (best d,K) | 0.03 / 0.26 | 0.06 / 0.28 | 0.11 / 0.34 | 0.40 / 0.52 | 0.94 / 0.86 | 0.97 / 0.98 |
| Spectral signature | 0.04 / 0.21 | 0.04 / 0.20 | 0.04 / 0.21 | 0.06 / 0.22 | 0.12 / 0.31 | 0.22 / 0.46 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.858 ± 0.124 | 0.957 ± 0.090 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.563 ± 0.125 | 0.851 ± 0.073 | 0.979 ± 0.037 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.859 ± 0.110 | 0.980 ± 0.027 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.606 ± 0.076 | 0.541 ± 0.091 | 0.756 ± 0.035 | 0.956 ± 0.061 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.551 ± 0.180 | 0.573 ± 0.150 | 0.578 ± 0.218 | 0.761 ± 0.127 | 0.916 ± 0.047 | 0.993 ± 0.009 |
| QAE++ full score [as designed: clean training set] | 0.877 ± 0.163 | 0.961 ± 0.012 | 0.977 ± 0.008 | 0.949 ± 0.004 | 0.988 ± 0.001 | 1.000 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.880 ± 0.128 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.900 ± 0.088 | 0.911 ± 0.013 | 0.936 ± 0.008 | 0.927 ± 0.005 | 0.970 ± 0.011 | 1.000 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.904 ± 0.110 | 0.997 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.938 ± 0.075 | 0.975 ± 0.006 | 0.941 ± 0.007 | 0.891 ± 0.028 | 0.960 ± 0.005 | 0.958 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.939 ± 0.112 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.645 ± 0.085 | 0.666 ± 0.071 | 0.763 ± 0.145 | 0.702 ± 0.148 | 0.886 ± 0.068 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.653 ± 0.077 | 0.656 ± 0.099 | 0.700 ± 0.164 | 0.766 ± 0.124 | 0.889 ± 0.064 | 0.793 ± 0.398 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z2X3> | +40.49 | -0.000 | +0.310 |
| <X4Z5> | +29.75 | +0.000 | +0.610 |
| <Z4X5> | -23.49 | -0.000 | -0.378 |
| <X1Z2> | +14.76 | -0.000 | +0.405 |
| <X7Z0> | -13.79 | -0.000 | -0.286 |
| <Z7X0> | +9.20 | +0.000 | +0.072 |
| <Z3X4> | +5.91 | -0.000 | +0.519 |
| <X4X5> | -5.07 | +0.846 | +0.048 |
| <X5Z6> | -4.96 | +0.000 | -0.284 |
| <X2X3> | -4.89 | +0.846 | +0.168 |
| <Z0X1> | +4.56 | -0.000 | +0.336 |
| <X2> | -4.55 | +0.861 | +0.253 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

