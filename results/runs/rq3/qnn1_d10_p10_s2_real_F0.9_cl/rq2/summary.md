# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.656, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.806, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.917, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.526 | 0.531 | 0.561 | 0.605 | 0.695 | 0.783 |
| Shadow, input state, Z only + IF  [ablation] | 0.487 | 0.501 | 0.526 | 0.571 | 0.579 | 0.621 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.508 | 0.532 | 0.568 | 0.600 | 0.604 | 0.646 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.502 | 0.492 | 0.518 | 0.544 | 0.622 | 0.654 |
| Readout (Z, model output) + IF  [reference-set control] | 0.491 | 0.499 | 0.532 | 0.550 | 0.584 | 0.595 |
| QAE++ full score [as designed: clean training set] | 0.571 | 0.587 | 0.579 | 0.578 | 0.603 | 0.615 |
| QAE++ fidelity only [as designed: clean training set] | 0.585 | 0.648 | 0.701 | 0.718 | 0.724 | 0.725 |
| QAE++ full score [poisoned training set] | 0.550 | 0.565 | 0.548 | 0.518 | 0.514 | 0.525 |
| QAE++ fidelity only [poisoned training set] | 0.566 | 0.615 | 0.655 | 0.667 | 0.676 | 0.677 |
| QAE++ full score [trusted set only] | 0.548 | 0.579 | 0.619 | 0.679 | 0.712 | 0.724 |
| QAE++ fidelity only [trusted set only] | 0.553 | 0.638 | 0.724 | 0.777 | 0.798 | 0.803 |
| QSentry-ICA (best d,K) | 0.538 | 0.520 | 0.576 | 0.605 | 0.628 | 0.623 |
| QSentry-PCA (best d,K) | 0.456 | 0.436 | 0.417 | 0.592 | 0.409 | 0.609 |
| Spectral signature | 0.499 | 0.516 | 0.512 | 0.523 | 0.515 | 0.520 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.06 / 0.10 | 0.07 / 0.17 | 0.09 / 0.29 | 0.10 / 0.18 | 0.17 / 0.38 | 0.17 / 0.47 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.05 | 0.06 / 0.20 | 0.05 / 0.11 | 0.06 / 0.21 | 0.07 / 0.21 | 0.07 / 0.16 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.05 / 0.08 | 0.06 / 0.11 | 0.08 / 0.15 | 0.10 / 0.11 | 0.11 / 0.21 | 0.09 / 0.28 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.05 / 0.10 | 0.06 / 0.12 | 0.06 / 0.14 | 0.10 / 0.24 | 0.09 / 0.33 |
| Readout (Z, model output) + IF  [reference-set control] | 0.04 / 0.09 | 0.05 / 0.07 | 0.07 / 0.22 | 0.07 / 0.18 | 0.07 / 0.31 | 0.06 / 0.31 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.11 | 0.07 / 0.12 | 0.06 / 0.07 | 0.04 / 0.07 | 0.04 / 0.08 | 0.04 / 0.10 |
| QAE++ fidelity only [as designed: clean training set] | 0.10 / 0.13 | 0.13 / 0.21 | 0.16 / 0.22 | 0.17 / 0.36 | 0.17 / 0.36 | 0.17 / 0.40 |
| QAE++ full score [poisoned training set] | 0.06 / 0.09 | 0.06 / 0.06 | 0.05 / 0.14 | 0.04 / 0.07 | 0.03 / 0.06 | 0.02 / 0.08 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.12 | 0.11 / 0.20 | 0.14 / 0.21 | 0.14 / 0.23 | 0.14 / 0.30 | 0.14 / 0.36 |
| QAE++ full score [trusted set only] | 0.05 / 0.11 | 0.05 / 0.06 | 0.05 / 0.13 | 0.05 / 0.12 | 0.04 / 0.27 | 0.04 / 0.32 |
| QAE++ fidelity only [trusted set only] | 0.09 / 0.18 | 0.12 / 0.28 | 0.15 / 0.39 | 0.17 / 0.40 | 0.17 / 0.49 | 0.17 / 0.47 |
| QSentry-ICA (best d,K) | 0.07 / 0.48 | 0.07 / 0.47 | 0.08 / 0.51 | 0.10 / 0.52 | 0.12 / 0.55 | 0.12 / 0.54 |
| QSentry-PCA (best d,K) | 0.04 / 0.42 | 0.04 / 0.40 | 0.03 / 0.39 | 0.10 / 0.51 | 0.03 / 0.38 | 0.12 / 0.53 |
| Spectral signature | 0.04 / 0.50 | 0.06 / 0.51 | 0.06 / 0.51 | 0.06 / 0.51 | 0.06 / 0.51 | 0.07 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.541 ± 0.062 | 0.643 ± 0.037 | 0.749 ± 0.026 | 0.889 ± 0.014 | 0.936 ± 0.016 | 0.965 ± 0.007 |
| Shadow, input state, Z only + IF  [ablation] | 0.566 ± 0.096 | 0.640 ± 0.029 | 0.692 ± 0.014 | 0.863 ± 0.028 | 0.877 ± 0.023 | 0.908 ± 0.018 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.592 ± 0.087 | 0.627 ± 0.034 | 0.768 ± 0.008 | 0.880 ± 0.014 | 0.899 ± 0.010 | 0.940 ± 0.012 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.494 ± 0.066 | 0.517 ± 0.057 | 0.607 ± 0.022 | 0.809 ± 0.044 | 0.908 ± 0.020 | 0.916 ± 0.013 |
| Readout (Z, model output) + IF  [reference-set control] | 0.556 ± 0.067 | 0.584 ± 0.064 | 0.608 ± 0.052 | 0.795 ± 0.029 | 0.850 ± 0.046 | 0.882 ± 0.032 |
| QAE++ full score [as designed: clean training set] | 0.586 ± 0.047 | 0.667 ± 0.032 | 0.729 ± 0.026 | 0.818 ± 0.003 | 0.862 ± 0.017 | 0.907 ± 0.011 |
| QAE++ fidelity only [as designed: clean training set] | 0.649 ± 0.037 | 0.754 ± 0.021 | 0.811 ± 0.026 | 0.830 ± 0.024 | 0.853 ± 0.017 | 0.857 ± 0.015 |
| QAE++ full score [poisoned training set] | 0.622 ± 0.020 | 0.645 ± 0.033 | 0.699 ± 0.033 | 0.748 ± 0.029 | 0.808 ± 0.009 | 0.851 ± 0.020 |
| QAE++ fidelity only [poisoned training set] | 0.620 ± 0.033 | 0.706 ± 0.023 | 0.770 ± 0.024 | 0.788 ± 0.026 | 0.812 ± 0.024 | 0.815 ± 0.025 |
| QAE++ full score [trusted set only] | 0.578 ± 0.046 | 0.646 ± 0.020 | 0.776 ± 0.016 | 0.923 ± 0.031 | 0.965 ± 0.006 | 0.981 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.615 ± 0.023 | 0.705 ± 0.012 | 0.813 ± 0.014 | 0.837 ± 0.017 | 0.870 ± 0.015 | 0.874 ± 0.011 |
| QSentry-ICA (best d,K) | 0.579 ± 0.031 | 0.692 ± 0.092 | 0.840 ± 0.031 | 0.815 ± 0.038 | 0.904 ± 0.017 | 0.900 ± 0.030 |
| QSentry-PCA (best d,K) | 0.569 ± 0.016 | 0.648 ± 0.048 | 0.818 ± 0.085 | 0.513 ± 0.280 | 0.843 ± 0.067 | 0.711 ± 0.303 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.913.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z0X1> | +1.65 | -0.052 | +0.037 |
| <Z7X0> | -1.51 | +0.001 | -0.051 |
| <Z3X4> | +1.34 | -0.001 | +0.033 |
| <Z1X2> | -1.29 | +0.002 | -0.098 |
| <X5Z6> | +1.26 | +0.029 | +0.089 |
| <Z2> | -1.08 | +0.080 | -0.043 |
| <Z2X3> | -1.03 | +0.076 | -0.041 |
| <X1> | -0.87 | +0.161 | +0.080 |
| <Z3Z4> | +0.83 | +0.016 | +0.060 |
| <X4Z5> | -0.81 | -0.095 | -0.187 |
| <X5> | -0.79 | +0.098 | +0.022 |
| <X2X3> | -0.79 | +0.486 | +0.412 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

