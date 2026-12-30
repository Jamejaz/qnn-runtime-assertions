# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.778, "acc_original": 0.968}, "6": {"acc_reconstruction": 0.619, "acc_original": 0.968}, "7": {"acc_reconstruction": 0.959, "acc_original": 0.968}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.540 | 0.651 | 0.768 | 0.897 | 0.934 | 0.982 |
| Shadow, input state, Z only + IF  [ablation] | 0.590 | 0.712 | 0.805 | 0.889 | 0.921 | 0.932 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.570 | 0.694 | 0.829 | 0.890 | 0.913 | 0.937 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.491 | 0.527 | 0.627 | 0.758 | 0.917 | 0.963 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.555 | 0.638 | 0.772 | 0.848 | 0.870 |
| QAE++ full score [as designed: clean training set] | 0.399 | 0.378 | 0.416 | 0.521 | 0.655 | 0.732 |
| QAE++ fidelity only [as designed: clean training set] | 0.358 | 0.278 | 0.235 | 0.221 | 0.213 | 0.211 |
| QAE++ full score [poisoned training set] | 0.551 | 0.582 | 0.639 | 0.759 | 0.863 | 0.925 |
| QAE++ fidelity only [poisoned training set] | 0.541 | 0.568 | 0.575 | 0.580 | 0.585 | 0.586 |
| QAE++ full score [trusted set only] | 0.578 | 0.637 | 0.698 | 0.827 | 0.919 | 0.959 |
| QAE++ fidelity only [trusted set only] | 0.586 | 0.664 | 0.716 | 0.747 | 0.758 | 0.762 |
| QSentry-ICA (best d,K) | 0.534 | 0.609 | 0.713 | 0.697 | 0.709 | 0.711 |
| QSentry-PCA (best d,K) | 0.549 | 0.581 | 0.512 | 0.755 | 0.788 | 0.742 |
| Spectral signature | 0.494 | 0.468 | 0.420 | 0.386 | 0.372 | 0.367 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.14 | 0.16 / 0.29 | 0.34 / 0.48 | 0.57 / 0.67 | 0.63 / 0.75 | 0.90 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.13 | 0.24 / 0.40 | 0.34 / 0.51 | 0.52 / 0.70 | 0.62 / 0.76 | 0.64 / 0.78 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.17 | 0.22 / 0.30 | 0.38 / 0.50 | 0.53 / 0.64 | 0.57 / 0.72 | 0.64 / 0.78 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.06 / 0.11 | 0.12 / 0.28 | 0.23 / 0.33 | 0.61 / 0.75 | 0.80 / 0.83 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.15 | 0.08 / 0.13 | 0.12 / 0.26 | 0.27 / 0.50 | 0.43 / 0.65 | 0.48 / 0.67 |
| QAE++ full score [as designed: clean training set] | 0.04 / 0.09 | 0.04 / 0.07 | 0.02 / 0.08 | 0.04 / 0.19 | 0.07 / 0.04 | 0.09 / 0.35 |
| QAE++ fidelity only [as designed: clean training set] | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [poisoned training set] | 0.06 / 0.10 | 0.05 / 0.14 | 0.09 / 0.23 | 0.16 / 0.36 | 0.37 / 0.50 | 0.61 / 0.74 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.05 | 0.09 / 0.12 | 0.10 / 0.16 | 0.11 / 0.15 | 0.11 / 0.19 | 0.11 / 0.16 |
| QAE++ full score [trusted set only] | 0.06 / 0.15 | 0.07 / 0.12 | 0.09 / 0.14 | 0.22 / 0.22 | 0.56 / 0.76 | 0.83 / 0.86 |
| QAE++ fidelity only [trusted set only] | 0.11 / 0.22 | 0.15 / 0.16 | 0.18 / 0.19 | 0.20 / 0.25 | 0.22 / 0.26 | 0.22 / 0.26 |
| QSentry-ICA (best d,K) | 0.06 / 0.40 | 0.08 / 0.45 | 0.31 / 0.51 | 0.41 / 0.56 | 0.48 / 0.60 | 0.49 / 0.61 |
| QSentry-PCA (best d,K) | 0.07 / 0.41 | 0.07 / 0.43 | 0.05 / 0.31 | 0.44 / 0.58 | 0.47 / 0.58 | 0.49 / 0.60 |
| Spectral signature | 0.04 / 0.35 | 0.03 / 0.33 | 0.02 / 0.29 | 0.01 / 0.26 | 0.01 / 0.24 | 0.01 / 0.23 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.552 ± 0.065 | 0.649 ± 0.080 | 0.762 ± 0.042 | 0.887 ± 0.037 | 0.922 ± 0.032 | 0.982 ± 0.010 |
| Shadow, input state, Z only + IF  [ablation] | 0.558 ± 0.041 | 0.711 ± 0.047 | 0.836 ± 0.050 | 0.892 ± 0.039 | 0.933 ± 0.035 | 0.943 ± 0.033 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.613 ± 0.037 | 0.682 ± 0.077 | 0.819 ± 0.039 | 0.898 ± 0.045 | 0.913 ± 0.040 | 0.945 ± 0.023 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 ± 0.053 | 0.487 ± 0.060 | 0.667 ± 0.077 | 0.807 ± 0.044 | 0.922 ± 0.028 | 0.964 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.552 ± 0.064 | 0.529 ± 0.038 | 0.577 ± 0.041 | 0.749 ± 0.032 | 0.830 ± 0.051 | 0.853 ± 0.037 |
| QAE++ full score [as designed: clean training set] | 0.401 ± 0.019 | 0.364 ± 0.081 | 0.396 ± 0.038 | 0.541 ± 0.060 | 0.660 ± 0.028 | 0.773 ± 0.034 |
| QAE++ fidelity only [as designed: clean training set] | 0.332 ± 0.017 | 0.259 ± 0.015 | 0.229 ± 0.020 | 0.205 ± 0.024 | 0.192 ± 0.021 | 0.186 ± 0.020 |
| QAE++ full score [poisoned training set] | 0.561 ± 0.046 | 0.569 ± 0.046 | 0.641 ± 0.072 | 0.772 ± 0.047 | 0.871 ± 0.025 | 0.937 ± 0.023 |
| QAE++ fidelity only [poisoned training set] | 0.548 ± 0.018 | 0.553 ± 0.013 | 0.567 ± 0.059 | 0.576 ± 0.067 | 0.584 ± 0.048 | 0.578 ± 0.043 |
| QAE++ full score [trusted set only] | 0.618 ± 0.050 | 0.635 ± 0.044 | 0.708 ± 0.040 | 0.806 ± 0.036 | 0.908 ± 0.035 | 0.961 ± 0.016 |
| QAE++ fidelity only [trusted set only] | 0.583 ± 0.022 | 0.626 ± 0.043 | 0.694 ± 0.028 | 0.730 ± 0.024 | 0.740 ± 0.026 | 0.745 ± 0.024 |
| QSentry-ICA (best d,K) | 0.580 ± 0.069 | 0.582 ± 0.064 | 0.584 ± 0.061 | 0.630 ± 0.032 | 0.696 ± 0.089 | 0.698 ± 0.032 |
| QSentry-PCA (best d,K) | 0.559 ± 0.074 | 0.521 ± 0.038 | 0.565 ± 0.105 | 0.446 ± 0.040 | 0.632 ± 0.036 | 0.673 ± 0.026 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.994.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -3.93 | -0.001 | -0.080 |
| <Z5Z6> | +1.88 | -0.216 | +0.382 |
| <X3X4> | -1.49 | +0.222 | +0.037 |
| <X4> | -1.43 | +0.224 | +0.042 |
| <Z5> | +1.35 | -0.079 | +0.179 |
| <Z4Z5> | -1.22 | -0.669 | -0.904 |
| <X3Z4> | -1.12 | -0.020 | -0.185 |
| <X1> | +1.09 | +0.160 | +0.316 |
| <Z4> | -1.00 | -0.040 | -0.186 |
| <X4Z5> | +0.87 | -0.096 | -0.014 |
| <Y5Y6> | -0.79 | +0.170 | +0.080 |
| <X5X6> | -0.75 | +0.173 | +0.083 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

