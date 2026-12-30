# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.912, "acc_original": 0.995}, "6": {"acc_reconstruction": 0.98, "acc_original": 0.995}, "7": {"acc_reconstruction": 0.993, "acc_original": 0.995}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.867 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.586 | 0.814 | 0.987 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.949 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.521 | 0.547 | 0.752 | 0.989 | 1.000 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.550 | 0.594 | 0.740 | 0.947 | 0.976 | 0.993 |
| QAE++ full score [as designed: clean training set] | 0.884 | 0.934 | 0.924 | 0.961 | 0.980 | 0.994 |
| QAE++ fidelity only [as designed: clean training set] | 0.912 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.774 | 0.884 | 0.903 | 0.957 | 0.982 | 0.996 |
| QAE++ fidelity only [poisoned training set] | 0.774 | 0.964 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.944 | 0.945 | 0.951 | 0.977 | 0.999 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.969 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.578 | 0.710 | 0.900 | 0.991 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) | 0.610 | 0.586 | 0.794 | 0.988 | 0.998 | 0.995 |
| Spectral signature | 0.483 | 0.491 | 0.655 | 0.848 | 0.959 | 0.999 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.50 / 0.59 | 0.99 / 0.88 | 1.00 / 0.79 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.14 / 0.21 | 0.40 / 0.52 | 0.95 / 0.84 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.81 / 0.78 | 1.00 / 0.83 | 1.00 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.12 | 0.07 / 0.12 | 0.25 / 0.36 | 0.93 / 0.88 | 1.00 / 0.78 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.08 / 0.13 | 0.11 / 0.20 | 0.24 / 0.35 | 0.72 / 0.73 | 0.85 / 0.80 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.60 / 0.61 | 0.12 / 0.16 | 0.17 / 0.20 | 0.62 / 0.42 | 1.00 / 0.76 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.84 / 0.86 | 0.99 / 0.98 | 1.00 / 0.89 | 1.00 / 0.93 | 1.00 / 0.90 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.26 / 0.35 | 0.06 / 0.30 | 0.10 / 0.23 | 0.49 / 0.37 | 1.00 / 0.84 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.58 / 0.64 | 0.89 / 0.88 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.87 | 1.00 / 0.85 |
| QAE++ full score [trusted set only] | 0.83 / 0.80 | 0.33 / 0.80 | 0.31 / 0.34 | 1.00 / 0.90 | 1.00 / 0.92 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.95 / 0.87 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.86 | 1.00 / 0.93 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.30 | 0.19 / 0.40 | 0.56 / 0.60 | 0.97 / 0.93 | 0.99 / 0.98 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.06 / 0.32 | 0.07 / 0.29 | 0.18 / 0.45 | 0.93 / 0.90 | 0.99 / 0.98 | 0.96 / 0.98 |
| Spectral signature | 0.03 / 0.18 | 0.04 / 0.19 | 0.17 / 0.35 | 0.39 / 0.54 | 0.76 / 0.71 | 1.00 / 0.80 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.903 ± 0.089 | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.611 ± 0.184 | 0.810 ± 0.108 | 0.981 ± 0.035 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.919 ± 0.060 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.405 ± 0.143 | 0.621 ± 0.174 | 0.839 ± 0.069 | 0.996 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.533 ± 0.109 | 0.641 ± 0.140 | 0.822 ± 0.063 | 0.962 ± 0.018 | 0.984 ± 0.024 | 0.989 ± 0.008 |
| QAE++ full score [as designed: clean training set] | 0.868 ± 0.070 | 0.934 ± 0.009 | 0.916 ± 0.016 | 0.973 ± 0.007 | 0.974 ± 0.008 | 0.995 ± 0.006 |
| QAE++ fidelity only [as designed: clean training set] | 0.874 ± 0.139 | 0.997 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.688 ± 0.167 | 0.915 ± 0.077 | 0.931 ± 0.013 | 0.978 ± 0.008 | 0.978 ± 0.008 | 0.992 ± 0.006 |
| QAE++ fidelity only [poisoned training set] | 0.772 ± 0.162 | 0.906 ± 0.112 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.901 ± 0.087 | 0.950 ± 0.027 | 0.948 ± 0.016 | 0.982 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.915 ± 0.106 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.717 ± 0.110 | 0.667 ± 0.129 | 0.771 ± 0.150 | 0.891 ± 0.068 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.721 ± 0.104 | 0.638 ± 0.107 | 0.597 ± 0.345 | 0.880 ± 0.039 | 0.950 ± 0.085 | 0.900 ± 0.071 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4Y5> | -131.78 | +0.000 | -0.158 |
| <Z2X3> | -117.24 | -0.000 | -0.591 |
| <X6Z7> | -76.97 | -0.000 | -0.303 |
| <X2Z3> | +37.20 | -0.000 | +0.556 |
| <Y2Z3> | -33.11 | +0.000 | -0.259 |
| <Y3Z4> | -29.09 | +0.000 | -0.064 |
| <X4Z5> | +21.09 | +0.000 | +0.138 |
| <X2Y3> | -19.29 | +0.000 | -0.132 |
| <Z4X5> | -15.69 | -0.000 | -0.387 |
| <X1X2> | -14.89 | +0.856 | +0.141 |
| <X0X1> | -13.99 | +0.918 | +0.132 |
| <Y4Y5> | +13.94 | -0.267 | -0.035 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

