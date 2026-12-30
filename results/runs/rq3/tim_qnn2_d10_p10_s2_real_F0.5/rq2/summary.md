# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.993, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.948, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.821 | 0.956 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.571 | 0.815 | 0.980 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.906 | 0.977 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 | 0.574 | 0.751 | 0.962 | 1.000 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 | 0.529 | 0.602 | 0.783 | 0.942 | 0.977 |
| QAE++ full score [as designed: clean training set] | 0.906 | 0.967 | 0.951 | 0.948 | 0.978 | 0.986 |
| QAE++ fidelity only [as designed: clean training set] | 0.924 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.790 | 0.939 | 0.912 | 0.878 | 0.895 | 0.906 |
| QAE++ fidelity only [poisoned training set] | 0.816 | 0.982 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.960 | 0.973 | 0.954 | 0.932 | 0.939 | 0.944 |
| QAE++ fidelity only [trusted set only] | 0.977 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.562 | 0.611 | 0.659 | 0.926 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) | 0.579 | 0.462 | 0.425 | 0.893 | 0.985 | 1.000 |
| Spectral signature | 0.536 | 0.490 | 0.619 | 0.751 | 0.848 | 0.919 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.45 / 0.52 | 0.86 / 0.78 | 1.00 / 0.81 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.15 | 0.44 / 0.53 | 0.90 / 0.82 | 1.00 / 0.84 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.72 / 0.68 | 0.92 / 0.82 | 1.00 / 0.91 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.06 | 0.08 / 0.07 | 0.23 / 0.32 | 0.84 / 0.80 | 1.00 / 0.92 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.08 | 0.05 / 0.08 | 0.08 / 0.13 | 0.31 / 0.43 | 0.69 / 0.71 | 0.94 / 0.86 |
| QAE++ full score [as designed: clean training set] | 0.62 / 0.62 | 0.94 / 0.84 | 0.52 / 0.13 | 0.36 / 0.09 | 1.00 / 0.87 | 1.00 / 0.89 |
| QAE++ fidelity only [as designed: clean training set] | 0.74 / 0.75 | 0.99 / 0.89 | 1.00 / 0.86 | 1.00 / 0.80 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.39 / 0.45 | 0.57 / 0.73 | 0.06 / 0.07 | 0.04 / 0.13 | 0.05 / 0.08 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.51 / 0.49 | 0.92 / 0.84 | 1.00 / 0.93 | 1.00 / 0.83 | 1.00 / 0.84 | 1.00 / 0.85 |
| QAE++ full score [trusted set only] | 0.91 / 0.78 | 0.98 / 0.87 | 0.54 / 0.80 | 0.17 / 0.32 | 0.30 / 0.81 | 0.36 / 0.05 |
| QAE++ fidelity only [trusted set only] | 0.96 / 0.89 | 1.00 / 0.95 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.29 | 0.09 / 0.30 | 0.19 / 0.36 | 0.62 / 0.65 | 1.00 / 0.97 | 1.00 / 0.98 |
| QSentry-PCA (best d,K) | 0.08 / 0.30 | 0.05 / 0.20 | 0.03 / 0.16 | 0.54 / 0.58 | 0.91 / 0.87 | 1.00 / 0.89 |
| Spectral signature | 0.05 / 0.23 | 0.04 / 0.17 | 0.14 / 0.33 | 0.28 / 0.45 | 0.26 / 0.56 | 0.54 / 0.66 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.898 ± 0.099 | 0.926 ± 0.174 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.552 ± 0.235 | 0.805 ± 0.063 | 0.960 ± 0.034 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.845 ± 0.121 | 0.957 ± 0.113 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.555 ± 0.179 | 0.523 ± 0.197 | 0.708 ± 0.151 | 0.974 ± 0.064 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.494 ± 0.082 | 0.489 ± 0.085 | 0.709 ± 0.129 | 0.809 ± 0.134 | 0.955 ± 0.038 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.841 ± 0.141 | 0.929 ± 0.004 | 0.952 ± 0.007 | 0.939 ± 0.008 | 0.981 ± 0.002 | 1.000 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.882 ± 0.130 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.810 ± 0.074 | 0.896 ± 0.037 | 0.883 ± 0.016 | 0.886 ± 0.016 | 0.896 ± 0.025 | 0.938 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.808 ± 0.104 | 0.959 ± 0.061 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.909 ± 0.125 | 0.968 ± 0.005 | 0.936 ± 0.021 | 0.962 ± 0.018 | 0.942 ± 0.016 | 0.940 ± 0.005 |
| QAE++ fidelity only [trusted set only] | 0.937 ± 0.112 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.637 ± 0.049 | 0.711 ± 0.178 | 0.675 ± 0.114 | 0.817 ± 0.112 | 0.883 ± 0.134 | 0.990 ± 0.029 |
| QSentry-PCA (best d,K) | 0.611 ± 0.117 | 0.609 ± 0.189 | 0.754 ± 0.204 | 0.783 ± 0.153 | 0.384 ± 0.311 | 0.830 ± 0.181 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z5X6> | +34.45 | -0.000 | +0.214 |
| <Z2X3> | +32.22 | -0.000 | +0.414 |
| <X0Z1> | -22.21 | -0.000 | -0.050 |
| <X1Z2> | +17.37 | -0.000 | +0.384 |
| <X4Z5> | +15.22 | +0.000 | +0.641 |
| <X5Z6> | -11.90 | +0.000 | -0.126 |
| <Z6X7> | -8.92 | +0.000 | -0.039 |
| <X6Z7> | +6.56 | -0.000 | +0.187 |
| <X2X3> | -5.27 | +0.846 | +0.150 |
| <Z3X4> | +5.25 | -0.000 | +0.545 |
| <Z0X1> | +5.00 | -0.000 | +0.323 |
| <X2> | -4.93 | +0.861 | +0.233 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

