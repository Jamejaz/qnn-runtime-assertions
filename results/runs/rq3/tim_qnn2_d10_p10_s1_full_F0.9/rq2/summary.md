# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.989, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.951, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.785 | 0.931 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.600 | 0.811 | 0.968 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.867 | 0.970 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.530 | 0.588 | 0.733 | 0.945 | 0.999 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.490 | 0.518 | 0.563 | 0.766 | 0.921 | 0.985 |
| QAE++ full score [as designed: clean training set] | 0.806 | 0.917 | 0.921 | 0.869 | 0.903 | 0.959 |
| QAE++ fidelity only [as designed: clean training set] | 0.816 | 0.975 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.787 | 0.917 | 0.910 | 0.822 | 0.710 | 0.811 |
| QAE++ fidelity only [poisoned training set] | 0.801 | 0.971 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.885 | 0.949 | 0.930 | 0.901 | 0.934 | 0.999 |
| QAE++ fidelity only [trusted set only] | 0.905 | 0.988 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.545 | 0.540 | 0.721 | 0.879 | 0.950 | 1.000 |
| QSentry-PCA (best d,K) | 0.513 | 0.497 | 0.708 | 0.895 | 0.952 | 0.915 |
| Spectral signature | 0.454 | 0.475 | 0.466 | 0.777 | 0.868 | 0.907 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.34 / 0.46 | 0.81 / 0.72 | 0.97 / 0.80 | 1.00 / 0.92 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.15 / 0.23 | 0.46 / 0.56 | 0.87 / 0.80 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.93 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.60 / 0.65 | 0.90 / 0.81 | 0.99 / 0.89 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.12 | 0.08 / 0.15 | 0.26 / 0.32 | 0.79 / 0.80 | 1.00 / 0.89 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.07 | 0.06 / 0.10 | 0.08 / 0.13 | 0.28 / 0.38 | 0.70 / 0.70 | 0.93 / 0.86 |
| QAE++ full score [as designed: clean training set] | 0.44 / 0.28 | 0.31 / 0.62 | 0.10 / 0.14 | 0.06 / 0.04 | 0.05 / 0.08 | 0.75 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.51 / 0.51 | 0.90 / 0.89 | 1.00 / 0.90 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.38 / 0.46 | 0.29 / 0.73 | 0.08 / 0.15 | 0.04 / 0.11 | 0.05 / 0.07 | 0.02 / 0.03 |
| QAE++ fidelity only [poisoned training set] | 0.48 / 0.48 | 0.88 / 0.86 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.67 / 0.74 | 0.80 / 0.60 | 0.22 / 0.23 | 0.11 / 0.20 | 0.30 / 0.36 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.82 / 0.79 | 0.95 / 0.90 | 1.00 / 0.84 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.93 |
| QSentry-ICA (best d,K) | 0.06 / 0.27 | 0.07 / 0.28 | 0.21 / 0.40 | 0.66 / 0.65 | 0.84 / 0.84 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.02 / 0.26 | 0.04 / 0.25 | 0.21 / 0.40 | 0.67 / 0.65 | 0.85 / 0.85 | 0.79 / 0.84 |
| Spectral signature | 0.03 / 0.15 | 0.03 / 0.18 | 0.05 / 0.17 | 0.37 / 0.49 | 0.70 / 0.61 | 0.81 / 0.66 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.810 ± 0.077 | 0.911 ± 0.074 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.680 ± 0.133 | 0.834 ± 0.049 | 0.993 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.860 ± 0.064 | 0.985 ± 0.018 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.656 ± 0.097 | 0.572 ± 0.146 | 0.786 ± 0.138 | 0.907 ± 0.123 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 ± 0.189 | 0.491 ± 0.180 | 0.609 ± 0.271 | 0.769 ± 0.149 | 0.928 ± 0.078 | 0.997 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.783 ± 0.167 | 0.900 ± 0.047 | 0.903 ± 0.015 | 0.847 ± 0.013 | 0.846 ± 0.016 | 0.974 ± 0.008 |
| QAE++ fidelity only [as designed: clean training set] | 0.798 ± 0.160 | 0.956 ± 0.062 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.753 ± 0.165 | 0.913 ± 0.072 | 0.943 ± 0.011 | 0.782 ± 0.021 | 0.802 ± 0.042 | 0.872 ± 0.028 |
| QAE++ fidelity only [poisoned training set] | 0.778 ± 0.152 | 0.954 ± 0.063 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.889 ± 0.116 | 0.940 ± 0.011 | 0.945 ± 0.028 | 0.920 ± 0.027 | 0.946 ± 0.009 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.872 ± 0.135 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.658 ± 0.081 | 0.613 ± 0.144 | 0.636 ± 0.124 | 0.829 ± 0.111 | 0.942 ± 0.060 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.644 ± 0.085 | 0.658 ± 0.061 | 0.646 ± 0.130 | 0.791 ± 0.138 | 0.954 ± 0.066 | 0.923 ± 0.098 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | +68.14 | -0.000 | +0.282 |
| <Z4Y5> | +36.69 | +0.000 | +0.023 |
| <Y2Z3> | -26.39 | +0.000 | -0.068 |
| <X2Z3> | +18.39 | -0.000 | +0.282 |
| <Z1Y2> | -9.78 | +0.000 | -0.063 |
| <Z1X2> | +9.62 | +0.000 | +0.267 |
| <Z7Y0> | -7.84 | +0.000 | -0.005 |
| <X6Z7> | +6.87 | -0.000 | +0.301 |
| <Y4Z5> | -6.24 | +0.000 | -0.001 |
| <X4Z5> | -6.01 | +0.000 | -0.090 |
| <Y6Z7> | -6.01 | +0.000 | -0.014 |
| <Y5Z6> | +5.69 | +0.000 | +0.020 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

