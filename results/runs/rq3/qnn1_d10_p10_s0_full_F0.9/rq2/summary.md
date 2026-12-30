# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.921, "acc_original": 0.978}, "6": {"acc_reconstruction": 0.798, "acc_original": 0.978}, "7": {"acc_reconstruction": 0.975, "acc_original": 0.978}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.559 | 0.665 | 0.834 | 0.959 | 0.993 | 0.992 |
| Shadow, input state, Z only + IF  [ablation] | 0.581 | 0.714 | 0.844 | 0.923 | 0.959 | 0.960 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.582 | 0.701 | 0.892 | 0.968 | 0.994 | 0.981 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.511 | 0.520 | 0.639 | 0.807 | 0.943 | 0.980 |
| Readout (Z, model output) + IF  [reference-set control] | 0.522 | 0.571 | 0.748 | 0.868 | 0.923 | 0.940 |
| QAE++ full score [as designed: clean training set] | 0.408 | 0.375 | 0.367 | 0.357 | 0.361 | 0.358 |
| QAE++ fidelity only [as designed: clean training set] | 0.392 | 0.336 | 0.306 | 0.310 | 0.314 | 0.317 |
| QAE++ full score [poisoned training set] | 0.405 | 0.377 | 0.357 | 0.348 | 0.336 | 0.321 |
| QAE++ fidelity only [poisoned training set] | 0.385 | 0.323 | 0.292 | 0.284 | 0.287 | 0.287 |
| QAE++ full score [trusted set only] | 0.587 | 0.631 | 0.698 | 0.788 | 0.823 | 0.832 |
| QAE++ fidelity only [trusted set only] | 0.609 | 0.707 | 0.772 | 0.808 | 0.823 | 0.827 |
| QSentry-ICA (best d,K) | 0.595 | 0.671 | 0.824 | 0.896 | 0.923 | 0.935 |
| QSentry-PCA (best d,K) | 0.600 | 0.693 | 0.819 | 0.890 | 0.915 | 0.927 |
| Spectral signature | 0.525 | 0.558 | 0.647 | 0.686 | 0.700 | 0.703 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.15 | 0.17 / 0.31 | 0.42 / 0.57 | 0.78 / 0.81 | 0.97 / 0.92 | 0.98 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.13 | 0.25 / 0.41 | 0.41 / 0.58 | 0.62 / 0.76 | 0.76 / 0.84 | 0.77 / 0.84 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.17 | 0.21 / 0.29 | 0.55 / 0.65 | 0.83 / 0.85 | 0.98 / 0.91 | 0.89 / 0.87 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.13 | 0.06 / 0.12 | 0.13 / 0.27 | 0.33 / 0.46 | 0.72 / 0.77 | 0.88 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.06 | 0.10 / 0.23 | 0.29 / 0.42 | 0.51 / 0.69 | 0.68 / 0.77 | 0.73 / 0.79 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.12 | 0.04 / 0.03 | 0.03 / 0.09 | 0.03 / 0.09 | 0.02 / 0.07 | 0.02 / 0.06 |
| QAE++ fidelity only [as designed: clean training set] | 0.01 / 0.01 | 0.00 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [poisoned training set] | 0.05 / 0.09 | 0.04 / 0.13 | 0.03 / 0.02 | 0.03 / 0.08 | 0.03 / 0.08 | 0.02 / 0.05 |
| QAE++ fidelity only [poisoned training set] | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [trusted set only] | 0.06 / 0.21 | 0.06 / 0.11 | 0.07 / 0.12 | 0.12 / 0.33 | 0.25 / 0.45 | 0.27 / 0.34 |
| QAE++ fidelity only [trusted set only] | 0.13 / 0.25 | 0.18 / 0.19 | 0.22 / 0.23 | 0.26 / 0.32 | 0.28 / 0.32 | 0.27 / 0.32 |
| QSentry-ICA (best d,K) | 0.11 / 0.44 | 0.14 / 0.50 | 0.46 / 0.64 | 0.63 / 0.72 | 0.71 / 0.78 | 0.75 / 0.80 |
| QSentry-PCA (best d,K) | 0.11 / 0.44 | 0.16 / 0.52 | 0.40 / 0.63 | 0.58 / 0.71 | 0.65 / 0.76 | 0.68 / 0.77 |
| Spectral signature | 0.07 / 0.37 | 0.10 / 0.40 | 0.22 / 0.48 | 0.33 / 0.50 | 0.39 / 0.50 | 0.40 / 0.50 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.602 ± 0.073 | 0.698 ± 0.032 | 0.858 ± 0.022 | 0.950 ± 0.011 | 0.995 ± 0.003 | 0.995 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.559 ± 0.086 | 0.734 ± 0.021 | 0.861 ± 0.038 | 0.953 ± 0.023 | 0.969 ± 0.010 | 0.969 ± 0.011 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.627 ± 0.088 | 0.753 ± 0.081 | 0.892 ± 0.030 | 0.970 ± 0.014 | 0.995 ± 0.003 | 0.987 ± 0.004 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.538 ± 0.069 | 0.495 ± 0.056 | 0.652 ± 0.084 | 0.802 ± 0.031 | 0.945 ± 0.012 | 0.979 ± 0.005 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 ± 0.030 | 0.584 ± 0.057 | 0.737 ± 0.061 | 0.861 ± 0.044 | 0.938 ± 0.026 | 0.950 ± 0.015 |
| QAE++ full score [as designed: clean training set] | 0.436 ± 0.034 | 0.372 ± 0.014 | 0.405 ± 0.111 | 0.364 ± 0.021 | 0.368 ± 0.063 | 0.375 ± 0.032 |
| QAE++ fidelity only [as designed: clean training set] | 0.402 ± 0.031 | 0.338 ± 0.038 | 0.322 ± 0.031 | 0.312 ± 0.046 | 0.322 ± 0.031 | 0.337 ± 0.034 |
| QAE++ full score [poisoned training set] | 0.400 ± 0.031 | 0.375 ± 0.068 | 0.359 ± 0.078 | 0.350 ± 0.039 | 0.343 ± 0.063 | 0.330 ± 0.043 |
| QAE++ fidelity only [poisoned training set] | 0.397 ± 0.037 | 0.325 ± 0.037 | 0.299 ± 0.032 | 0.293 ± 0.028 | 0.282 ± 0.046 | 0.292 ± 0.042 |
| QAE++ full score [trusted set only] | 0.593 ± 0.023 | 0.656 ± 0.032 | 0.737 ± 0.045 | 0.763 ± 0.026 | 0.842 ± 0.009 | 0.843 ± 0.011 |
| QAE++ fidelity only [trusted set only] | 0.624 ± 0.037 | 0.694 ± 0.052 | 0.799 ± 0.020 | 0.813 ± 0.024 | 0.840 ± 0.016 | 0.837 ± 0.025 |
| QSentry-ICA (best d,K) | 0.606 ± 0.084 | 0.707 ± 0.075 | 0.794 ± 0.026 | 0.826 ± 0.087 | 0.895 ± 0.036 | 0.877 ± 0.052 |
| QSentry-PCA (best d,K) | 0.616 ± 0.086 | 0.748 ± 0.075 | 0.785 ± 0.045 | 0.871 ± 0.034 | 0.897 ± 0.039 | 0.893 ± 0.023 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4Y5> | +7.98 | +0.000 | +0.102 |
| <Y4Z5> | +5.41 | +0.000 | +0.096 |
| <Y4> | +5.01 | +0.000 | +0.062 |
| <X3Y4> | +4.65 | +0.000 | +0.061 |
| <Y7> | +3.97 | +0.000 | +0.043 |
| <X0Y1> | -3.94 | +0.000 | -0.060 |
| <X6Y7> | +3.69 | +0.000 | +0.047 |
| <Z3> | -3.65 | +0.012 | -0.224 |
| <Y5X6> | +3.41 | +0.000 | +0.043 |
| <Y6X7> | -3.05 | +0.000 | -0.042 |
| <Z3X4> | -2.82 | -0.001 | -0.067 |
| <Z3Y4> | -2.70 | +0.000 | -0.026 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

