# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.993, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.937, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.976, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.810 | 0.933 | 0.994 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.589 | 0.826 | 0.972 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.881 | 0.959 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.534 | 0.577 | 0.731 | 0.929 | 0.998 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 | 0.566 | 0.606 | 0.782 | 0.954 | 0.979 |
| QAE++ full score [as designed: clean training set] | 0.778 | 0.890 | 0.899 | 0.897 | 0.930 | 0.960 |
| QAE++ fidelity only [as designed: clean training set] | 0.793 | 0.943 | 0.994 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.765 | 0.890 | 0.883 | 0.840 | 0.843 | 0.855 |
| QAE++ fidelity only [poisoned training set] | 0.777 | 0.950 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.913 | 0.955 | 0.926 | 0.922 | 0.960 | 0.996 |
| QAE++ fidelity only [trusted set only] | 0.934 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.556 | 0.610 | 0.700 | 0.897 | 0.973 | 0.940 |
| QSentry-PCA (best d,K) | 0.542 | 0.613 | 0.733 | 0.909 | 0.980 | 0.999 |
| Spectral signature | 0.483 | 0.497 | 0.598 | 0.774 | 0.860 | 0.908 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.42 / 0.50 | 0.80 / 0.75 | 0.97 / 0.80 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.18 / 0.21 | 0.51 / 0.58 | 0.88 / 0.81 | 1.00 / 0.84 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.65 / 0.63 | 0.86 / 0.80 | 0.99 / 0.90 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.13 | 0.09 / 0.17 | 0.21 / 0.31 | 0.73 / 0.74 | 0.99 / 0.92 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.12 | 0.08 / 0.16 | 0.11 / 0.16 | 0.22 / 0.32 | 0.79 / 0.76 | 0.90 / 0.83 |
| QAE++ full score [as designed: clean training set] | 0.27 / 0.33 | 0.17 / 0.59 | 0.09 / 0.31 | 0.11 / 0.19 | 0.10 / 0.53 | 0.72 / 0.77 |
| QAE++ fidelity only [as designed: clean training set] | 0.46 / 0.54 | 0.78 / 0.77 | 0.98 / 0.86 | 1.00 / 0.79 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.36 / 0.45 | 0.11 / 0.15 | 0.08 / 0.21 | 0.06 / 0.14 | 0.04 / 0.04 | 0.02 / 0.04 |
| QAE++ fidelity only [poisoned training set] | 0.40 / 0.47 | 0.78 / 0.76 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.72 / 0.78 | 0.71 / 0.80 | 0.22 / 0.72 | 0.14 / 0.16 | 0.74 / 0.72 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.88 / 0.85 | 0.99 / 0.95 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.29 | 0.09 / 0.31 | 0.22 / 0.39 | 0.54 / 0.60 | 0.88 / 0.83 | 0.87 / 0.90 |
| QSentry-PCA (best d,K) | 0.06 / 0.26 | 0.12 / 0.32 | 0.16 / 0.40 | 0.53 / 0.54 | 0.93 / 0.86 | 0.99 / 0.93 |
| Spectral signature | 0.06 / 0.20 | 0.05 / 0.20 | 0.09 / 0.29 | 0.30 / 0.47 | 0.58 / 0.58 | 0.76 / 0.63 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.795 ± 0.121 | 0.936 ± 0.107 | 0.985 ± 0.042 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.559 ± 0.184 | 0.842 ± 0.131 | 0.980 ± 0.034 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.781 ± 0.081 | 0.981 ± 0.026 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.619 ± 0.095 | 0.637 ± 0.093 | 0.747 ± 0.191 | 0.946 ± 0.115 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.512 ± 0.213 | 0.593 ± 0.138 | 0.624 ± 0.180 | 0.770 ± 0.120 | 0.974 ± 0.048 | 0.992 ± 0.007 |
| QAE++ full score [as designed: clean training set] | 0.770 ± 0.100 | 0.881 ± 0.076 | 0.876 ± 0.012 | 0.940 ± 0.011 | 0.937 ± 0.010 | 0.971 ± 0.013 |
| QAE++ fidelity only [as designed: clean training set] | 0.788 ± 0.118 | 0.936 ± 0.051 | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.687 ± 0.177 | 0.857 ± 0.083 | 0.860 ± 0.025 | 0.839 ± 0.016 | 0.871 ± 0.027 | 0.926 ± 0.006 |
| QAE++ fidelity only [poisoned training set] | 0.742 ± 0.161 | 0.912 ± 0.085 | 0.998 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.855 ± 0.097 | 0.911 ± 0.010 | 0.909 ± 0.040 | 0.929 ± 0.019 | 0.969 ± 0.007 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.895 ± 0.087 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.704 ± 0.073 | 0.654 ± 0.130 | 0.689 ± 0.196 | 0.840 ± 0.098 | 0.888 ± 0.085 | 0.975 ± 0.070 |
| QSentry-PCA (best d,K) | 0.683 ± 0.183 | 0.660 ± 0.226 | 0.801 ± 0.137 | 0.857 ± 0.067 | 0.926 ± 0.079 | 0.967 ± 0.056 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X4Z5> | +22.17 | +0.000 | +0.452 |
| <X1Z2> | +17.23 | -0.000 | +0.242 |
| <Z2X3> | +14.17 | -0.000 | +0.115 |
| <X7Z0> | -13.48 | -0.000 | -0.141 |
| <Z4X5> | -11.45 | -0.000 | -0.215 |
| <Z3X4> | +7.32 | -0.000 | +0.405 |
| <Z1X2> | +4.56 | +0.000 | +0.098 |
| <X4X5> | -4.51 | +0.846 | +0.139 |
| <X6Z7> | +4.51 | -0.000 | +0.018 |
| <X5Z6> | -4.47 | +0.000 | -0.149 |
| <X2Z3> | +4.44 | -0.000 | +0.095 |
| <X2X3> | -4.39 | +0.846 | +0.194 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

