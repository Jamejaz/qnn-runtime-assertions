# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 6171 samples labelled 0, 248 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.881, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.959, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.651 | 0.891 | 0.996 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.539 | 0.681 | 0.811 | 0.920 | 0.959 | 0.969 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.648 | 0.890 | 0.996 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.506 | 0.548 | 0.631 | 0.852 | 0.951 | 0.991 |
| Readout (Z, model output) + IF  [reference-set control] | 0.527 | 0.548 | 0.668 | 0.799 | 0.869 | 0.873 |
| QAE++ full score [as designed: clean training set] | 0.729 | 0.775 | 0.837 | 0.911 | 0.944 | 0.954 |
| QAE++ fidelity only [as designed: clean training set] | 0.773 | 0.922 | 0.980 | 0.992 | 0.994 | 0.995 |
| QAE++ full score [poisoned training set] | 0.774 | 0.801 | 0.863 | 0.930 | 0.960 | 0.965 |
| QAE++ fidelity only [poisoned training set] | 0.827 | 0.958 | 0.993 | 0.997 | 0.998 | 0.998 |
| QAE++ full score [trusted set only] | 0.775 | 0.809 | 0.875 | 0.942 | 0.966 | 0.972 |
| QAE++ fidelity only [trusted set only] | 0.834 | 0.958 | 0.995 | 0.998 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.593 | 0.598 | 0.661 | 0.643 | 0.681 | 0.704 |
| QSentry-PCA (best d,K) | 0.550 | 0.546 | 0.577 | 0.664 | 0.674 | 0.684 |
| Spectral signature | 0.468 | 0.470 | 0.466 | 0.456 | 0.455 | 0.449 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.16 / 0.15 | 0.52 / 0.35 | 0.99 / 0.61 | 1.00 / 0.50 | 1.00 / 0.52 | 1.00 / 0.54 |
| Shadow, input state, Z only + IF  [ablation] | 0.06 / 0.04 | 0.17 / 0.15 | 0.31 / 0.25 | 0.58 / 0.38 | 0.73 / 0.48 | 0.81 / 0.45 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.16 / 0.14 | 0.57 / 0.43 | 0.98 / 0.53 | 1.00 / 0.61 | 1.00 / 0.53 | 1.00 / 0.44 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.03 / 0.03 | 0.06 / 0.05 | 0.10 / 0.08 | 0.38 / 0.29 | 0.69 / 0.47 | 0.96 / 0.43 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.09 | 0.06 / 0.05 | 0.18 / 0.15 | 0.27 / 0.24 | 0.42 / 0.30 | 0.45 / 0.34 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.07 | 0.08 / 0.06 | 0.10 / 0.09 | 0.14 / 0.18 | 0.30 / 0.45 | 0.62 / 0.44 |
| QAE++ fidelity only [as designed: clean training set] | 0.32 / 0.26 | 0.62 / 0.47 | 0.89 / 0.54 | 0.99 / 0.55 | 1.00 / 0.51 | 0.99 / 0.44 |
| QAE++ full score [poisoned training set] | 0.12 / 0.13 | 0.10 / 0.09 | 0.11 / 0.11 | 0.13 / 0.44 | 0.85 / 0.55 | 0.94 / 0.47 |
| QAE++ fidelity only [poisoned training set] | 0.45 / 0.34 | 0.78 / 0.46 | 0.98 / 0.44 | 1.00 / 0.59 | 1.00 / 0.41 | 1.00 / 0.45 |
| QAE++ full score [trusted set only] | 0.09 / 0.08 | 0.09 / 0.08 | 0.13 / 0.12 | 0.24 / 0.46 | 0.94 / 0.44 | 1.00 / 0.46 |
| QAE++ fidelity only [trusted set only] | 0.47 / 0.35 | 0.78 / 0.57 | 0.98 / 0.50 | 1.00 / 0.40 | 1.00 / 0.43 | 1.00 / 0.46 |
| QSentry-ICA (best d,K) | 0.05 / 0.09 | 0.13 / 0.10 | 0.12 / 0.11 | 0.05 / 0.11 | 0.06 / 0.12 | 0.09 / 0.12 |
| QSentry-PCA (best d,K) | 0.06 / 0.08 | 0.06 / 0.09 | 0.07 / 0.09 | 0.08 / 0.11 | 0.05 / 0.12 | 0.07 / 0.12 |
| Spectral signature | 0.03 / 0.02 | 0.02 / 0.03 | 0.04 / 0.05 | 0.04 / 0.04 | 0.03 / 0.02 | 0.04 / 0.03 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.652 ± 0.063 | 0.899 ± 0.041 | 0.995 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 ± 0.068 | 0.681 ± 0.067 | 0.833 ± 0.054 | 0.935 ± 0.034 | 0.959 ± 0.019 | 0.971 ± 0.013 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.690 ± 0.069 | 0.908 ± 0.015 | 0.996 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 ± 0.072 | 0.563 ± 0.072 | 0.650 ± 0.070 | 0.859 ± 0.039 | 0.961 ± 0.012 | 0.989 ± 0.005 |
| Readout (Z, model output) + IF  [reference-set control] | 0.552 ± 0.050 | 0.601 ± 0.064 | 0.722 ± 0.071 | 0.799 ± 0.037 | 0.852 ± 0.059 | 0.869 ± 0.045 |
| QAE++ full score [as designed: clean training set] | 0.678 ± 0.020 | 0.739 ± 0.046 | 0.832 ± 0.029 | 0.926 ± 0.010 | 0.945 ± 0.006 | 0.962 ± 0.005 |
| QAE++ fidelity only [as designed: clean training set] | 0.737 ± 0.036 | 0.905 ± 0.027 | 0.979 ± 0.013 | 0.996 ± 0.003 | 0.996 ± 0.002 | 0.998 ± 0.002 |
| QAE++ full score [poisoned training set] | 0.714 ± 0.049 | 0.781 ± 0.032 | 0.871 ± 0.015 | 0.928 ± 0.005 | 0.959 ± 0.002 | 0.971 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.775 ± 0.051 | 0.945 ± 0.021 | 0.990 ± 0.010 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.689 ± 0.057 | 0.803 ± 0.027 | 0.868 ± 0.011 | 0.947 ± 0.002 | 0.968 ± 0.002 | 0.978 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.778 ± 0.043 | 0.948 ± 0.024 | 0.997 ± 0.002 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.598 ± 0.063 | 0.615 ± 0.050 | 0.773 ± 0.058 | 0.718 ± 0.056 | 0.750 ± 0.058 | 0.739 ± 0.139 |
| QSentry-PCA (best d,K) | 0.560 ± 0.039 | 0.584 ± 0.090 | 0.592 ± 0.174 | 0.672 ± 0.081 | 0.697 ± 0.052 | 0.718 ± 0.053 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.992.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y4Z5> | -11.07 | +0.000 | -0.112 |
| <X5Z6> | +6.23 | +0.029 | +0.268 |
| <X6X7> | -5.30 | +0.494 | +0.047 |
| <Y5X6> | -5.20 | +0.000 | -0.128 |
| <Y5Z6> | +5.09 | +0.000 | +0.300 |
| <X4Z5> | +4.98 | -0.096 | +0.457 |
| <X6> | -4.66 | +0.444 | -0.060 |
| <Y7> | +4.61 | +0.000 | +0.192 |
| <X7> | -4.25 | +0.818 | +0.515 |
| <Y2X3> | -3.98 | +0.000 | -0.305 |
| <X2> | -3.86 | +0.465 | +0.087 |
| <X1Y2> | -3.22 | +0.000 | -0.209 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

