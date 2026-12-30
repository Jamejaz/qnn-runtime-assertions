# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.906, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.942, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.741 | 0.945 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.566 | 0.688 | 0.885 | 0.971 | 0.976 | 0.991 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.767 | 0.980 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.504 | 0.545 | 0.685 | 0.921 | 0.986 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.523 | 0.574 | 0.661 | 0.787 | 0.862 | 0.886 |
| QAE++ full score [as designed: clean training set] | 0.867 | 0.884 | 0.929 | 0.970 | 0.985 | 0.987 |
| QAE++ fidelity only [as designed: clean training set] | 0.928 | 0.997 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.810 | 0.861 | 0.914 | 0.966 | 0.981 | 0.983 |
| QAE++ fidelity only [poisoned training set] | 0.874 | 0.988 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.855 | 0.873 | 0.895 | 0.952 | 0.969 | 0.973 |
| QAE++ fidelity only [trusted set only] | 0.920 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.536 | 0.711 | 0.852 | 0.930 | 0.962 | 0.964 |
| QSentry-PCA (best d,K) | 0.606 | 0.718 | 0.848 | 0.936 | 0.965 | 0.970 |
| Spectral signature | 0.486 | 0.537 | 0.557 | 0.573 | 0.602 | 0.607 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.23 / 0.34 | 0.74 / 0.80 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.22 / 0.39 | 0.53 / 0.70 | 0.84 / 0.86 | 0.87 / 0.88 | 0.96 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.27 / 0.45 | 0.90 / 0.89 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.06 / 0.15 | 0.18 / 0.15 | 0.63 / 0.75 | 0.94 / 0.87 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.15 | 0.09 / 0.16 | 0.15 / 0.28 | 0.31 / 0.48 | 0.47 / 0.66 | 0.55 / 0.70 |
| QAE++ full score [as designed: clean training set] | 0.20 / 0.23 | 0.16 / 0.36 | 0.24 / 0.44 | 1.00 / 0.91 | 1.00 / 0.85 | 1.00 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.77 / 0.81 | 0.99 / 0.92 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.12 / 0.24 | 0.11 / 0.16 | 0.17 / 0.48 | 0.99 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.57 / 0.53 | 0.95 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [trusted set only] | 0.17 / 0.54 | 0.14 / 0.22 | 0.20 / 0.30 | 0.38 / 0.91 | 0.97 / 0.91 | 1.00 / 0.93 |
| QAE++ fidelity only [trusted set only] | 0.66 / 0.72 | 0.98 / 0.95 | 1.00 / 0.94 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.95 |
| QSentry-ICA (best d,K) | 0.07 / 0.40 | 0.18 / 0.54 | 0.49 / 0.68 | 0.77 / 0.81 | 0.87 / 0.86 | 0.88 / 0.88 |
| QSentry-PCA (best d,K) | 0.10 / 0.41 | 0.19 / 0.54 | 0.47 / 0.67 | 0.73 / 0.79 | 0.85 / 0.85 | 0.87 / 0.87 |
| Spectral signature | 0.03 / 0.35 | 0.07 / 0.39 | 0.07 / 0.40 | 0.07 / 0.42 | 0.08 / 0.44 | 0.08 / 0.44 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.740 ± 0.043 | 0.943 ± 0.034 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 ± 0.037 | 0.673 ± 0.058 | 0.882 ± 0.029 | 0.972 ± 0.008 | 0.975 ± 0.006 | 0.991 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.784 ± 0.049 | 0.985 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.490 ± 0.046 | 0.539 ± 0.047 | 0.670 ± 0.077 | 0.925 ± 0.015 | 0.991 ± 0.006 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.541 ± 0.047 | 0.588 ± 0.054 | 0.672 ± 0.070 | 0.801 ± 0.047 | 0.897 ± 0.023 | 0.923 ± 0.019 |
| QAE++ full score [as designed: clean training set] | 0.847 ± 0.049 | 0.908 ± 0.008 | 0.929 ± 0.010 | 0.976 ± 0.002 | 0.991 ± 0.001 | 0.990 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.909 ± 0.047 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.788 ± 0.057 | 0.871 ± 0.011 | 0.937 ± 0.003 | 0.976 ± 0.002 | 0.988 ± 0.001 | 0.989 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.871 ± 0.046 | 0.985 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.843 ± 0.031 | 0.907 ± 0.012 | 0.897 ± 0.009 | 0.968 ± 0.004 | 0.981 ± 0.003 | 0.989 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.911 ± 0.033 | 0.995 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.600 ± 0.043 | 0.625 ± 0.031 | 0.718 ± 0.015 | 0.774 ± 0.033 | 0.808 ± 0.039 | 0.834 ± 0.077 |
| QSentry-PCA (best d,K) | 0.583 ± 0.029 | 0.608 ± 0.033 | 0.726 ± 0.016 | 0.789 ± 0.016 | 0.781 ± 0.028 | 0.834 ± 0.046 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.993.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | -12.41 | +0.000 | -0.488 |
| <X3> | -11.19 | +0.848 | +0.343 |
| <Z3Y4> | +10.29 | +0.000 | +0.372 |
| <X7> | -7.68 | +0.818 | +0.264 |
| <X6X7> | -5.67 | +0.494 | -0.023 |
| <X2X3> | -5.07 | +0.486 | +0.068 |
| <Y2X3> | +5.03 | +0.000 | +0.201 |
| <X2Y3> | -4.77 | +0.000 | -0.209 |
| <Y2Y3> | -4.67 | +0.131 | -0.178 |
| <X4X5> | -4.58 | +0.390 | -0.079 |
| <Z0Y1> | +4.36 | +0.000 | +0.077 |
| <Y2> | +4.35 | +0.000 | +0.350 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

