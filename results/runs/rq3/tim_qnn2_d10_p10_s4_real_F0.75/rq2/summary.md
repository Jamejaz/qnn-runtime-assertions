# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.855, "acc_original": 1.0}, "6": {"acc_reconstruction": 0.982, "acc_original": 1.0}, "7": {"acc_reconstruction": 0.988, "acc_original": 1.0}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.793 | 0.967 | 0.994 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.593 | 0.824 | 0.983 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.905 | 0.982 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.491 | 0.505 | 0.699 | 0.924 | 0.999 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.562 | 0.591 | 0.814 | 0.979 | 0.994 | 0.994 |
| QAE++ full score [as designed: clean training set] | 0.816 | 0.915 | 0.902 | 0.933 | 0.976 | 0.997 |
| QAE++ fidelity only [as designed: clean training set] | 0.838 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.826 | 0.914 | 0.890 | 0.934 | 0.964 | 0.978 |
| QAE++ fidelity only [poisoned training set] | 0.842 | 0.991 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.916 | 0.946 | 0.917 | 0.957 | 0.988 | 1.000 |
| QAE++ fidelity only [trusted set only] | 0.932 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.634 | 0.743 | 0.946 | 0.995 | 0.994 | 1.000 |
| QSentry-PCA (best d,K) | 0.607 | 0.629 | 0.922 | 0.993 | 0.995 | 0.992 |
| Spectral signature | 0.499 | 0.556 | 0.822 | 0.950 | 0.989 | 1.000 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.36 / 0.47 | 0.87 / 0.82 | 0.98 / 0.78 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.19 | 0.43 / 0.53 | 0.92 / 0.83 | 1.00 / 0.91 | 1.00 / 0.88 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.68 / 0.71 | 0.92 / 0.80 | 1.00 / 0.92 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.07 / 0.12 | 0.20 / 0.29 | 0.68 / 0.69 | 0.99 / 0.86 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.09 / 0.12 | 0.12 / 0.22 | 0.37 / 0.51 | 0.91 / 0.84 | 0.99 / 0.87 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.37 / 0.69 | 0.09 / 0.14 | 0.11 / 0.10 | 0.28 / 0.36 | 1.00 / 0.77 | 1.00 / 0.88 |
| QAE++ fidelity only [as designed: clean training set] | 0.70 / 0.76 | 0.97 / 0.96 | 1.00 / 0.90 | 1.00 / 0.93 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.50 / 0.46 | 0.09 / 0.22 | 0.09 / 0.10 | 0.18 / 0.26 | 1.00 / 0.30 | 1.00 / 0.88 |
| QAE++ fidelity only [poisoned training set] | 0.71 / 0.77 | 0.97 / 0.96 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.70 / 0.74 | 0.44 / 0.70 | 0.12 / 0.14 | 0.69 / 0.22 | 1.00 / 0.93 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.88 / 0.84 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.86 | 1.00 / 0.93 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.09 / 0.32 | 0.29 / 0.44 | 0.75 / 0.72 | 0.98 / 0.94 | 0.98 / 0.99 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.08 / 0.32 | 0.09 / 0.33 | 0.65 / 0.65 | 0.98 / 0.93 | 0.98 / 0.98 | 0.97 / 0.96 |
| Spectral signature | 0.06 / 0.20 | 0.11 / 0.25 | 0.42 / 0.52 | 0.80 / 0.71 | 0.94 / 0.78 | 1.00 / 0.80 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.886 ± 0.070 | 0.987 ± 0.011 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.651 ± 0.136 | 0.898 ± 0.051 | 0.984 ± 0.021 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.879 ± 0.135 | 0.995 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.543 ± 0.230 | 0.584 ± 0.101 | 0.705 ± 0.080 | 0.927 ± 0.068 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.602 ± 0.146 | 0.493 ± 0.054 | 0.793 ± 0.175 | 0.990 ± 0.014 | 0.996 ± 0.003 | 0.983 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.762 ± 0.071 | 0.840 ± 0.123 | 0.880 ± 0.025 | 0.926 ± 0.011 | 0.978 ± 0.011 | 0.997 ± 0.004 |
| QAE++ fidelity only [as designed: clean training set] | 0.792 ± 0.089 | 0.936 ± 0.115 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.736 ± 0.165 | 0.928 ± 0.078 | 0.904 ± 0.007 | 0.928 ± 0.004 | 0.954 ± 0.006 | 0.981 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.772 ± 0.137 | 0.976 ± 0.055 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.868 ± 0.070 | 0.938 ± 0.013 | 0.908 ± 0.029 | 0.934 ± 0.009 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.892 ± 0.088 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.705 ± 0.106 | 0.717 ± 0.139 | 0.856 ± 0.077 | 0.952 ± 0.038 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.583 ± 0.119 | 0.711 ± 0.134 | 0.790 ± 0.227 | 0.944 ± 0.055 | 1.000 ± 0.000 | 0.999 ± 0.003 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | -176.52 | -0.000 | -0.162 |
| <Z2X3> | -79.69 | -0.000 | -0.523 |
| <X2Z3> | +74.25 | -0.000 | +0.526 |
| <X3Z4> | -13.83 | +0.000 | -0.491 |
| <Z7X0> | +10.58 | +0.000 | +0.282 |
| <Z5X6> | -10.13 | -0.000 | -0.207 |
| <Z3X4> | +9.38 | -0.000 | +0.217 |
| <Z6X7> | +9.10 | +0.000 | +0.164 |
| <Z1X2> | +6.40 | +0.000 | +0.447 |
| <X2X3> | -5.71 | +0.846 | -0.003 |
| <X3X4> | -5.45 | +0.843 | +0.117 |
| <X4Z5> | +5.23 | +0.000 | +0.145 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

