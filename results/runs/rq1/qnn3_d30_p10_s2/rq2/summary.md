# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.601, "acc_original": 0.964}, "6": {"acc_reconstruction": 0.726, "acc_original": 0.964}, "7": {"acc_reconstruction": 0.865, "acc_original": 0.964}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.608 | 0.800 | 0.955 | 0.998 | 1.000 | 0.996 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 | 0.708 | 0.845 | 0.939 | 0.950 | 0.952 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.672 | 0.922 | 0.998 | 1.000 | 1.000 | 0.993 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.526 | 0.641 | 0.868 | 0.986 | 0.995 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.613 | 0.818 | 0.964 | 0.989 | 0.992 | 0.989 |
| QAE++ full score [as designed: clean training set] | 0.838 | 0.864 | 0.908 | 0.961 | 0.974 | 0.979 |
| QAE++ fidelity only [as designed: clean training set] | 0.909 | 0.990 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.390 | 0.314 | 0.249 | 0.248 | 0.255 | 0.262 |
| QAE++ fidelity only [poisoned training set] | 0.400 | 0.363 | 0.351 | 0.356 | 0.356 | 0.356 |
| QAE++ full score [trusted set only] | 0.696 | 0.730 | 0.776 | 0.864 | 0.902 | 0.920 |
| QAE++ fidelity only [trusted set only] | 0.787 | 0.947 | 0.993 | 0.998 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.748 | 0.908 | 0.991 | 0.999 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) | 0.748 | 0.915 | 0.981 | 0.995 | 0.998 | 0.998 |
| Spectral signature | 0.577 | 0.688 | 0.787 | 0.828 | 0.841 | 0.844 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.18 | 0.32 / 0.55 | 0.78 / 0.81 | 0.99 / 0.94 | 1.00 / 0.90 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.21 / 0.45 | 0.45 / 0.59 | 0.70 / 0.80 | 0.72 / 0.82 | 0.74 / 0.82 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.16 / 0.22 | 0.64 / 0.74 | 1.00 / 0.93 | 1.00 / 0.97 | 1.00 / 0.93 | 0.98 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.10 | 0.14 / 0.26 | 0.46 / 0.64 | 0.93 / 0.90 | 0.99 / 0.92 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.12 / 0.22 | 0.40 / 0.58 | 0.82 / 0.85 | 0.94 / 0.87 | 0.97 / 0.89 | 0.96 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.22 / 0.36 | 0.20 / 0.29 | 0.32 / 0.56 | 0.57 / 0.61 | 0.79 / 0.92 | 0.90 / 0.91 |
| QAE++ fidelity only [as designed: clean training set] | 0.61 / 0.68 | 0.96 / 0.93 | 1.00 / 0.96 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.03 / 0.04 | 0.01 / 0.05 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.02 / 0.02 | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.01 | 0.00 / 0.00 | 0.00 / 0.01 |
| QAE++ full score [trusted set only] | 0.07 / 0.20 | 0.08 / 0.13 | 0.07 / 0.12 | 0.09 / 0.22 | 0.14 / 0.24 | 0.16 / 0.60 |
| QAE++ fidelity only [trusted set only] | 0.42 / 0.55 | 0.75 / 0.82 | 0.98 / 0.90 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.23 / 0.56 | 0.55 / 0.75 | 0.97 / 0.93 | 1.00 / 0.98 | 1.00 / 0.99 | 1.00 / 0.99 |
| QSentry-PCA (best d,K) | 0.22 / 0.57 | 0.61 / 0.74 | 0.90 / 0.89 | 0.98 / 0.94 | 0.99 / 0.95 | 0.99 / 0.95 |
| Spectral signature | 0.11 / 0.42 | 0.25 / 0.51 | 0.42 / 0.59 | 0.52 / 0.62 | 0.56 / 0.63 | 0.57 / 0.63 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.601 ± 0.042 | 0.794 ± 0.065 | 0.948 ± 0.041 | 0.999 ± 0.001 | 1.000 ± 0.000 | 0.997 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.545 ± 0.023 | 0.710 ± 0.061 | 0.829 ± 0.061 | 0.939 ± 0.038 | 0.955 ± 0.016 | 0.956 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.668 ± 0.051 | 0.907 ± 0.028 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.993 ± 0.003 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.511 ± 0.056 | 0.589 ± 0.062 | 0.861 ± 0.040 | 0.989 ± 0.004 | 0.997 ± 0.001 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.653 ± 0.056 | 0.814 ± 0.055 | 0.974 ± 0.013 | 0.993 ± 0.006 | 0.997 ± 0.003 | 0.995 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.804 ± 0.039 | 0.856 ± 0.010 | 0.917 ± 0.009 | 0.966 ± 0.005 | 0.980 ± 0.004 | 0.981 ± 0.004 |
| QAE++ fidelity only [as designed: clean training set] | 0.893 ± 0.041 | 0.987 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.376 ± 0.059 | 0.301 ± 0.064 | 0.250 ± 0.022 | 0.262 ± 0.024 | 0.279 ± 0.018 | 0.293 ± 0.017 |
| QAE++ fidelity only [poisoned training set] | 0.409 ± 0.028 | 0.370 ± 0.018 | 0.354 ± 0.018 | 0.371 ± 0.028 | 0.371 ± 0.021 | 0.371 ± 0.022 |
| QAE++ full score [trusted set only] | 0.687 ± 0.056 | 0.747 ± 0.021 | 0.766 ± 0.014 | 0.893 ± 0.009 | 0.931 ± 0.005 | 0.953 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.765 ± 0.034 | 0.936 ± 0.026 | 0.992 ± 0.006 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.708 ± 0.110 | 0.882 ± 0.054 | 0.949 ± 0.017 | 0.995 ± 0.007 | 0.993 ± 0.007 | 0.996 ± 0.008 |
| QSentry-PCA (best d,K) | 0.728 ± 0.037 | 0.883 ± 0.057 | 0.960 ± 0.016 | 0.998 ± 0.002 | 0.998 ± 0.003 | 0.999 ± 0.001 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.987.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +14.96 | +0.000 | +0.502 |
| <Y7> | +10.36 | +0.000 | +0.428 |
| <Z3X4> | -4.82 | -0.001 | -0.124 |
| <Y2> | +4.17 | +0.000 | +0.287 |
| <X4X5> | -3.73 | +0.390 | +0.042 |
| <X3> | -3.72 | +0.848 | +0.644 |
| <Y4Y5> | -3.60 | +0.388 | +0.058 |
| <Y2X3> | +3.28 | +0.000 | +0.214 |
| <Z3Y4> | -3.22 | +0.000 | -0.043 |
| <X2Y3> | +3.04 | +0.000 | +0.211 |
| <Y6Z7> | +2.98 | +0.000 | +0.071 |
| <Y1> | +2.84 | +0.000 | +0.193 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

