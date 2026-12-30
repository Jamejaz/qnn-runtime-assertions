# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.944, "acc_original": 0.967}, "6": {"acc_reconstruction": 0.95, "acc_original": 0.967}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.967}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.766 | 0.926 | 0.976 | 0.997 | 0.999 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.604 | 0.825 | 0.959 | 0.992 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.866 | 0.955 | 0.991 | 0.997 | 0.999 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.498 | 0.538 | 0.727 | 0.930 | 0.993 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.546 | 0.676 | 0.854 | 0.984 | 0.997 | 0.997 |
| QAE++ full score [as designed: clean training set] | 0.515 | 0.548 | 0.643 | 0.718 | 0.725 | 0.911 |
| QAE++ fidelity only [as designed: clean training set] | 0.512 | 0.546 | 0.673 | 0.817 | 0.910 | 0.946 |
| QAE++ full score [poisoned training set] | 0.512 | 0.547 | 0.651 | 0.712 | 0.724 | 0.916 |
| QAE++ fidelity only [poisoned training set] | 0.512 | 0.543 | 0.667 | 0.805 | 0.897 | 0.936 |
| QAE++ full score [trusted set only] | 0.847 | 0.945 | 0.952 | 0.931 | 0.886 | 0.874 |
| QAE++ fidelity only [trusted set only] | 0.850 | 0.969 | 0.988 | 0.999 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.672 | 0.793 | 0.951 | 0.987 | 0.997 | 1.000 |
| QSentry-PCA (best d,K) | 0.386 | 0.830 | 0.950 | 0.992 | 0.999 | 1.000 |
| Spectral signature | 0.500 | 0.654 | 0.864 | 0.959 | 0.982 | 0.988 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.35 / 0.44 | 0.80 / 0.78 | 0.92 / 0.76 | 0.98 / 0.87 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.18 / 0.25 | 0.48 / 0.56 | 0.87 / 0.81 | 0.96 / 0.89 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.61 / 0.65 | 0.84 / 0.76 | 0.96 / 0.90 | 0.99 / 0.91 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.03 / 0.07 | 0.07 / 0.09 | 0.23 / 0.18 | 0.78 / 0.76 | 0.95 / 0.79 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.07 | 0.20 / 0.27 | 0.48 / 0.52 | 0.92 / 0.88 | 0.99 / 0.91 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.13 | 0.09 / 0.09 | 0.05 / 0.10 | 0.04 / 0.10 | 0.06 / 0.09 | 0.18 / 0.30 |
| QAE++ fidelity only [as designed: clean training set] | 0.07 / 0.08 | 0.11 / 0.03 | 0.20 / 0.27 | 0.38 / 0.37 | 0.58 / 0.63 | 0.63 / 0.67 |
| QAE++ full score [poisoned training set] | 0.08 / 0.14 | 0.09 / 0.12 | 0.05 / 0.13 | 0.07 / 0.11 | 0.08 / 0.14 | 0.24 / 0.32 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.09 | 0.11 / 0.03 | 0.19 / 0.27 | 0.35 / 0.38 | 0.57 / 0.60 | 0.60 / 0.65 |
| QAE++ full score [trusted set only] | 0.70 / 0.71 | 0.84 / 0.79 | 0.79 / 0.67 | 0.19 / 0.64 | 0.05 / 0.10 | 0.03 / 0.04 |
| QAE++ fidelity only [trusted set only] | 0.73 / 0.74 | 0.89 / 0.88 | 0.95 / 0.92 | 0.99 / 0.86 | 1.00 / 0.93 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.14 / 0.35 | 0.24 / 0.47 | 0.75 / 0.72 | 0.94 / 0.88 | 0.98 / 0.95 | 1.00 / 0.98 |
| QSentry-PCA (best d,K) | 0.01 / 0.18 | 0.31 / 0.45 | 0.75 / 0.71 | 0.96 / 0.91 | 0.99 / 0.94 | 1.00 / 0.86 |
| Spectral signature | 0.04 / 0.20 | 0.18 / 0.36 | 0.50 / 0.60 | 0.84 / 0.72 | 0.91 / 0.75 | 0.94 / 0.76 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.892 ± 0.140 | 0.868 ± 0.207 | 0.975 ± 0.045 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.615 ± 0.127 | 0.812 ± 0.092 | 0.966 ± 0.047 | 0.995 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.813 ± 0.225 | 0.930 ± 0.080 | 0.996 ± 0.009 | 0.998 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.585 ± 0.141 | 0.627 ± 0.240 | 0.826 ± 0.113 | 0.950 ± 0.033 | 0.996 ± 0.012 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.529 ± 0.135 | 0.601 ± 0.083 | 0.898 ± 0.094 | 0.992 ± 0.014 | 0.998 ± 0.003 | 1.000 ± 0.000 |
| QAE++ full score [as designed: clean training set] | 0.477 ± 0.071 | 0.606 ± 0.103 | 0.655 ± 0.120 | 0.693 ± 0.113 | 0.722 ± 0.088 | 0.981 ± 0.007 |
| QAE++ fidelity only [as designed: clean training set] | 0.509 ± 0.056 | 0.564 ± 0.104 | 0.708 ± 0.101 | 0.791 ± 0.182 | 0.919 ± 0.100 | 0.988 ± 0.009 |
| QAE++ full score [poisoned training set] | 0.479 ± 0.067 | 0.630 ± 0.180 | 0.622 ± 0.122 | 0.733 ± 0.159 | 0.718 ± 0.072 | 0.983 ± 0.008 |
| QAE++ fidelity only [poisoned training set] | 0.509 ± 0.056 | 0.563 ± 0.103 | 0.703 ± 0.101 | 0.783 ± 0.186 | 0.911 ± 0.115 | 0.983 ± 0.012 |
| QAE++ full score [trusted set only] | 0.780 ± 0.185 | 0.975 ± 0.015 | 0.928 ± 0.021 | 0.902 ± 0.017 | 0.920 ± 0.033 | 0.957 ± 0.009 |
| QAE++ fidelity only [trusted set only] | 0.773 ± 0.163 | 0.994 ± 0.008 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.764 ± 0.132 | 0.734 ± 0.147 | 0.921 ± 0.089 | 1.000 ± 0.000 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.715 ± 0.158 | 0.715 ± 0.146 | 0.922 ± 0.090 | 1.000 ± 0.000 | 0.999 ± 0.002 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 1.000.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | -20.33 | -0.000 | -0.016 |
| <Z4X5> | -15.07 | -0.000 | -0.013 |
| <X3Z4> | -14.58 | +0.000 | -0.015 |
| <Z2X3> | -13.80 | -0.000 | -0.018 |
| <X2Z3> | +11.90 | -0.000 | +0.037 |
| <Z5X6> | -7.84 | -0.000 | -0.013 |
| <Z0X1> | +6.43 | -0.000 | +0.022 |
| <Z3X4> | +6.01 | -0.000 | +0.005 |
| <Z1X2> | +5.51 | +0.000 | +0.033 |
| <Z6X7> | +5.48 | +0.000 | +0.025 |
| <Z3Z4> | +4.76 | +0.375 | +0.884 |
| <Z4Z5> | +4.71 | +0.374 | +0.882 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

