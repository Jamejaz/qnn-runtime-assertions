# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.84, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.953, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.985, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.580 | 0.757 | 0.921 | 0.980 | 0.996 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.549 | 0.694 | 0.848 | 0.940 | 0.968 | 0.983 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.617 | 0.788 | 0.932 | 0.988 | 0.992 | 0.994 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.507 | 0.542 | 0.676 | 0.832 | 0.947 | 0.986 |
| Readout (Z, model output) + IF  [reference-set control] | 0.512 | 0.571 | 0.660 | 0.781 | 0.838 | 0.856 |
| QAE++ full score [as designed: clean training set] | 0.683 | 0.756 | 0.800 | 0.898 | 0.934 | 0.947 |
| QAE++ fidelity only [as designed: clean training set] | 0.736 | 0.889 | 0.964 | 0.984 | 0.989 | 0.990 |
| QAE++ full score [poisoned training set] | 0.518 | 0.536 | 0.549 | 0.578 | 0.588 | 0.588 |
| QAE++ fidelity only [poisoned training set] | 0.537 | 0.564 | 0.570 | 0.575 | 0.575 | 0.576 |
| QAE++ full score [trusted set only] | 0.715 | 0.778 | 0.844 | 0.933 | 0.958 | 0.967 |
| QAE++ fidelity only [trusted set only] | 0.765 | 0.915 | 0.979 | 0.992 | 0.994 | 0.995 |
| QSentry-ICA (best d,K) | 0.584 | 0.621 | 0.780 | 0.861 | 0.892 | 0.931 |
| QSentry-PCA (best d,K) | 0.454 | 0.604 | 0.599 | 0.647 | 0.654 | 0.668 |
| Spectral signature | 0.510 | 0.518 | 0.514 | 0.533 | 0.540 | 0.547 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.17 | 0.25 / 0.42 | 0.64 / 0.73 | 0.90 / 0.88 | 0.99 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.06 / 0.07 | 0.19 / 0.39 | 0.39 / 0.54 | 0.67 / 0.78 | 0.80 / 0.85 | 0.90 / 0.88 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.13 / 0.12 | 0.30 / 0.38 | 0.66 / 0.77 | 0.94 / 0.91 | 0.97 / 0.91 | 0.98 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.10 | 0.06 / 0.13 | 0.15 / 0.27 | 0.37 / 0.60 | 0.69 / 0.81 | 0.93 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.14 | 0.09 / 0.20 | 0.16 / 0.23 | 0.26 / 0.38 | 0.33 / 0.54 | 0.34 / 0.55 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.14 | 0.09 / 0.17 | 0.10 / 0.20 | 0.17 / 0.56 | 0.28 / 0.84 | 0.48 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.28 / 0.44 | 0.54 / 0.63 | 0.80 / 0.84 | 0.93 / 0.90 | 0.96 / 0.90 | 0.97 / 0.89 |
| QAE++ full score [poisoned training set] | 0.05 / 0.13 | 0.04 / 0.04 | 0.05 / 0.07 | 0.04 / 0.05 | 0.04 / 0.07 | 0.03 / 0.08 |
| QAE++ fidelity only [poisoned training set] | 0.04 / 0.03 | 0.02 / 0.03 | 0.01 / 0.04 | 0.01 / 0.01 | 0.01 / 0.01 | 0.00 / 0.01 |
| QAE++ full score [trusted set only] | 0.08 / 0.14 | 0.08 / 0.13 | 0.13 / 0.28 | 0.28 / 0.45 | 0.67 / 0.88 | 0.92 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.32 / 0.49 | 0.62 / 0.69 | 0.88 / 0.88 | 0.98 / 0.86 | 0.99 / 0.89 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.08 / 0.44 | 0.12 / 0.42 | 0.20 / 0.60 | 0.27 / 0.69 | 0.31 / 0.74 | 0.71 / 0.79 |
| QSentry-PCA (best d,K) | 0.04 / 0.33 | 0.09 / 0.42 | 0.12 / 0.41 | 0.17 / 0.45 | 0.18 / 0.46 | 0.18 / 0.46 |
| Spectral signature | 0.05 / 0.37 | 0.04 / 0.37 | 0.05 / 0.36 | 0.04 / 0.38 | 0.03 / 0.40 | 0.03 / 0.40 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.582 ± 0.095 | 0.761 ± 0.046 | 0.917 ± 0.033 | 0.978 ± 0.022 | 0.996 ± 0.003 | 1.000 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.538 ± 0.032 | 0.694 ± 0.095 | 0.865 ± 0.005 | 0.945 ± 0.021 | 0.964 ± 0.017 | 0.982 ± 0.010 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.599 ± 0.026 | 0.807 ± 0.060 | 0.929 ± 0.026 | 0.991 ± 0.006 | 0.994 ± 0.003 | 0.995 ± 0.002 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.544 ± 0.088 | 0.484 ± 0.099 | 0.702 ± 0.040 | 0.841 ± 0.067 | 0.960 ± 0.023 | 0.988 ± 0.004 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 ± 0.053 | 0.581 ± 0.092 | 0.666 ± 0.052 | 0.781 ± 0.058 | 0.854 ± 0.043 | 0.874 ± 0.057 |
| QAE++ full score [as designed: clean training set] | 0.690 ± 0.014 | 0.737 ± 0.020 | 0.801 ± 0.012 | 0.912 ± 0.004 | 0.952 ± 0.006 | 0.967 ± 0.003 |
| QAE++ fidelity only [as designed: clean training set] | 0.732 ± 0.052 | 0.876 ± 0.028 | 0.977 ± 0.009 | 0.989 ± 0.007 | 0.994 ± 0.003 | 0.995 ± 0.002 |
| QAE++ full score [poisoned training set] | 0.516 ± 0.056 | 0.502 ± 0.058 | 0.566 ± 0.051 | 0.567 ± 0.017 | 0.591 ± 0.025 | 0.590 ± 0.023 |
| QAE++ fidelity only [poisoned training set] | 0.534 ± 0.035 | 0.548 ± 0.050 | 0.575 ± 0.040 | 0.577 ± 0.042 | 0.583 ± 0.036 | 0.581 ± 0.038 |
| QAE++ full score [trusted set only] | 0.714 ± 0.039 | 0.768 ± 0.047 | 0.868 ± 0.013 | 0.944 ± 0.004 | 0.972 ± 0.003 | 0.980 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.754 ± 0.040 | 0.903 ± 0.031 | 0.986 ± 0.008 | 0.995 ± 0.002 | 0.997 ± 0.001 | 0.997 ± 0.000 |
| QSentry-ICA (best d,K) | 0.566 ± 0.043 | 0.660 ± 0.069 | 0.694 ± 0.073 | 0.719 ± 0.088 | 0.766 ± 0.103 | 0.806 ± 0.079 |
| QSentry-PCA (best d,K) | 0.570 ± 0.028 | 0.616 ± 0.140 | 0.623 ± 0.075 | 0.706 ± 0.053 | 0.723 ± 0.084 | 0.760 ± 0.082 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4X5> | -5.76 | -0.031 | -0.435 |
| <X7> | -5.45 | +0.818 | +0.340 |
| <Z3X4> | -3.78 | -0.001 | -0.079 |
| <Z5Z6> | +2.43 | -0.216 | +0.299 |
| <X7X0> | -2.42 | +0.323 | -0.029 |
| <X1Z2> | -2.36 | +0.051 | -0.167 |
| <X3> | -2.31 | +0.848 | +0.699 |
| <Z7X0> | +2.06 | +0.001 | +0.222 |
| <X3X4> | -1.92 | +0.222 | -0.014 |
| <X4> | -1.79 | +0.224 | +0.000 |
| <X4X5> | -1.78 | +0.390 | +0.157 |
| <X0> | -1.77 | +0.329 | +0.070 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

