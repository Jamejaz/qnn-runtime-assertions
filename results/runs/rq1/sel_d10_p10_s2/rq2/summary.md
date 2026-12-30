# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.47, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.863, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.927, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.795 | 0.962 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.610 | 0.833 | 0.969 | 0.993 | 0.994 | 0.993 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.838 | 0.993 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 | 0.564 | 0.670 | 0.923 | 0.994 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.505 | 0.559 | 0.686 | 0.799 | 0.879 | 0.893 |
| QAE++ full score [as designed: clean training set] | 0.875 | 0.889 | 0.897 | 0.938 | 0.964 | 0.969 |
| QAE++ fidelity only [as designed: clean training set] | 0.933 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.615 | 0.624 | 0.629 | 0.639 | 0.668 | 0.680 |
| QAE++ fidelity only [poisoned training set] | 0.644 | 0.716 | 0.743 | 0.745 | 0.747 | 0.748 |
| QAE++ full score [trusted set only] | 0.869 | 0.874 | 0.903 | 0.946 | 0.967 | 0.973 |
| QAE++ fidelity only [trusted set only] | 0.940 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.542 | 0.713 | 0.848 | 0.920 | 0.952 | 0.957 |
| QSentry-PCA (best d,K) | 0.499 | 0.653 | 0.829 | 0.929 | 0.946 | 0.955 |
| Spectral signature | 0.487 | 0.515 | 0.587 | 0.675 | 0.704 | 0.716 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.32 / 0.45 | 0.80 / 0.84 | 1.00 / 0.87 | 1.00 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.11 / 0.15 | 0.40 / 0.62 | 0.82 / 0.85 | 0.98 / 0.89 | 0.98 / 0.88 | 0.98 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.44 / 0.53 | 0.97 / 0.92 | 1.00 / 0.93 | 1.00 / 0.97 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.08 | 0.08 / 0.13 | 0.16 / 0.34 | 0.62 / 0.72 | 0.98 / 0.93 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.11 | 0.07 / 0.16 | 0.20 / 0.34 | 0.28 / 0.42 | 0.44 / 0.60 | 0.44 / 0.57 |
| QAE++ full score [as designed: clean training set] | 0.23 / 0.47 | 0.17 / 0.29 | 0.29 / 0.51 | 0.44 / 0.67 | 0.63 / 0.88 | 0.69 / 0.87 |
| QAE++ fidelity only [as designed: clean training set] | 0.69 / 0.75 | 0.98 / 0.94 | 1.00 / 0.96 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.06 / 0.21 | 0.06 / 0.11 | 0.06 / 0.06 | 0.04 / 0.11 | 0.04 / 0.13 | 0.03 / 0.14 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.14 | 0.15 / 0.21 | 0.18 / 0.33 | 0.18 / 0.28 | 0.19 / 0.31 | 0.19 / 0.33 |
| QAE++ full score [trusted set only] | 0.23 / 0.37 | 0.13 / 0.34 | 0.18 / 0.50 | 0.21 / 0.89 | 1.00 / 0.90 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.80 / 0.83 | 0.99 / 0.92 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.06 / 0.40 | 0.18 / 0.53 | 0.45 / 0.67 | 0.72 / 0.78 | 0.81 / 0.84 | 0.83 / 0.85 |
| QSentry-PCA (best d,K) | 0.05 / 0.37 | 0.12 / 0.45 | 0.32 / 0.63 | 0.73 / 0.80 | 0.81 / 0.83 | 0.82 / 0.85 |
| Spectral signature | 0.04 / 0.35 | 0.06 / 0.37 | 0.11 / 0.43 | 0.19 / 0.50 | 0.23 / 0.53 | 0.23 / 0.54 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.799 ± 0.042 | 0.973 ± 0.012 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.605 ± 0.071 | 0.852 ± 0.034 | 0.968 ± 0.007 | 0.995 ± 0.002 | 0.995 ± 0.002 | 0.995 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.874 ± 0.041 | 0.994 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.475 ± 0.097 | 0.581 ± 0.107 | 0.648 ± 0.058 | 0.901 ± 0.024 | 0.995 ± 0.004 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.525 ± 0.066 | 0.574 ± 0.069 | 0.688 ± 0.057 | 0.788 ± 0.047 | 0.873 ± 0.041 | 0.904 ± 0.039 |
| QAE++ full score [as designed: clean training set] | 0.853 ± 0.033 | 0.888 ± 0.016 | 0.898 ± 0.012 | 0.940 ± 0.012 | 0.964 ± 0.004 | 0.980 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.911 ± 0.034 | 0.995 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.638 ± 0.038 | 0.611 ± 0.023 | 0.641 ± 0.047 | 0.637 ± 0.029 | 0.679 ± 0.012 | 0.699 ± 0.014 |
| QAE++ fidelity only [poisoned training set] | 0.633 ± 0.035 | 0.713 ± 0.028 | 0.742 ± 0.033 | 0.749 ± 0.016 | 0.753 ± 0.022 | 0.753 ± 0.019 |
| QAE++ full score [trusted set only] | 0.848 ± 0.039 | 0.879 ± 0.013 | 0.897 ± 0.011 | 0.943 ± 0.005 | 0.966 ± 0.002 | 0.976 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.926 ± 0.031 | 0.998 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.567 ± 0.040 | 0.622 ± 0.046 | 0.721 ± 0.109 | 0.812 ± 0.106 | 0.798 ± 0.017 | 0.825 ± 0.058 |
| QSentry-PCA (best d,K) | 0.572 ± 0.075 | 0.599 ± 0.036 | 0.682 ± 0.054 | 0.432 ± 0.161 | 0.672 ± 0.027 | 0.696 ± 0.072 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | -12.67 | +0.000 | -0.386 |
| <X7> | -10.57 | +0.818 | -0.053 |
| <Z3Y4> | -9.51 | +0.000 | -0.292 |
| <Z3X4> | -8.55 | -0.001 | -0.316 |
| <X3> | -7.98 | +0.848 | +0.317 |
| <Z3> | -6.59 | +0.012 | -0.390 |
| <X6X7> | -5.15 | +0.494 | +0.063 |
| <Y6Z7> | -3.90 | +0.000 | -0.261 |
| <Y7> | -3.88 | +0.000 | -0.284 |
| <Y2X3> | +3.75 | +0.000 | +0.166 |
| <X6> | -3.66 | +0.444 | +0.034 |
| <Y1X2> | -3.63 | +0.000 | -0.217 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

