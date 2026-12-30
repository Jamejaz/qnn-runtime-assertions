# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.999, "acc_original": 0.979}, "6": {"acc_reconstruction": 0.938, "acc_original": 0.979}, "7": {"acc_reconstruction": 0.977, "acc_original": 0.979}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.818 | 0.945 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.595 | 0.828 | 0.975 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.885 | 0.961 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.501 | 0.556 | 0.681 | 0.943 | 0.997 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.547 | 0.541 | 0.590 | 0.800 | 0.978 | 0.969 |
| QAE++ full score [as designed: clean training set] | 0.770 | 0.899 | 0.911 | 0.914 | 0.947 | 0.961 |
| QAE++ fidelity only [as designed: clean training set] | 0.791 | 0.947 | 0.995 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.806 | 0.928 | 0.907 | 0.896 | 0.906 | 0.904 |
| QAE++ fidelity only [poisoned training set] | 0.821 | 0.984 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.914 | 0.963 | 0.930 | 0.891 | 0.904 | 0.913 |
| QAE++ fidelity only [trusted set only] | 0.937 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.584 | 0.578 | 0.740 | 0.939 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) | 0.558 | 0.518 | 0.751 | 0.919 | 0.997 | 0.999 |
| Spectral signature | 0.493 | 0.505 | 0.591 | 0.774 | 0.926 | 1.000 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.46 / 0.52 | 0.82 / 0.76 | 0.99 / 0.81 | 1.00 / 0.90 | 1.00 / 0.86 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.19 | 0.49 / 0.57 | 0.90 / 0.81 | 1.00 / 0.84 | 1.00 / 0.87 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.66 / 0.64 | 0.88 / 0.81 | 1.00 / 0.91 | 1.00 / 0.85 | 1.00 / 0.93 | 1.00 / 0.93 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.08 | 0.09 / 0.15 | 0.18 / 0.28 | 0.77 / 0.79 | 0.98 / 0.90 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.14 | 0.07 / 0.10 | 0.11 / 0.14 | 0.33 / 0.45 | 0.90 / 0.77 | 0.83 / 0.80 |
| QAE++ full score [as designed: clean training set] | 0.30 / 0.35 | 0.24 / 0.60 | 0.08 / 0.58 | 0.08 / 0.40 | 0.35 / 0.77 | 0.83 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.46 / 0.54 | 0.79 / 0.78 | 0.98 / 0.84 | 1.00 / 0.80 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.42 / 0.51 | 0.25 / 0.55 | 0.10 / 0.17 | 0.07 / 0.11 | 0.05 / 0.23 | 0.03 / 0.05 |
| QAE++ fidelity only [poisoned training set] | 0.52 / 0.53 | 0.92 / 0.90 | 1.00 / 0.87 | 1.00 / 0.87 | 1.00 / 0.88 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.73 / 0.78 | 0.86 / 0.80 | 0.23 / 0.41 | 0.05 / 0.11 | 0.03 / 0.40 | 0.03 / 0.05 |
| QAE++ fidelity only [trusted set only] | 0.89 / 0.86 | 0.99 / 0.95 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.11 / 0.31 | 0.08 / 0.30 | 0.20 / 0.43 | 0.73 / 0.70 | 1.00 / 0.97 | 1.00 / 1.00 |
| QSentry-PCA (best d,K) | 0.07 / 0.29 | 0.06 / 0.25 | 0.24 / 0.43 | 0.64 / 0.64 | 0.99 / 0.93 | 1.00 / 0.88 |
| Spectral signature | 0.05 / 0.20 | 0.05 / 0.19 | 0.11 / 0.30 | 0.29 / 0.47 | 0.68 / 0.66 | 1.00 / 0.80 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.839 ± 0.172 | 0.941 ± 0.062 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 ± 0.132 | 0.884 ± 0.073 | 0.973 ± 0.021 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.813 ± 0.176 | 0.973 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.608 ± 0.107 | 0.540 ± 0.088 | 0.725 ± 0.206 | 0.941 ± 0.114 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.576 ± 0.101 | 0.670 ± 0.124 | 0.621 ± 0.131 | 0.748 ± 0.126 | 0.981 ± 0.020 | 0.985 ± 0.029 |
| QAE++ full score [as designed: clean training set] | 0.786 ± 0.115 | 0.939 ± 0.047 | 0.892 ± 0.020 | 0.905 ± 0.018 | 0.953 ± 0.012 | 0.991 ± 0.007 |
| QAE++ fidelity only [as designed: clean training set] | 0.787 ± 0.118 | 0.940 ± 0.049 | 0.999 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.775 ± 0.129 | 0.883 ± 0.059 | 0.967 ± 0.009 | 0.917 ± 0.008 | 0.956 ± 0.004 | 0.929 ± 0.007 |
| QAE++ fidelity only [poisoned training set] | 0.815 ± 0.115 | 0.980 ± 0.032 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.906 ± 0.068 | 0.935 ± 0.012 | 0.905 ± 0.016 | 0.926 ± 0.015 | 0.932 ± 0.009 | 0.925 ± 0.012 |
| QAE++ fidelity only [trusted set only] | 0.895 ± 0.087 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.673 ± 0.110 | 0.704 ± 0.091 | 0.780 ± 0.128 | 0.756 ± 0.173 | 0.928 ± 0.090 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.721 ± 0.067 | 0.638 ± 0.090 | 0.715 ± 0.065 | 0.673 ± 0.216 | 0.961 ± 0.047 | 0.890 ± 0.303 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z2X3> | +66.02 | -0.000 | +0.217 |
| <X6Z7> | +30.94 | -0.000 | +0.104 |
| <Y4Z5> | -29.82 | +0.000 | -0.019 |
| <Y1Z2> | +24.23 | +0.000 | +0.006 |
| <X0Z1> | +21.09 | -0.000 | +0.058 |
| <X1Z2> | +19.53 | -0.000 | +0.197 |
| <X4Z5> | +18.94 | +0.000 | +0.360 |
| <Z5X6> | +17.40 | -0.000 | +0.097 |
| <Z2Y3> | -16.86 | +0.000 | -0.014 |
| <X7Z0> | -15.22 | -0.000 | -0.188 |
| <Y6Z7> | +13.39 | +0.000 | +0.009 |
| <Y7Z0> | +5.92 | +0.000 | +0.023 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

