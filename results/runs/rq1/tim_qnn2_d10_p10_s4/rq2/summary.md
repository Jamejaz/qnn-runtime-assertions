# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.923, "acc_original": 0.993}, "6": {"acc_reconstruction": 0.953, "acc_original": 0.993}, "7": {"acc_reconstruction": 0.986, "acc_original": 0.993}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.890 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.593 | 0.813 | 0.988 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.966 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.501 | 0.540 | 0.749 | 0.974 | 1.000 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.531 | 0.576 | 0.708 | 0.900 | 0.980 | 0.995 |
| QAE++ full score [as designed: clean training set] | 0.808 | 0.910 | 0.904 | 0.938 | 0.968 | 0.984 |
| QAE++ fidelity only [as designed: clean training set] | 0.843 | 0.989 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.614 | 0.770 | 0.822 | 0.866 | 0.917 | 0.922 |
| QAE++ fidelity only [poisoned training set] | 0.634 | 0.834 | 0.971 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.946 | 0.950 | 0.944 | 0.963 | 0.988 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.966 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.564 | 0.647 | 0.791 | 0.971 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) | 0.605 | 0.627 | 0.800 | 0.930 | 0.978 | 1.000 |
| Spectral signature | 0.503 | 0.493 | 0.589 | 0.708 | 0.802 | 0.879 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.52 / 0.61 | 1.00 / 0.89 | 1.00 / 0.79 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.21 | 0.43 / 0.54 | 0.94 / 0.84 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.83 / 0.80 | 1.00 / 0.83 | 1.00 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.08 | 0.06 / 0.05 | 0.21 / 0.34 | 0.86 / 0.83 | 1.00 / 0.85 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.14 | 0.10 / 0.11 | 0.21 / 0.32 | 0.56 / 0.61 | 0.92 / 0.85 | 1.00 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.36 / 0.20 | 0.07 / 0.72 | 0.14 / 0.29 | 0.24 / 0.38 | 0.93 / 0.65 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.71 / 0.77 | 0.97 / 0.96 | 1.00 / 0.90 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.10 / 0.38 | 0.07 / 0.10 | 0.07 / 0.08 | 0.12 / 0.18 | 0.16 / 0.17 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.31 / 0.41 | 0.61 / 0.54 | 0.93 / 0.87 | 1.00 / 0.90 | 1.00 / 0.92 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.80 / 0.77 | 0.45 / 0.11 | 0.28 / 0.27 | 0.86 / 0.87 | 1.00 / 0.95 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.94 / 0.87 | 1.00 / 0.96 | 1.00 / 0.96 | 1.00 / 0.87 | 1.00 / 0.93 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.09 / 0.29 | 0.13 / 0.34 | 0.22 / 0.46 | 0.86 / 0.81 | 1.00 / 0.99 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.09 / 0.32 | 0.11 / 0.32 | 0.18 / 0.45 | 0.65 / 0.68 | 0.87 / 0.72 | 1.00 / 1.00 |
| Spectral signature | 0.05 / 0.20 | 0.04 / 0.19 | 0.11 / 0.30 | 0.17 / 0.37 | 0.19 / 0.45 | 0.10 / 0.55 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.931 ± 0.070 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.666 ± 0.172 | 0.919 ± 0.068 | 0.997 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.966 ± 0.043 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.541 ± 0.113 | 0.578 ± 0.141 | 0.779 ± 0.090 | 0.960 ± 0.032 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.689 ± 0.061 | 0.616 ± 0.086 | 0.700 ± 0.150 | 0.929 ± 0.062 | 0.993 ± 0.011 | 0.987 ± 0.002 |
| QAE++ full score [as designed: clean training set] | 0.803 ± 0.176 | 0.892 ± 0.161 | 0.908 ± 0.010 | 0.945 ± 0.009 | 0.980 ± 0.006 | 0.985 ± 0.008 |
| QAE++ fidelity only [as designed: clean training set] | 0.793 ± 0.090 | 0.936 ± 0.115 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.688 ± 0.195 | 0.797 ± 0.129 | 0.812 ± 0.058 | 0.861 ± 0.027 | 0.916 ± 0.018 | 0.914 ± 0.003 |
| QAE++ fidelity only [poisoned training set] | 0.631 ± 0.168 | 0.786 ± 0.129 | 0.919 ± 0.134 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.878 ± 0.089 | 0.973 ± 0.009 | 0.901 ± 0.017 | 0.960 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.915 ± 0.105 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.679 ± 0.080 | 0.743 ± 0.130 | 0.782 ± 0.064 | 0.896 ± 0.046 | 0.936 ± 0.082 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.647 ± 0.098 | 0.590 ± 0.209 | 0.672 ± 0.164 | 0.926 ± 0.060 | 0.893 ± 0.029 | 0.907 ± 0.066 |

Transparency check: a detector given the classical amplitude files reaches AUC 1.000.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y2Z3> | -80.16 | +0.000 | -0.176 |
| <X4Z5> | +65.26 | +0.000 | +0.061 |
| <X2Z3> | +51.53 | -0.000 | +0.464 |
| <Z2Y3> | -43.87 | +0.000 | -0.195 |
| <Z2X3> | -41.98 | -0.000 | -0.467 |
| <Y3Z4> | -35.87 | +0.000 | -0.181 |
| <Z4Y5> | -19.38 | +0.000 | -0.091 |
| <Z4X5> | -19.19 | -0.000 | -0.209 |
| <Y1Y2> | +17.64 | -0.272 | +0.127 |
| <X1X2> | -12.68 | +0.856 | +0.157 |
| <X3Z4> | -12.12 | +0.000 | -0.428 |
| <X4X5> | -11.58 | +0.846 | +0.048 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

