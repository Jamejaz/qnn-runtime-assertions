# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.926, "acc_original": 0.985}, "6": {"acc_reconstruction": 0.784, "acc_original": 0.985}, "7": {"acc_reconstruction": 0.973, "acc_original": 0.985}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.507 | 0.529 | 0.575 | 0.671 | 0.740 | 0.892 |
| Shadow, input state, Z only + IF  [ablation] | 0.502 | 0.508 | 0.562 | 0.591 | 0.638 | 0.657 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.513 | 0.540 | 0.592 | 0.662 | 0.713 | 0.697 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.487 | 0.489 | 0.515 | 0.528 | 0.612 | 0.688 |
| Readout (Z, model output) + IF  [reference-set control] | 0.502 | 0.506 | 0.518 | 0.571 | 0.604 | 0.638 |
| QAE++ full score [as designed: clean training set] | 0.534 | 0.536 | 0.533 | 0.511 | 0.531 | 0.536 |
| QAE++ fidelity only [as designed: clean training set] | 0.554 | 0.589 | 0.606 | 0.609 | 0.610 | 0.609 |
| QAE++ full score [poisoned training set] | 0.546 | 0.568 | 0.593 | 0.629 | 0.648 | 0.660 |
| QAE++ fidelity only [poisoned training set] | 0.553 | 0.613 | 0.673 | 0.699 | 0.713 | 0.717 |
| QAE++ full score [trusted set only] | 0.564 | 0.598 | 0.644 | 0.704 | 0.733 | 0.747 |
| QAE++ fidelity only [trusted set only] | 0.574 | 0.666 | 0.741 | 0.782 | 0.793 | 0.800 |
| QSentry-ICA (best d,K) | 0.527 | 0.582 | 0.527 | 0.667 | 0.478 | 0.599 |
| QSentry-PCA (best d,K) | 0.528 | 0.583 | 0.579 | 0.531 | 0.674 | 0.518 |
| Spectral signature | 0.498 | 0.512 | 0.462 | 0.446 | 0.414 | 0.426 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.05 / 0.11 | 0.06 / 0.15 | 0.07 / 0.16 | 0.12 / 0.21 | 0.17 / 0.31 | 0.32 / 0.69 |
| Shadow, input state, Z only + IF  [ablation] | 0.04 / 0.05 | 0.05 / 0.13 | 0.07 / 0.16 | 0.07 / 0.20 | 0.08 / 0.24 | 0.06 / 0.20 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.06 / 0.10 | 0.07 / 0.09 | 0.10 / 0.14 | 0.14 / 0.22 | 0.15 / 0.32 | 0.11 / 0.33 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.12 | 0.06 / 0.16 | 0.05 / 0.09 | 0.06 / 0.14 | 0.09 / 0.26 | 0.13 / 0.26 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.06 | 0.04 / 0.12 | 0.05 / 0.14 | 0.07 / 0.19 | 0.08 / 0.09 | 0.10 / 0.13 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.12 | 0.04 / 0.11 | 0.05 / 0.14 | 0.03 / 0.03 | 0.03 / 0.08 | 0.02 / 0.06 |
| QAE++ fidelity only [as designed: clean training set] | 0.06 / 0.07 | 0.07 / 0.10 | 0.06 / 0.11 | 0.07 / 0.12 | 0.07 / 0.12 | 0.07 / 0.11 |
| QAE++ full score [poisoned training set] | 0.05 / 0.10 | 0.06 / 0.11 | 0.05 / 0.12 | 0.05 / 0.07 | 0.04 / 0.09 | 0.04 / 0.10 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.08 | 0.09 / 0.15 | 0.11 / 0.19 | 0.11 / 0.12 | 0.11 / 0.18 | 0.11 / 0.17 |
| QAE++ full score [trusted set only] | 0.05 / 0.23 | 0.07 / 0.04 | 0.06 / 0.16 | 0.07 / 0.11 | 0.05 / 0.18 | 0.05 / 0.16 |
| QAE++ fidelity only [trusted set only] | 0.10 / 0.22 | 0.14 / 0.14 | 0.16 / 0.16 | 0.18 / 0.19 | 0.18 / 0.17 | 0.19 / 0.20 |
| QSentry-ICA (best d,K) | 0.05 / 0.47 | 0.07 / 0.52 | 0.06 / 0.47 | 0.14 / 0.58 | 0.06 / 0.40 | 0.10 / 0.40 |
| QSentry-PCA (best d,K) | 0.05 / 0.48 | 0.10 / 0.44 | 0.06 / 0.52 | 0.08 / 0.38 | 0.10 / 0.58 | 0.07 / 0.41 |
| Spectral signature | 0.04 / 0.50 | 0.05 / 0.51 | 0.03 / 0.48 | 0.03 / 0.47 | 0.01 / 0.45 | 0.02 / 0.46 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.558 ± 0.047 | 0.610 ± 0.043 | 0.791 ± 0.027 | 0.868 ± 0.021 | 0.937 ± 0.017 | 0.989 ± 0.003 |
| Shadow, input state, Z only + IF  [ablation] | 0.596 ± 0.042 | 0.670 ± 0.041 | 0.775 ± 0.042 | 0.865 ± 0.037 | 0.893 ± 0.031 | 0.925 ± 0.026 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.587 ± 0.031 | 0.734 ± 0.067 | 0.810 ± 0.031 | 0.901 ± 0.020 | 0.909 ± 0.009 | 0.951 ± 0.019 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.494 ± 0.069 | 0.540 ± 0.072 | 0.545 ± 0.066 | 0.656 ± 0.023 | 0.737 ± 0.021 | 0.883 ± 0.031 |
| Readout (Z, model output) + IF  [reference-set control] | 0.539 ± 0.036 | 0.534 ± 0.025 | 0.619 ± 0.032 | 0.692 ± 0.061 | 0.806 ± 0.041 | 0.839 ± 0.041 |
| QAE++ full score [as designed: clean training set] | 0.496 ± 0.035 | 0.582 ± 0.028 | 0.583 ± 0.031 | 0.742 ± 0.032 | 0.795 ± 0.025 | 0.853 ± 0.018 |
| QAE++ fidelity only [as designed: clean training set] | 0.513 ± 0.027 | 0.548 ± 0.036 | 0.549 ± 0.035 | 0.544 ± 0.029 | 0.565 ± 0.027 | 0.561 ± 0.030 |
| QAE++ full score [poisoned training set] | 0.506 ± 0.021 | 0.625 ± 0.061 | 0.688 ± 0.033 | 0.907 ± 0.018 | 0.929 ± 0.014 | 0.956 ± 0.007 |
| QAE++ fidelity only [poisoned training set] | 0.529 ± 0.020 | 0.573 ± 0.035 | 0.615 ± 0.042 | 0.632 ± 0.057 | 0.676 ± 0.053 | 0.671 ± 0.050 |
| QAE++ full score [trusted set only] | 0.531 ± 0.032 | 0.652 ± 0.021 | 0.750 ± 0.028 | 0.913 ± 0.006 | 0.955 ± 0.006 | 0.976 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.567 ± 0.024 | 0.662 ± 0.046 | 0.749 ± 0.037 | 0.788 ± 0.007 | 0.810 ± 0.015 | 0.815 ± 0.013 |
| QSentry-ICA (best d,K) | 0.575 ± 0.035 | 0.543 ± 0.027 | 0.646 ± 0.041 | 0.716 ± 0.033 | 0.695 ± 0.069 | 0.704 ± 0.099 |
| QSentry-PCA (best d,K) | 0.562 ± 0.032 | 0.537 ± 0.036 | 0.689 ± 0.015 | 0.542 ± 0.104 | 0.534 ± 0.123 | 0.581 ± 0.162 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.977.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -4.18 | -0.000 | -0.167 |
| <X6Z7> | -2.83 | +0.003 | -0.114 |
| <Z7> | -1.57 | +0.002 | -0.120 |
| <X1> | +1.20 | +0.159 | +0.271 |
| <X5Z6> | +1.16 | +0.028 | +0.082 |
| <X1X2> | +0.96 | +0.290 | +0.394 |
| <Z3Z4> | +0.92 | +0.017 | +0.069 |
| <X7> | -0.90 | +0.818 | +0.761 |
| <X4Z5> | -0.77 | -0.097 | -0.185 |
| <Y0Y1> | -0.76 | +0.355 | +0.268 |
| <X3> | -0.73 | +0.847 | +0.813 |
| <Y3Y4> | -0.71 | +0.022 | -0.013 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

