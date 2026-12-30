# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 6171 samples labelled 0, 248 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.936, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.837, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.787 | 0.912 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 | 0.757 | 0.928 | 0.975 | 0.989 | 0.991 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.832 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.492 | 0.582 | 0.672 | 0.921 | 0.990 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.549 | 0.611 | 0.837 | 0.949 | 0.971 | 0.980 |
| QAE++ full score [as designed: clean training set] | 0.608 | 0.628 | 0.619 | 0.672 | 0.692 | 0.700 |
| QAE++ fidelity only [as designed: clean training set] | 0.639 | 0.701 | 0.714 | 0.733 | 0.738 | 0.738 |
| QAE++ full score [poisoned training set] | 0.633 | 0.661 | 0.693 | 0.733 | 0.753 | 0.765 |
| QAE++ fidelity only [poisoned training set] | 0.660 | 0.747 | 0.787 | 0.797 | 0.799 | 0.803 |
| QAE++ full score [trusted set only] | 0.839 | 0.873 | 0.891 | 0.959 | 0.981 | 0.984 |
| QAE++ fidelity only [trusted set only] | 0.910 | 0.989 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.645 | 0.743 | 0.859 | 0.884 | 0.768 | 0.775 |
| QSentry-PCA (best d,K) | 0.646 | 0.783 | 0.879 | 0.860 | 0.847 | 0.842 |
| Spectral signature | 0.494 | 0.650 | 0.817 | 0.875 | 0.900 | 0.911 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.31 / 0.25 | 0.56 / 0.37 | 0.99 / 0.56 | 1.00 / 0.64 | 1.00 / 0.58 | 1.00 / 0.44 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.07 | 0.29 / 0.23 | 0.67 / 0.43 | 0.86 / 0.46 | 0.96 / 0.47 | 0.96 / 0.49 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.41 / 0.31 | 0.95 / 0.64 | 1.00 / 0.64 | 1.00 / 0.64 | 1.00 / 0.52 | 1.00 / 0.42 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.05 | 0.10 / 0.09 | 0.18 / 0.15 | 0.64 / 0.40 | 0.96 / 0.45 | 1.00 / 0.52 |
| Readout (Z, model output) + IF  [reference-set control] | 0.09 / 0.07 | 0.11 / 0.11 | 0.47 / 0.39 | 0.73 / 0.41 | 0.84 / 0.53 | 0.90 / 0.49 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.05 | 0.07 / 0.07 | 0.06 / 0.05 | 0.08 / 0.07 | 0.07 / 0.07 | 0.05 / 0.04 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.06 | 0.09 / 0.08 | 0.10 / 0.08 | 0.10 / 0.09 | 0.09 / 0.08 | 0.10 / 0.08 |
| QAE++ full score [poisoned training set] | 0.07 / 0.07 | 0.07 / 0.06 | 0.07 / 0.06 | 0.06 / 0.05 | 0.06 / 0.05 | 0.06 / 0.05 |
| QAE++ fidelity only [poisoned training set] | 0.10 / 0.06 | 0.11 / 0.10 | 0.15 / 0.12 | 0.15 / 0.13 | 0.15 / 0.11 | 0.15 / 0.12 |
| QAE++ full score [trusted set only] | 0.15 / 0.16 | 0.16 / 0.14 | 0.23 / 0.19 | 0.58 / 0.41 | 1.00 / 0.52 | 1.00 / 0.56 |
| QAE++ fidelity only [trusted set only] | 0.66 / 0.44 | 0.94 / 0.72 | 1.00 / 0.73 | 1.00 / 0.71 | 1.00 / 0.75 | 1.00 / 0.72 |
| QSentry-ICA (best d,K) | 0.10 / 0.11 | 0.14 / 0.15 | 0.38 / 0.20 | 0.34 / 0.21 | 0.05 / 0.14 | 0.13 / 0.15 |
| QSentry-PCA (best d,K) | 0.10 / 0.11 | 0.20 / 0.17 | 0.48 / 0.20 | 0.17 / 0.15 | 0.14 / 0.16 | 0.14 / 0.16 |
| Spectral signature | 0.05 / 0.06 | 0.16 / 0.13 | 0.42 / 0.33 | 0.56 / 0.44 | 0.62 / 0.48 | 0.67 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.780 ± 0.042 | 0.923 ± 0.015 | 0.997 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.603 ± 0.069 | 0.774 ± 0.026 | 0.928 ± 0.014 | 0.975 ± 0.006 | 0.988 ± 0.004 | 0.989 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.815 ± 0.033 | 0.995 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 ± 0.076 | 0.486 ± 0.056 | 0.671 ± 0.020 | 0.929 ± 0.029 | 0.992 ± 0.004 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.643 ± 0.056 | 0.661 ± 0.050 | 0.853 ± 0.055 | 0.953 ± 0.021 | 0.976 ± 0.015 | 0.985 ± 0.007 |
| QAE++ full score [as designed: clean training set] | 0.558 ± 0.050 | 0.630 ± 0.049 | 0.657 ± 0.050 | 0.681 ± 0.018 | 0.715 ± 0.041 | 0.706 ± 0.035 |
| QAE++ fidelity only [as designed: clean training set] | 0.615 ± 0.036 | 0.688 ± 0.045 | 0.704 ± 0.029 | 0.722 ± 0.030 | 0.722 ± 0.030 | 0.721 ± 0.030 |
| QAE++ full score [poisoned training set] | 0.639 ± 0.049 | 0.672 ± 0.018 | 0.680 ± 0.017 | 0.747 ± 0.026 | 0.774 ± 0.021 | 0.776 ± 0.024 |
| QAE++ fidelity only [poisoned training set] | 0.649 ± 0.031 | 0.728 ± 0.042 | 0.777 ± 0.025 | 0.783 ± 0.024 | 0.786 ± 0.017 | 0.783 ± 0.022 |
| QAE++ full score [trusted set only] | 0.845 ± 0.036 | 0.880 ± 0.017 | 0.910 ± 0.011 | 0.964 ± 0.006 | 0.984 ± 0.002 | 0.990 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.893 ± 0.047 | 0.989 ± 0.007 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.658 ± 0.092 | 0.640 ± 0.065 | 0.782 ± 0.120 | 0.858 ± 0.070 | 0.854 ± 0.069 | 0.817 ± 0.052 |
| QSentry-PCA (best d,K) | 0.648 ± 0.067 | 0.582 ± 0.063 | 0.826 ± 0.088 | 0.890 ± 0.057 | 0.862 ± 0.041 | 0.868 ± 0.029 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -10.94 | +0.848 | -0.030 |
| <Y7> | -10.28 | +0.000 | -0.461 |
| <Y3> | +9.80 | +0.000 | +0.493 |
| <X5Z6> | +6.97 | +0.029 | +0.355 |
| <X2X3> | -6.56 | +0.486 | -0.136 |
| <Z4Y5> | +5.94 | +0.000 | +0.397 |
| <Z3X4> | -4.64 | -0.001 | -0.161 |
| <Z2Z3> | -4.35 | +0.165 | -0.190 |
| <X6Z7> | -4.31 | +0.003 | -0.203 |
| <X2Z3> | -4.02 | +0.009 | -0.336 |
| <Z2Y3> | +4.01 | +0.000 | +0.281 |
| <Y1> | +3.84 | +0.000 | +0.102 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

