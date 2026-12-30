# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.966, "acc_original": 0.997}, "6": {"acc_reconstruction": 0.959, "acc_original": 0.997}, "7": {"acc_reconstruction": 0.964, "acc_original": 0.997}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.739 | 0.946 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 | 0.818 | 0.981 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.857 | 0.978 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 | 0.556 | 0.726 | 0.940 | 0.998 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.543 | 0.514 | 0.536 | 0.647 | 0.829 | 0.916 |
| QAE++ full score [as designed: clean training set] | 0.759 | 0.873 | 0.891 | 0.882 | 0.898 | 0.887 |
| QAE++ fidelity only [as designed: clean training set] | 0.768 | 0.927 | 0.995 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.790 | 0.904 | 0.916 | 0.939 | 0.965 | 0.984 |
| QAE++ fidelity only [poisoned training set] | 0.803 | 0.960 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.929 | 0.958 | 0.947 | 0.946 | 0.974 | 0.995 |
| QAE++ fidelity only [trusted set only] | 0.949 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.499 | 0.618 | 0.631 | 0.817 | 0.970 | 1.000 |
| QSentry-PCA (best d,K) | 0.516 | 0.531 | 0.577 | 0.418 | 0.954 | 1.000 |
| Spectral signature | 0.493 | 0.474 | 0.492 | 0.420 | 0.326 | 0.226 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.30 / 0.26 | 0.79 / 0.77 | 0.98 / 0.82 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.11 / 0.17 | 0.43 / 0.53 | 0.91 / 0.80 | 1.00 / 0.91 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.56 / 0.62 | 0.91 / 0.81 | 0.99 / 0.90 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.07 / 0.15 | 0.24 / 0.34 | 0.79 / 0.80 | 0.99 / 0.86 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.15 | 0.05 / 0.09 | 0.05 / 0.14 | 0.18 / 0.19 | 0.36 / 0.44 | 0.45 / 0.51 |
| QAE++ full score [as designed: clean training set] | 0.21 / 0.31 | 0.15 / 0.46 | 0.08 / 0.07 | 0.07 / 0.13 | 0.05 / 0.08 | 0.02 / 0.03 |
| QAE++ fidelity only [as designed: clean training set] | 0.36 / 0.25 | 0.70 / 0.72 | 0.98 / 0.87 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.35 / 0.46 | 0.18 / 0.31 | 0.11 / 0.24 | 0.16 / 0.56 | 1.00 / 0.88 | 1.00 / 0.90 |
| QAE++ fidelity only [poisoned training set] | 0.42 / 0.48 | 0.83 / 0.81 | 1.00 / 0.87 | 1.00 / 0.86 | 1.00 / 0.86 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.77 / 0.76 | 0.73 / 0.60 | 0.56 / 0.71 | 0.49 / 0.64 | 0.94 / 0.86 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.90 / 0.84 | 0.99 / 0.91 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.25 | 0.10 / 0.33 | 0.13 / 0.33 | 0.37 / 0.50 | 0.86 / 0.84 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.04 / 0.26 | 0.03 / 0.24 | 0.05 / 0.31 | 0.01 / 0.19 | 0.82 / 0.78 | 1.00 / 0.77 |
| Spectral signature | 0.05 / 0.18 | 0.04 / 0.17 | 0.03 / 0.18 | 0.02 / 0.12 | 0.01 / 0.06 | 0.01 / 0.01 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.826 ± 0.114 | 0.927 ± 0.073 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.658 ± 0.201 | 0.791 ± 0.074 | 0.985 ± 0.027 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.886 ± 0.144 | 0.987 ± 0.018 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.436 ± 0.067 | 0.520 ± 0.147 | 0.740 ± 0.211 | 0.967 ± 0.033 | 0.996 ± 0.007 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.462 ± 0.111 | 0.545 ± 0.131 | 0.460 ± 0.219 | 0.664 ± 0.167 | 0.787 ± 0.146 | 0.937 ± 0.029 |
| QAE++ full score [as designed: clean training set] | 0.762 ± 0.137 | 0.865 ± 0.083 | 0.909 ± 0.016 | 0.900 ± 0.028 | 0.943 ± 0.005 | 0.897 ± 0.013 |
| QAE++ fidelity only [as designed: clean training set] | 0.776 ± 0.132 | 0.912 ± 0.083 | 0.994 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.771 ± 0.116 | 0.885 ± 0.060 | 0.879 ± 0.014 | 0.980 ± 0.002 | 0.957 ± 0.008 | 0.981 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.788 ± 0.121 | 0.947 ± 0.072 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.934 ± 0.061 | 0.905 ± 0.017 | 0.937 ± 0.019 | 0.934 ± 0.003 | 0.971 ± 0.005 | 0.992 ± 0.007 |
| QAE++ fidelity only [trusted set only] | 0.954 ± 0.069 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.714 ± 0.116 | 0.707 ± 0.173 | 0.749 ± 0.128 | 0.718 ± 0.168 | 0.808 ± 0.131 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.656 ± 0.097 | 0.579 ± 0.279 | 0.627 ± 0.121 | 0.690 ± 0.088 | 0.777 ± 0.204 | 0.606 ± 0.250 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z2X3> | -78.13 | -0.000 | -0.240 |
| <Z5X6> | -71.12 | -0.000 | -0.312 |
| <X4Z5> | -48.50 | +0.000 | -0.238 |
| <Z0X1> | +46.34 | -0.000 | +0.321 |
| <X5Z6> | +38.99 | +0.000 | +0.323 |
| <Z4X5> | +27.81 | -0.000 | +0.316 |
| <X0Z1> | -22.24 | -0.000 | -0.258 |
| <X2Z3> | +18.40 | -0.000 | +0.291 |
| <Z3X4> | -5.23 | -0.000 | -0.182 |
| <X4X5> | -4.59 | +0.846 | +0.150 |
| <X2X3> | -4.39 | +0.846 | +0.166 |
| <X3X4> | -4.38 | +0.843 | +0.211 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

