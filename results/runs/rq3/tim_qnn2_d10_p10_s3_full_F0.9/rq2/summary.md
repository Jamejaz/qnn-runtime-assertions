# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.966, "acc_original": 0.999}, "6": {"acc_reconstruction": 0.94, "acc_original": 0.999}, "7": {"acc_reconstruction": 0.962, "acc_original": 0.999}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.761 | 0.931 | 0.995 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.579 | 0.811 | 0.968 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.859 | 0.965 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.578 | 0.692 | 0.926 | 0.997 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.518 | 0.518 | 0.528 | 0.639 | 0.834 | 0.884 |
| QAE++ full score [as designed: clean training set] | 0.700 | 0.819 | 0.868 | 0.879 | 0.896 | 0.877 |
| QAE++ fidelity only [as designed: clean training set] | 0.700 | 0.861 | 0.973 | 0.998 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.755 | 0.894 | 0.893 | 0.881 | 0.924 | 0.948 |
| QAE++ fidelity only [poisoned training set] | 0.759 | 0.964 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.921 | 0.959 | 0.939 | 0.922 | 0.953 | 0.938 |
| QAE++ fidelity only [trusted set only] | 0.937 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.524 | 0.614 | 0.640 | 0.811 | 0.966 | 0.992 |
| QSentry-PCA (best d,K) | 0.522 | 0.481 | 0.565 | 0.810 | 0.949 | 0.997 |
| Spectral signature | 0.493 | 0.491 | 0.490 | 0.652 | 0.689 | 0.673 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.28 / 0.24 | 0.78 / 0.76 | 0.97 / 0.82 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.18 | 0.45 / 0.55 | 0.88 / 0.78 | 0.99 / 0.91 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.55 / 0.61 | 0.88 / 0.78 | 1.00 / 0.90 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.09 | 0.09 / 0.21 | 0.22 / 0.29 | 0.72 / 0.72 | 0.98 / 0.80 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.06 | 0.04 / 0.07 | 0.08 / 0.13 | 0.12 / 0.10 | 0.39 / 0.51 | 0.21 / 0.27 |
| QAE++ full score [as designed: clean training set] | 0.15 / 0.18 | 0.11 / 0.41 | 0.08 / 0.09 | 0.09 / 0.07 | 0.06 / 0.09 | 0.02 / 0.00 |
| QAE++ fidelity only [as designed: clean training set] | 0.27 / 0.17 | 0.51 / 0.56 | 0.84 / 0.80 | 0.99 / 0.89 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.32 / 0.41 | 0.10 / 0.15 | 0.09 / 0.11 | 0.14 / 0.11 | 0.18 / 0.20 | 0.32 / 0.42 |
| QAE++ fidelity only [poisoned training set] | 0.51 / 0.61 | 0.86 / 0.85 | 1.00 / 0.94 | 1.00 / 0.84 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.77 / 0.75 | 0.73 / 0.80 | 0.46 / 0.60 | 0.30 / 0.67 | 0.61 / 0.69 | 0.32 / 0.45 |
| QAE++ fidelity only [trusted set only] | 0.88 / 0.82 | 0.99 / 0.91 | 1.00 / 0.88 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.28 | 0.11 / 0.32 | 0.13 / 0.35 | 0.41 / 0.50 | 0.85 / 0.81 | 0.99 / 1.00 |
| QSentry-PCA (best d,K) | 0.04 / 0.27 | 0.05 / 0.23 | 0.05 / 0.27 | 0.41 / 0.50 | 0.75 / 0.75 | 0.99 / 0.89 |
| Spectral signature | 0.05 / 0.19 | 0.03 / 0.20 | 0.05 / 0.20 | 0.21 / 0.37 | 0.25 / 0.43 | 0.35 / 0.45 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.798 ± 0.121 | 0.914 ± 0.147 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.657 ± 0.182 | 0.826 ± 0.102 | 0.988 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.801 ± 0.163 | 0.983 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.584 ± 0.072 | 0.620 ± 0.145 | 0.677 ± 0.108 | 0.963 ± 0.025 | 0.998 ± 0.006 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.554 ± 0.124 | 0.483 ± 0.137 | 0.519 ± 0.118 | 0.665 ± 0.191 | 0.716 ± 0.113 | 0.921 ± 0.024 |
| QAE++ full score [as designed: clean training set] | 0.717 ± 0.185 | 0.791 ± 0.104 | 0.866 ± 0.064 | 0.849 ± 0.027 | 0.890 ± 0.010 | 0.886 ± 0.013 |
| QAE++ fidelity only [as designed: clean training set] | 0.709 ± 0.167 | 0.827 ± 0.104 | 0.965 ± 0.071 | 0.999 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.824 ± 0.118 | 0.858 ± 0.107 | 0.890 ± 0.018 | 0.818 ± 0.047 | 0.909 ± 0.036 | 0.929 ± 0.022 |
| QAE++ fidelity only [poisoned training set] | 0.792 ± 0.154 | 0.924 ± 0.125 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.938 ± 0.081 | 0.968 ± 0.009 | 0.948 ± 0.022 | 0.882 ± 0.031 | 0.944 ± 0.017 | 0.929 ± 0.020 |
| QAE++ fidelity only [trusted set only] | 0.953 ± 0.069 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.696 ± 0.081 | 0.623 ± 0.220 | 0.717 ± 0.111 | 0.787 ± 0.129 | 0.824 ± 0.159 | 0.997 ± 0.009 |
| QSentry-PCA (best d,K) | 0.691 ± 0.110 | 0.531 ± 0.125 | 0.616 ± 0.184 | 0.709 ± 0.122 | 0.661 ± 0.204 | 0.290 ± 0.228 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | +155.85 | -0.000 | +0.195 |
| <Z5X6> | -29.86 | -0.000 | -0.182 |
| <Z5Y6> | -18.02 | +0.000 | -0.015 |
| <Y5Z6> | -15.48 | +0.000 | -0.020 |
| <Z4Y5> | -15.04 | +0.000 | -0.023 |
| <X5Z6> | +13.58 | +0.000 | +0.182 |
| <Z0Y1> | +13.43 | +0.000 | +0.012 |
| <Z0X1> | +10.42 | -0.000 | +0.381 |
| <X1Z2> | +4.95 | -0.000 | +0.334 |
| <X2Z3> | +4.85 | -0.000 | +0.206 |
| <X6Z7> | -4.80 | -0.000 | -0.148 |
| <Z2Z3> | +4.68 | +0.374 | +0.853 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

