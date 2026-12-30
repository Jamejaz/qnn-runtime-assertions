# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.777, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.878, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.748 | 0.963 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.545 | 0.670 | 0.816 | 0.900 | 0.929 | 0.951 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.856 | 0.988 | 0.999 | 1.000 | 1.000 | 0.998 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 | 0.561 | 0.696 | 0.858 | 0.980 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.507 | 0.523 | 0.574 | 0.683 | 0.737 | 0.780 |
| QAE++ full score [as designed: clean training set] | 0.932 | 0.925 | 0.948 | 0.974 | 0.983 | 0.986 |
| QAE++ fidelity only [as designed: clean training set] | 0.982 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.652 | 0.698 | 0.769 | 0.854 | 0.872 | 0.879 |
| QAE++ fidelity only [poisoned training set] | 0.688 | 0.787 | 0.833 | 0.851 | 0.856 | 0.858 |
| QAE++ full score [trusted set only] | 0.930 | 0.919 | 0.947 | 0.979 | 0.990 | 0.992 |
| QAE++ fidelity only [trusted set only] | 0.983 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.527 | 0.566 | 0.473 | 0.679 | 0.689 | 0.701 |
| QSentry-PCA (best d,K) | 0.536 | 0.551 | 0.459 | 0.356 | 0.342 | 0.339 |
| Spectral signature | 0.478 | 0.487 | 0.532 | 0.552 | 0.559 | 0.565 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.25 / 0.31 | 0.81 / 0.83 | 0.99 / 0.91 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.07 / 0.10 | 0.17 / 0.32 | 0.36 / 0.48 | 0.54 / 0.72 | 0.64 / 0.77 | 0.73 / 0.82 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.46 / 0.60 | 0.94 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.11 | 0.10 / 0.19 | 0.19 / 0.34 | 0.43 / 0.59 | 0.89 / 0.89 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.21 | 0.06 / 0.09 | 0.08 / 0.21 | 0.17 / 0.30 | 0.20 / 0.33 | 0.23 / 0.39 |
| QAE++ full score [as designed: clean training set] | 0.43 / 0.69 | 0.26 / 0.46 | 0.37 / 0.88 | 0.99 / 0.89 | 1.00 / 0.92 | 1.00 / 0.92 |
| QAE++ fidelity only [as designed: clean training set] | 0.92 / 0.92 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.96 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.07 / 0.14 | 0.07 / 0.12 | 0.12 / 0.26 | 0.24 / 0.38 | 0.29 / 0.54 | 0.31 / 0.60 |
| QAE++ fidelity only [poisoned training set] | 0.14 / 0.14 | 0.16 / 0.21 | 0.16 / 0.28 | 0.14 / 0.25 | 0.15 / 0.25 | 0.15 / 0.24 |
| QAE++ full score [trusted set only] | 0.37 / 0.40 | 0.25 / 0.34 | 0.40 / 0.52 | 1.00 / 0.88 | 1.00 / 0.91 | 1.00 / 0.91 |
| QAE++ fidelity only [trusted set only] | 0.94 / 0.91 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.07 / 0.39 | 0.08 / 0.42 | 0.04 / 0.34 | 0.16 / 0.51 | 0.11 / 0.53 | 0.34 / 0.55 |
| QSentry-PCA (best d,K) | 0.06 / 0.40 | 0.06 / 0.35 | 0.02 / 0.25 | 0.02 / 0.24 | 0.01 / 0.23 | 0.01 / 0.23 |
| Spectral signature | 0.04 / 0.34 | 0.03 / 0.34 | 0.06 / 0.38 | 0.04 / 0.41 | 0.03 / 0.41 | 0.02 / 0.42 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.746 ± 0.052 | 0.979 ± 0.012 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.572 ± 0.031 | 0.703 ± 0.031 | 0.849 ± 0.014 | 0.912 ± 0.020 | 0.936 ± 0.022 | 0.955 ± 0.013 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.879 ± 0.040 | 0.994 ± 0.005 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.562 ± 0.041 | 0.545 ± 0.059 | 0.688 ± 0.053 | 0.868 ± 0.033 | 0.987 ± 0.003 | 0.998 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.488 ± 0.044 | 0.526 ± 0.033 | 0.528 ± 0.033 | 0.665 ± 0.070 | 0.719 ± 0.068 | 0.775 ± 0.045 |
| QAE++ full score [as designed: clean training set] | 0.916 ± 0.015 | 0.909 ± 0.012 | 0.943 ± 0.011 | 0.981 ± 0.002 | 0.989 ± 0.001 | 0.996 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.984 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.626 ± 0.047 | 0.706 ± 0.016 | 0.772 ± 0.032 | 0.831 ± 0.027 | 0.853 ± 0.028 | 0.860 ± 0.026 |
| QAE++ fidelity only [poisoned training set] | 0.676 ± 0.052 | 0.783 ± 0.038 | 0.838 ± 0.025 | 0.850 ± 0.008 | 0.849 ± 0.013 | 0.850 ± 0.014 |
| QAE++ full score [trusted set only] | 0.912 ± 0.017 | 0.931 ± 0.006 | 0.945 ± 0.008 | 0.984 ± 0.004 | 0.994 ± 0.001 | 0.995 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.980 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.577 ± 0.088 | 0.624 ± 0.070 | 0.598 ± 0.050 | 0.577 ± 0.088 | 0.611 ± 0.099 | 0.692 ± 0.052 |
| QSentry-PCA (best d,K) | 0.576 ± 0.068 | 0.650 ± 0.099 | 0.523 ± 0.035 | 0.394 ± 0.106 | 0.428 ± 0.052 | 0.420 ± 0.043 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.988.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -17.05 | +0.818 | -0.306 |
| <X3> | -13.37 | +0.848 | +0.182 |
| <Y3> | +11.43 | +0.000 | +0.592 |
| <Z3X4> | -8.74 | -0.001 | -0.286 |
| <Z3Y4> | -7.55 | +0.000 | -0.062 |
| <Y7> | -6.08 | +0.000 | -0.578 |
| <Z4Y5> | -5.35 | +0.000 | -0.180 |
| <X2Y3> | +5.10 | +0.000 | +0.382 |
| <X2X3> | -4.87 | +0.486 | +0.115 |
| <X6X7> | -4.52 | +0.494 | +0.056 |
| <Y2Y3> | -4.40 | +0.131 | -0.163 |
| <Y2> | -4.12 | +0.000 | -0.234 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

