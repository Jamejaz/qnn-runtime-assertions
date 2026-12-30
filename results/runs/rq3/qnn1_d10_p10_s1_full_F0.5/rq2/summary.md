# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.934, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.944, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.988, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.586 | 0.753 | 0.938 | 0.995 | 1.000 | 0.997 |
| Shadow, input state, Z only + IF  [ablation] | 0.575 | 0.718 | 0.860 | 0.934 | 0.963 | 0.968 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.641 | 0.827 | 0.976 | 0.997 | 1.000 | 0.997 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.516 | 0.535 | 0.624 | 0.839 | 0.960 | 0.988 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 | 0.562 | 0.683 | 0.795 | 0.848 | 0.856 |
| QAE++ full score [as designed: clean training set] | 0.728 | 0.796 | 0.859 | 0.930 | 0.954 | 0.963 |
| QAE++ fidelity only [as designed: clean training set] | 0.783 | 0.926 | 0.980 | 0.990 | 0.992 | 0.993 |
| QAE++ full score [poisoned training set] | 0.701 | 0.768 | 0.833 | 0.907 | 0.938 | 0.946 |
| QAE++ fidelity only [poisoned training set] | 0.749 | 0.900 | 0.968 | 0.981 | 0.983 | 0.984 |
| QAE++ full score [trusted set only] | 0.772 | 0.839 | 0.892 | 0.944 | 0.967 | 0.970 |
| QAE++ fidelity only [trusted set only] | 0.826 | 0.959 | 0.992 | 0.996 | 0.997 | 0.997 |
| QSentry-ICA (best d,K) | 0.558 | 0.663 | 0.769 | 0.825 | 0.859 | 0.867 |
| QSentry-PCA (best d,K) | 0.509 | 0.633 | 0.754 | 0.824 | 0.849 | 0.858 |
| Spectral signature | 0.485 | 0.547 | 0.618 | 0.660 | 0.675 | 0.672 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.09 / 0.15 | 0.28 / 0.43 | 0.70 / 0.79 | 0.98 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.26 / 0.44 | 0.47 / 0.65 | 0.67 / 0.79 | 0.83 / 0.85 | 0.84 / 0.84 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.14 / 0.27 | 0.41 / 0.55 | 0.85 / 0.87 | 0.99 / 0.92 | 1.00 / 0.93 | 0.99 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.06 | 0.06 / 0.07 | 0.12 / 0.29 | 0.38 / 0.56 | 0.78 / 0.84 | 0.94 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.22 | 0.09 / 0.18 | 0.19 / 0.31 | 0.38 / 0.58 | 0.47 / 0.62 | 0.48 / 0.65 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.09 | 0.08 / 0.12 | 0.13 / 0.22 | 0.26 / 0.72 | 0.68 / 0.86 | 0.78 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.43 / 0.55 | 0.69 / 0.79 | 0.90 / 0.87 | 0.95 / 0.88 | 0.96 / 0.88 | 0.96 / 0.88 |
| QAE++ full score [poisoned training set] | 0.07 / 0.24 | 0.07 / 0.11 | 0.10 / 0.19 | 0.16 / 0.29 | 0.27 / 0.63 | 0.43 / 0.80 |
| QAE++ fidelity only [poisoned training set] | 0.28 / 0.31 | 0.55 / 0.55 | 0.80 / 0.76 | 0.92 / 0.91 | 0.95 / 0.92 | 0.96 / 0.92 |
| QAE++ full score [trusted set only] | 0.10 / 0.24 | 0.11 / 0.25 | 0.17 / 0.26 | 0.35 / 0.64 | 0.86 / 0.90 | 0.95 / 0.92 |
| QAE++ fidelity only [trusted set only] | 0.43 / 0.48 | 0.78 / 0.78 | 0.98 / 0.93 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.95 |
| QSentry-ICA (best d,K) | 0.06 / 0.41 | 0.18 / 0.47 | 0.34 / 0.57 | 0.25 / 0.65 | 0.33 / 0.69 | 0.30 / 0.70 |
| QSentry-PCA (best d,K) | 0.05 / 0.38 | 0.09 / 0.47 | 0.20 / 0.58 | 0.31 / 0.65 | 0.30 / 0.68 | 0.30 / 0.68 |
| Spectral signature | 0.04 / 0.33 | 0.09 / 0.39 | 0.20 / 0.44 | 0.31 / 0.47 | 0.35 / 0.48 | 0.37 / 0.48 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.589 ± 0.083 | 0.737 ± 0.059 | 0.921 ± 0.026 | 0.994 ± 0.001 | 1.000 ± 0.000 | 0.997 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.571 ± 0.049 | 0.699 ± 0.062 | 0.868 ± 0.032 | 0.943 ± 0.011 | 0.957 ± 0.020 | 0.966 ± 0.012 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.667 ± 0.037 | 0.826 ± 0.039 | 0.975 ± 0.011 | 0.996 ± 0.003 | 1.000 ± 0.000 | 0.997 ± 0.002 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.564 ± 0.117 | 0.561 ± 0.084 | 0.642 ± 0.042 | 0.849 ± 0.040 | 0.964 ± 0.018 | 0.992 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 ± 0.058 | 0.574 ± 0.048 | 0.689 ± 0.043 | 0.795 ± 0.056 | 0.856 ± 0.020 | 0.866 ± 0.014 |
| QAE++ full score [as designed: clean training set] | 0.722 ± 0.029 | 0.780 ± 0.029 | 0.859 ± 0.018 | 0.937 ± 0.006 | 0.967 ± 0.002 | 0.977 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.776 ± 0.034 | 0.917 ± 0.036 | 0.982 ± 0.010 | 0.991 ± 0.003 | 0.995 ± 0.002 | 0.995 ± 0.002 |
| QAE++ full score [poisoned training set] | 0.718 ± 0.010 | 0.754 ± 0.034 | 0.851 ± 0.013 | 0.912 ± 0.012 | 0.956 ± 0.005 | 0.961 ± 0.004 |
| QAE++ fidelity only [poisoned training set] | 0.736 ± 0.048 | 0.888 ± 0.033 | 0.963 ± 0.012 | 0.973 ± 0.005 | 0.981 ± 0.003 | 0.982 ± 0.003 |
| QAE++ full score [trusted set only] | 0.788 ± 0.047 | 0.838 ± 0.013 | 0.903 ± 0.010 | 0.940 ± 0.007 | 0.983 ± 0.002 | 0.989 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.810 ± 0.041 | 0.956 ± 0.021 | 0.992 ± 0.002 | 0.997 ± 0.001 | 0.998 ± 0.001 | 0.998 ± 0.001 |
| QSentry-ICA (best d,K) | 0.597 ± 0.084 | 0.586 ± 0.029 | 0.716 ± 0.061 | 0.841 ± 0.058 | 0.844 ± 0.061 | 0.860 ± 0.046 |
| QSentry-PCA (best d,K) | 0.547 ± 0.041 | 0.570 ± 0.048 | 0.666 ± 0.074 | 0.716 ± 0.084 | 0.767 ± 0.055 | 0.702 ± 0.036 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.991.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y4Z5> | +7.45 | +0.000 | +0.150 |
| <Z3X4> | +5.92 | -0.001 | +0.211 |
| <Y7> | -5.46 | +0.000 | -0.371 |
| <Y2X3> | -4.46 | +0.000 | -0.112 |
| <X5Z6> | -4.12 | +0.029 | -0.168 |
| <X7> | -3.88 | +0.818 | +0.487 |
| <Y2> | -2.96 | +0.000 | -0.078 |
| <Y1Z2> | +2.88 | +0.000 | +0.146 |
| <Y1> | -2.80 | +0.000 | -0.164 |
| <X3> | -2.68 | +0.848 | +0.591 |
| <X6Y7> | -2.60 | +0.000 | -0.250 |
| <X1Z2> | -2.58 | +0.051 | -0.152 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

