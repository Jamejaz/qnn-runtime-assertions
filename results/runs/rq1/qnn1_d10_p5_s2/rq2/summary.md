# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 7161 samples labelled 0, 1238 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.659, "acc_original": 0.99}, "6": {"acc_reconstruction": 0.831, "acc_original": 0.99}, "7": {"acc_reconstruction": 0.935, "acc_original": 0.99}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.665 | 0.865 | 0.983 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 | 0.746 | 0.886 | 0.975 | 0.983 | 0.982 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.669 | 0.923 | 0.997 | 1.000 | 1.000 | 0.998 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.500 | 0.521 | 0.655 | 0.911 | 0.984 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.537 | 0.604 | 0.772 | 0.883 | 0.919 | 0.940 |
| QAE++ full score [as designed: clean training set] | 0.863 | 0.879 | 0.896 | 0.944 | 0.971 | 0.978 |
| QAE++ fidelity only [as designed: clean training set] | 0.920 | 0.993 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.827 | 0.850 | 0.878 | 0.947 | 0.964 | 0.973 |
| QAE++ fidelity only [poisoned training set] | 0.894 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.843 | 0.868 | 0.895 | 0.950 | 0.966 | 0.973 |
| QAE++ fidelity only [trusted set only] | 0.919 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.538 | 0.726 | 0.869 | 0.944 | 0.968 | 0.976 |
| QSentry-PCA (best d,K) | 0.516 | 0.720 | 0.874 | 0.943 | 0.964 | 0.969 |
| Spectral signature | 0.462 | 0.464 | 0.663 | 0.764 | 0.795 | 0.805 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.15 / 0.22 | 0.46 / 0.59 | 0.92 / 0.75 | 1.00 / 0.88 | 1.00 / 0.81 | 1.00 / 0.78 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.10 | 0.29 / 0.44 | 0.50 / 0.60 | 0.86 / 0.77 | 0.90 / 0.79 | 0.90 / 0.83 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.19 / 0.24 | 0.66 / 0.69 | 0.99 / 0.87 | 1.00 / 0.94 | 1.00 / 0.86 | 1.00 / 0.79 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.06 | 0.05 / 0.10 | 0.15 / 0.24 | 0.60 / 0.66 | 0.92 / 0.84 | 1.00 / 0.80 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.06 | 0.11 / 0.18 | 0.31 / 0.47 | 0.58 / 0.63 | 0.65 / 0.68 | 0.74 / 0.67 |
| QAE++ full score [as designed: clean training set] | 0.22 / 0.38 | 0.18 / 0.25 | 0.27 / 0.35 | 0.48 / 0.51 | 0.73 / 0.81 | 0.85 / 0.80 |
| QAE++ fidelity only [as designed: clean training set] | 0.64 / 0.68 | 0.97 / 0.88 | 1.00 / 0.91 | 1.00 / 0.84 | 1.00 / 0.84 | 1.00 / 0.81 |
| QAE++ full score [poisoned training set] | 0.14 / 0.17 | 0.12 / 0.17 | 0.18 / 0.30 | 0.36 / 0.78 | 0.75 / 0.78 | 1.00 / 0.76 |
| QAE++ fidelity only [poisoned training set] | 0.60 / 0.57 | 0.96 / 0.86 | 1.00 / 0.85 | 1.00 / 0.86 | 1.00 / 0.82 | 1.00 / 0.81 |
| QAE++ full score [trusted set only] | 0.13 / 0.29 | 0.14 / 0.28 | 0.19 / 0.24 | 0.39 / 0.76 | 0.74 / 0.76 | 1.00 / 0.75 |
| QAE++ fidelity only [trusted set only] | 0.73 / 0.75 | 0.99 / 0.84 | 1.00 / 0.81 | 1.00 / 0.84 | 1.00 / 0.77 | 1.00 / 0.79 |
| QSentry-ICA (best d,K) | 0.05 / 0.28 | 0.20 / 0.42 | 0.52 / 0.60 | 0.74 / 0.74 | 0.85 / 0.80 | 0.88 / 0.83 |
| QSentry-PCA (best d,K) | 0.06 / 0.27 | 0.19 / 0.41 | 0.51 / 0.60 | 0.72 / 0.74 | 0.84 / 0.80 | 0.85 / 0.81 |
| Spectral signature | 0.03 / 0.16 | 0.02 / 0.17 | 0.20 / 0.36 | 0.38 / 0.48 | 0.45 / 0.52 | 0.48 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.681 ± 0.064 | 0.890 ± 0.044 | 0.982 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.577 ± 0.049 | 0.734 ± 0.070 | 0.895 ± 0.018 | 0.980 ± 0.007 | 0.986 ± 0.002 | 0.984 ± 0.005 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.683 ± 0.072 | 0.930 ± 0.026 | 0.998 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.465 ± 0.093 | 0.481 ± 0.031 | 0.621 ± 0.117 | 0.896 ± 0.045 | 0.982 ± 0.005 | 0.998 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.554 ± 0.050 | 0.597 ± 0.050 | 0.780 ± 0.067 | 0.871 ± 0.038 | 0.935 ± 0.029 | 0.962 ± 0.017 |
| QAE++ full score [as designed: clean training set] | 0.855 ± 0.030 | 0.870 ± 0.025 | 0.890 ± 0.024 | 0.952 ± 0.017 | 0.976 ± 0.007 | 0.986 ± 0.004 |
| QAE++ fidelity only [as designed: clean training set] | 0.902 ± 0.038 | 0.992 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.836 ± 0.048 | 0.846 ± 0.018 | 0.877 ± 0.015 | 0.950 ± 0.008 | 0.975 ± 0.003 | 0.983 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.875 ± 0.038 | 0.990 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.836 ± 0.022 | 0.846 ± 0.012 | 0.886 ± 0.010 | 0.966 ± 0.004 | 0.982 ± 0.001 | 0.989 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.902 ± 0.032 | 0.995 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.576 ± 0.051 | 0.654 ± 0.096 | 0.714 ± 0.089 | 0.877 ± 0.025 | 0.922 ± 0.019 | 0.918 ± 0.029 |
| QSentry-PCA (best d,K) | 0.563 ± 0.042 | 0.614 ± 0.048 | 0.696 ± 0.085 | 0.876 ± 0.021 | 0.923 ± 0.010 | 0.912 ± 0.034 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.992.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +11.44 | +0.000 | +0.312 |
| <X3> | -8.93 | +0.848 | +0.404 |
| <X5Z6> | +6.75 | +0.029 | +0.309 |
| <Z3Z4> | -6.40 | +0.016 | -0.457 |
| <Z3X4> | +5.67 | -0.001 | +0.287 |
| <X2X3> | -4.63 | +0.486 | +0.112 |
| <X4Z5> | -3.99 | -0.096 | -0.523 |
| <Y2Z3> | -3.97 | +0.000 | -0.105 |
| <Y2> | -3.85 | +0.000 | -0.200 |
| <Y6X7> | +3.56 | +0.000 | +0.165 |
| <X0> | -3.29 | +0.329 | -0.030 |
| <X1Y2> | +3.23 | +0.000 | +0.212 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

