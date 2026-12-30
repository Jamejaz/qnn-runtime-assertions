# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.925, "acc_original": 0.979}, "6": {"acc_reconstruction": 0.849, "acc_original": 0.979}, "7": {"acc_reconstruction": 0.975, "acc_original": 0.979}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.550 | 0.664 | 0.809 | 0.939 | 0.980 | 0.989 |
| Shadow, input state, Z only + IF  [ablation] | 0.584 | 0.711 | 0.827 | 0.923 | 0.953 | 0.966 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.568 | 0.693 | 0.847 | 0.926 | 0.943 | 0.968 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.495 | 0.537 | 0.607 | 0.791 | 0.921 | 0.976 |
| Readout (Z, model output) + IF  [reference-set control] | 0.519 | 0.585 | 0.713 | 0.859 | 0.913 | 0.921 |
| QAE++ full score [as designed: clean training set] | 0.437 | 0.416 | 0.443 | 0.492 | 0.536 | 0.543 |
| QAE++ fidelity only [as designed: clean training set] | 0.408 | 0.354 | 0.331 | 0.322 | 0.324 | 0.324 |
| QAE++ full score [poisoned training set] | 0.419 | 0.394 | 0.402 | 0.443 | 0.468 | 0.476 |
| QAE++ fidelity only [poisoned training set] | 0.401 | 0.349 | 0.328 | 0.330 | 0.338 | 0.342 |
| QAE++ full score [trusted set only] | 0.642 | 0.711 | 0.792 | 0.894 | 0.943 | 0.960 |
| QAE++ fidelity only [trusted set only] | 0.660 | 0.786 | 0.869 | 0.908 | 0.919 | 0.922 |
| QSentry-ICA (best d,K) | 0.592 | 0.679 | 0.811 | 0.862 | 0.866 | 0.864 |
| QSentry-PCA (best d,K) | 0.570 | 0.690 | 0.798 | 0.870 | 0.866 | 0.891 |
| Spectral signature | 0.488 | 0.547 | 0.616 | 0.640 | 0.645 | 0.646 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.14 | 0.17 / 0.31 | 0.39 / 0.53 | 0.69 / 0.76 | 0.90 / 0.89 | 0.96 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.11 | 0.26 / 0.41 | 0.38 / 0.55 | 0.64 / 0.76 | 0.78 / 0.84 | 0.84 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.16 | 0.21 / 0.29 | 0.42 / 0.53 | 0.64 / 0.72 | 0.69 / 0.79 | 0.80 / 0.84 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.10 | 0.07 / 0.11 | 0.09 / 0.19 | 0.32 / 0.48 | 0.61 / 0.75 | 0.85 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.10 / 0.10 | 0.23 / 0.38 | 0.48 / 0.67 | 0.65 / 0.76 | 0.67 / 0.78 |
| QAE++ full score [as designed: clean training set] | 0.04 / 0.08 | 0.05 / 0.03 | 0.05 / 0.14 | 0.09 / 0.15 | 0.18 / 0.33 | 0.21 / 0.34 |
| QAE++ fidelity only [as designed: clean training set] | 0.01 / 0.01 | 0.00 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [poisoned training set] | 0.04 / 0.10 | 0.04 / 0.07 | 0.02 / 0.08 | 0.03 / 0.07 | 0.05 / 0.09 | 0.05 / 0.09 |
| QAE++ fidelity only [poisoned training set] | 0.01 / 0.01 | 0.00 / 0.01 | 0.00 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.01 |
| QAE++ full score [trusted set only] | 0.07 / 0.09 | 0.09 / 0.20 | 0.11 / 0.21 | 0.29 / 0.25 | 0.58 / 0.78 | 0.75 / 0.84 |
| QAE++ fidelity only [trusted set only] | 0.18 / 0.33 | 0.29 / 0.28 | 0.38 / 0.39 | 0.44 / 0.49 | 0.47 / 0.45 | 0.48 / 0.51 |
| QSentry-ICA (best d,K) | 0.10 / 0.44 | 0.13 / 0.51 | 0.45 / 0.62 | 0.46 / 0.69 | 0.64 / 0.74 | 0.67 / 0.75 |
| QSentry-PCA (best d,K) | 0.08 / 0.42 | 0.15 / 0.52 | 0.25 / 0.61 | 0.56 / 0.68 | 0.43 / 0.69 | 0.64 / 0.71 |
| Spectral signature | 0.04 / 0.34 | 0.10 / 0.39 | 0.19 / 0.44 | 0.29 / 0.46 | 0.34 / 0.46 | 0.36 / 0.46 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.588 ± 0.042 | 0.674 ± 0.073 | 0.851 ± 0.042 | 0.946 ± 0.021 | 0.981 ± 0.012 | 0.993 ± 0.003 |
| Shadow, input state, Z only + IF  [ablation] | 0.581 ± 0.080 | 0.728 ± 0.059 | 0.829 ± 0.060 | 0.932 ± 0.030 | 0.958 ± 0.024 | 0.968 ± 0.018 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.596 ± 0.036 | 0.696 ± 0.080 | 0.856 ± 0.039 | 0.927 ± 0.025 | 0.944 ± 0.017 | 0.972 ± 0.011 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.489 ± 0.068 | 0.546 ± 0.054 | 0.634 ± 0.054 | 0.786 ± 0.055 | 0.939 ± 0.041 | 0.984 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.529 ± 0.058 | 0.616 ± 0.024 | 0.759 ± 0.049 | 0.871 ± 0.038 | 0.942 ± 0.022 | 0.947 ± 0.026 |
| QAE++ full score [as designed: clean training set] | 0.450 ± 0.035 | 0.416 ± 0.071 | 0.436 ± 0.078 | 0.519 ± 0.089 | 0.488 ± 0.103 | 0.506 ± 0.111 |
| QAE++ fidelity only [as designed: clean training set] | 0.411 ± 0.039 | 0.342 ± 0.035 | 0.298 ± 0.020 | 0.301 ± 0.023 | 0.297 ± 0.019 | 0.302 ± 0.017 |
| QAE++ full score [poisoned training set] | 0.408 ± 0.046 | 0.393 ± 0.060 | 0.389 ± 0.025 | 0.417 ± 0.047 | 0.463 ± 0.065 | 0.461 ± 0.083 |
| QAE++ fidelity only [poisoned training set] | 0.399 ± 0.042 | 0.333 ± 0.033 | 0.303 ± 0.025 | 0.311 ± 0.030 | 0.326 ± 0.017 | 0.334 ± 0.022 |
| QAE++ full score [trusted set only] | 0.659 ± 0.065 | 0.708 ± 0.025 | 0.781 ± 0.028 | 0.905 ± 0.027 | 0.947 ± 0.004 | 0.971 ± 0.005 |
| QAE++ fidelity only [trusted set only] | 0.661 ± 0.028 | 0.758 ± 0.050 | 0.868 ± 0.019 | 0.911 ± 0.025 | 0.926 ± 0.019 | 0.927 ± 0.016 |
| QSentry-ICA (best d,K) | 0.579 ± 0.046 | 0.630 ± 0.052 | 0.733 ± 0.064 | 0.775 ± 0.028 | 0.870 ± 0.027 | 0.886 ± 0.017 |
| QSentry-PCA (best d,K) | 0.565 ± 0.064 | 0.649 ± 0.033 | 0.756 ± 0.041 | 0.778 ± 0.021 | 0.842 ± 0.026 | 0.880 ± 0.017 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +4.52 | -0.001 | +0.185 |
| <Z7X0> | +2.42 | +0.001 | +0.146 |
| <Z5Z6> | +2.01 | -0.216 | +0.376 |
| <Z7> | +1.72 | +0.002 | +0.176 |
| <Z4X5> | +1.58 | -0.031 | +0.061 |
| <Y3Y4> | -1.51 | +0.022 | -0.048 |
| <X6Z7> | +1.44 | +0.003 | +0.092 |
| <Z3Z4> | +1.36 | +0.016 | +0.110 |
| <Y7Y0> | -1.30 | +0.030 | -0.045 |
| <Z5> | +1.22 | -0.079 | +0.151 |
| <X3> | -1.22 | +0.848 | +0.768 |
| <X3X4> | -1.17 | +0.222 | +0.076 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

