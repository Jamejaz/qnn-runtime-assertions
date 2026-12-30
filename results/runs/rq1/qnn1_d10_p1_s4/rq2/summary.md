# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 6171 samples labelled 0, 248 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.737, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.904, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.738 | 0.963 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.554 | 0.682 | 0.822 | 0.881 | 0.921 | 0.947 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.871 | 0.989 | 0.999 | 1.000 | 1.000 | 0.997 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 | 0.507 | 0.580 | 0.859 | 0.984 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.515 | 0.583 | 0.684 | 0.816 | 0.902 | 0.920 |
| QAE++ full score [as designed: clean training set] | 0.922 | 0.922 | 0.946 | 0.976 | 0.982 | 0.984 |
| QAE++ fidelity only [as designed: clean training set] | 0.982 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.928 | 0.928 | 0.946 | 0.984 | 0.989 | 0.991 |
| QAE++ fidelity only [poisoned training set] | 0.980 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.920 | 0.920 | 0.953 | 0.983 | 0.992 | 0.995 |
| QAE++ fidelity only [trusted set only] | 0.981 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.540 | 0.681 | 0.792 | 0.875 | 0.899 | 0.910 |
| QSentry-PCA (best d,K) | 0.530 | 0.539 | 0.792 | 0.869 | 0.896 | 0.906 |
| Spectral signature | 0.463 | 0.476 | 0.479 | 0.427 | 0.430 | 0.424 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.24 / 0.20 | 0.82 / 0.43 | 0.99 / 0.51 | 1.00 / 0.49 | 1.00 / 0.60 | 1.00 / 0.41 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.05 | 0.20 / 0.17 | 0.38 / 0.29 | 0.52 / 0.33 | 0.60 / 0.39 | 0.71 / 0.38 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.47 / 0.34 | 0.94 / 0.57 | 1.00 / 0.50 | 1.00 / 0.51 | 1.00 / 0.48 | 1.00 / 0.49 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.05 | 0.04 / 0.04 | 0.08 / 0.07 | 0.41 / 0.32 | 0.92 / 0.49 | 0.99 / 0.47 |
| Readout (Z, model output) + IF  [reference-set control] | 0.04 / 0.05 | 0.10 / 0.10 | 0.20 / 0.15 | 0.33 / 0.26 | 0.57 / 0.37 | 0.64 / 0.41 |
| QAE++ full score [as designed: clean training set] | 0.38 / 0.29 | 0.23 / 0.27 | 0.40 / 0.34 | 1.00 / 0.56 | 1.00 / 0.58 | 1.00 / 0.51 |
| QAE++ fidelity only [as designed: clean training set] | 0.93 / 0.74 | 1.00 / 0.65 | 1.00 / 0.60 | 1.00 / 0.69 | 1.00 / 0.66 | 1.00 / 0.64 |
| QAE++ full score [poisoned training set] | 0.40 / 0.32 | 0.29 / 0.30 | 0.40 / 0.38 | 1.00 / 0.66 | 1.00 / 0.59 | 1.00 / 0.51 |
| QAE++ fidelity only [poisoned training set] | 0.92 / 0.73 | 1.00 / 0.64 | 1.00 / 0.60 | 1.00 / 0.62 | 1.00 / 0.64 | 1.00 / 0.64 |
| QAE++ full score [trusted set only] | 0.33 / 0.26 | 0.22 / 0.35 | 0.46 / 0.34 | 1.00 / 0.66 | 1.00 / 0.50 | 1.00 / 0.58 |
| QAE++ fidelity only [trusted set only] | 0.94 / 0.56 | 1.00 / 0.66 | 1.00 / 0.64 | 1.00 / 0.64 | 1.00 / 0.54 | 1.00 / 0.62 |
| QSentry-ICA (best d,K) | 0.05 / 0.09 | 0.16 / 0.13 | 0.20 / 0.17 | 0.27 / 0.22 | 0.37 / 0.25 | 0.38 / 0.26 |
| QSentry-PCA (best d,K) | 0.05 / 0.08 | 0.04 / 0.08 | 0.23 / 0.17 | 0.26 / 0.23 | 0.38 / 0.25 | 0.37 / 0.27 |
| Spectral signature | 0.02 / 0.03 | 0.04 / 0.05 | 0.04 / 0.04 | 0.02 / 0.02 | 0.01 / 0.02 | 0.01 / 0.01 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.748 ± 0.045 | 0.969 ± 0.012 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 ± 0.036 | 0.694 ± 0.040 | 0.853 ± 0.023 | 0.926 ± 0.014 | 0.939 ± 0.021 | 0.958 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.866 ± 0.042 | 0.994 ± 0.004 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.501 ± 0.060 | 0.500 ± 0.056 | 0.609 ± 0.036 | 0.847 ± 0.032 | 0.981 ± 0.013 | 0.997 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.545 ± 0.047 | 0.581 ± 0.047 | 0.706 ± 0.016 | 0.804 ± 0.038 | 0.893 ± 0.039 | 0.916 ± 0.039 |
| QAE++ full score [as designed: clean training set] | 0.916 ± 0.025 | 0.938 ± 0.004 | 0.953 ± 0.006 | 0.985 ± 0.002 | 0.990 ± 0.002 | 0.986 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.983 ± 0.013 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.927 ± 0.018 | 0.927 ± 0.006 | 0.964 ± 0.006 | 0.981 ± 0.001 | 0.992 ± 0.002 | 0.992 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.976 ± 0.023 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.901 ± 0.020 | 0.917 ± 0.009 | 0.949 ± 0.007 | 0.993 ± 0.001 | 0.997 ± 0.001 | 0.997 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.981 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.596 ± 0.038 | 0.686 ± 0.058 | 0.766 ± 0.030 | 0.861 ± 0.027 | 0.910 ± 0.018 | 0.930 ± 0.017 |
| QSentry-PCA (best d,K) | 0.569 ± 0.065 | 0.679 ± 0.048 | 0.774 ± 0.037 | 0.849 ± 0.052 | 0.902 ± 0.028 | 0.924 ± 0.020 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.989.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -16.41 | +0.818 | -0.308 |
| <X3> | -13.89 | +0.848 | +0.180 |
| <Y3> | +12.26 | +0.000 | +0.598 |
| <Z3X4> | -9.28 | -0.001 | -0.288 |
| <Z3Y4> | -7.01 | +0.000 | -0.063 |
| <Y7> | -5.63 | +0.000 | -0.578 |
| <Z4Y5> | -5.32 | +0.000 | -0.180 |
| <X2X3> | -4.80 | +0.486 | +0.121 |
| <X2Y3> | +4.79 | +0.000 | +0.388 |
| <Y2Y3> | -4.53 | +0.131 | -0.170 |
| <X6X7> | -4.48 | +0.494 | +0.055 |
| <Y2> | -4.09 | +0.000 | -0.240 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

