# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.997, "acc_original": 0.966}, "6": {"acc_reconstruction": 0.921, "acc_original": 0.966}, "7": {"acc_reconstruction": 0.962, "acc_original": 0.966}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.812 | 0.944 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.596 | 0.825 | 0.977 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.876 | 0.966 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.502 | 0.559 | 0.735 | 0.930 | 0.999 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.534 | 0.540 | 0.607 | 0.790 | 0.929 | 0.903 |
| QAE++ full score [as designed: clean training set] | 0.817 | 0.927 | 0.915 | 0.925 | 0.949 | 0.971 |
| QAE++ fidelity only [as designed: clean training set] | 0.829 | 0.970 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.836 | 0.945 | 0.920 | 0.904 | 0.921 | 0.918 |
| QAE++ fidelity only [poisoned training set] | 0.859 | 0.992 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.940 | 0.965 | 0.931 | 0.895 | 0.902 | 0.920 |
| QAE++ fidelity only [trusted set only] | 0.948 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.574 | 0.637 | 0.781 | 0.932 | 0.998 | 1.000 |
| QSentry-PCA (best d,K) | 0.524 | 0.554 | 0.620 | 0.922 | 0.997 | 1.000 |
| Spectral signature | 0.486 | 0.497 | 0.488 | 0.707 | 0.880 | 0.982 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.45 / 0.52 | 0.82 / 0.75 | 0.99 / 0.81 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.17 | 0.48 / 0.55 | 0.92 / 0.83 | 1.00 / 0.84 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.65 / 0.65 | 0.86 / 0.80 | 1.00 / 0.91 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.11 | 0.07 / 0.15 | 0.23 / 0.37 | 0.76 / 0.76 | 1.00 / 0.84 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.07 | 0.07 / 0.09 | 0.10 / 0.12 | 0.33 / 0.46 | 0.62 / 0.68 | 0.40 / 0.43 |
| QAE++ full score [as designed: clean training set] | 0.46 / 0.45 | 0.55 / 0.68 | 0.11 / 0.27 | 0.09 / 0.12 | 0.36 / 0.85 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.54 / 0.60 | 0.87 / 0.83 | 1.00 / 0.87 | 1.00 / 0.81 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.50 / 0.58 | 0.59 / 0.77 | 0.10 / 0.17 | 0.06 / 0.08 | 0.04 / 0.80 | 0.03 / 0.03 |
| QAE++ fidelity only [poisoned training set] | 0.60 / 0.62 | 0.96 / 0.93 | 1.00 / 0.87 | 1.00 / 0.88 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.84 / 0.77 | 0.91 / 0.83 | 0.22 / 0.25 | 0.04 / 0.32 | 0.03 / 0.05 | 0.07 / 0.05 |
| QAE++ fidelity only [trusted set only] | 0.91 / 0.87 | 1.00 / 0.95 | 1.00 / 0.89 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.08 / 0.30 | 0.11 / 0.33 | 0.28 / 0.45 | 0.68 / 0.69 | 0.99 / 0.96 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.07 / 0.26 | 0.07 / 0.27 | 0.09 / 0.31 | 0.68 / 0.66 | 0.98 / 0.94 | 1.00 / 0.98 |
| Spectral signature | 0.05 / 0.19 | 0.05 / 0.19 | 0.05 / 0.19 | 0.28 / 0.42 | 0.60 / 0.60 | 0.91 / 0.74 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.761 ± 0.248 | 0.925 ± 0.094 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.566 ± 0.194 | 0.873 ± 0.099 | 0.988 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.893 ± 0.057 | 0.957 ± 0.073 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.624 ± 0.117 | 0.616 ± 0.195 | 0.809 ± 0.108 | 0.956 ± 0.086 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.544 ± 0.163 | 0.610 ± 0.100 | 0.559 ± 0.180 | 0.795 ± 0.133 | 0.958 ± 0.059 | 0.965 ± 0.034 |
| QAE++ full score [as designed: clean training set] | 0.826 ± 0.061 | 0.917 ± 0.056 | 0.947 ± 0.009 | 0.905 ± 0.013 | 0.995 ± 0.004 | 1.000 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.820 ± 0.070 | 0.955 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.798 ± 0.159 | 0.942 ± 0.028 | 0.932 ± 0.009 | 0.897 ± 0.017 | 0.980 ± 0.003 | 0.951 ± 0.007 |
| QAE++ fidelity only [poisoned training set] | 0.843 ± 0.116 | 0.990 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.900 ± 0.075 | 0.961 ± 0.003 | 0.948 ± 0.006 | 0.919 ± 0.015 | 0.912 ± 0.016 | 0.967 ± 0.013 |
| QAE++ fidelity only [trusted set only] | 0.896 ± 0.090 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.708 ± 0.133 | 0.615 ± 0.079 | 0.773 ± 0.069 | 0.877 ± 0.083 | 0.962 ± 0.046 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.620 ± 0.149 | 0.677 ± 0.185 | 0.736 ± 0.181 | 0.796 ± 0.154 | 0.937 ± 0.143 | 0.973 ± 0.076 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7Z0> | -140.50 | -0.000 | -0.251 |
| <X6Z7> | +65.94 | -0.000 | +0.170 |
| <Z5X6> | +28.58 | -0.000 | +0.154 |
| <X5Z6> | -25.82 | +0.000 | -0.118 |
| <X4Z5> | +20.35 | +0.000 | +0.380 |
| <Z2X3> | +17.97 | -0.000 | +0.254 |
| <Y4Z5> | -15.95 | +0.000 | -0.005 |
| <Y5Z6> | -14.24 | +0.000 | -0.010 |
| <Y6Z7> | +13.13 | +0.000 | +0.019 |
| <Z2Y3> | -11.75 | +0.000 | -0.005 |
| <X1Z2> | +10.89 | -0.000 | +0.239 |
| <Z7Y0> | -10.30 | +0.000 | -0.014 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

