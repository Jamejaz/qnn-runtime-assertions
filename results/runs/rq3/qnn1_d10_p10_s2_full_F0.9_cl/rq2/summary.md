# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.51, "acc_original": 0.987}, "6": {"acc_reconstruction": 0.822, "acc_original": 0.987}, "7": {"acc_reconstruction": 0.901, "acc_original": 0.987}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.509 | 0.538 | 0.602 | 0.854 | 0.984 | 0.717 |
| Shadow, input state, Z only + IF  [ablation] | 0.495 | 0.503 | 0.490 | 0.512 | 0.519 | 0.535 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.516 | 0.553 | 0.712 | 0.930 | 0.995 | 0.547 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.501 | 0.503 | 0.512 | 0.549 | 0.593 | 0.624 |
| Readout (Z, model output) + IF  [reference-set control] | 0.511 | 0.501 | 0.518 | 0.546 | 0.572 | 0.597 |
| QAE++ full score [as designed: clean training set] | 0.567 | 0.581 | 0.606 | 0.625 | 0.638 | 0.647 |
| QAE++ fidelity only [as designed: clean training set] | 0.583 | 0.649 | 0.698 | 0.721 | 0.726 | 0.729 |
| QAE++ full score [poisoned training set] | 0.562 | 0.581 | 0.602 | 0.626 | 0.644 | 0.657 |
| QAE++ fidelity only [poisoned training set] | 0.583 | 0.648 | 0.697 | 0.721 | 0.727 | 0.730 |
| QAE++ full score [trusted set only] | 0.540 | 0.577 | 0.629 | 0.679 | 0.716 | 0.734 |
| QAE++ fidelity only [trusted set only] | 0.553 | 0.634 | 0.723 | 0.775 | 0.794 | 0.802 |
| QSentry-ICA (best d,K) | 0.517 | 0.532 | 0.596 | 0.547 | 0.542 | 0.541 |
| QSentry-PCA (best d,K) | 0.521 | 0.511 | 0.582 | 0.392 | 0.380 | 0.369 |
| Spectral signature | 0.492 | 0.492 | 0.502 | 0.510 | 0.515 | 0.514 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.05 / 0.10 | 0.07 / 0.18 | 0.10 / 0.31 | 0.41 / 0.58 | 0.91 / 0.92 | 0.15 / 0.39 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.06 | 0.05 / 0.20 | 0.04 / 0.10 | 0.05 / 0.19 | 0.07 / 0.19 | 0.06 / 0.15 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.06 / 0.08 | 0.08 / 0.14 | 0.20 / 0.34 | 0.64 / 0.69 | 0.99 / 0.96 | 0.08 / 0.21 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.06 / 0.10 | 0.06 / 0.12 | 0.06 / 0.10 | 0.08 / 0.16 | 0.10 / 0.20 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.07 | 0.05 / 0.11 | 0.05 / 0.13 | 0.06 / 0.07 | 0.07 / 0.21 | 0.06 / 0.22 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.24 | 0.06 / 0.17 | 0.06 / 0.18 | 0.05 / 0.10 | 0.03 / 0.07 | 0.03 / 0.10 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.12 | 0.11 / 0.19 | 0.13 / 0.18 | 0.14 / 0.33 | 0.14 / 0.33 | 0.15 / 0.37 |
| QAE++ full score [poisoned training set] | 0.05 / 0.14 | 0.05 / 0.13 | 0.06 / 0.15 | 0.04 / 0.08 | 0.05 / 0.14 | 0.04 / 0.26 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.12 | 0.11 / 0.26 | 0.13 / 0.23 | 0.15 / 0.32 | 0.15 / 0.39 | 0.14 / 0.36 |
| QAE++ full score [trusted set only] | 0.05 / 0.13 | 0.05 / 0.09 | 0.07 / 0.05 | 0.05 / 0.12 | 0.04 / 0.25 | 0.05 / 0.14 |
| QAE++ fidelity only [trusted set only] | 0.09 / 0.17 | 0.11 / 0.27 | 0.15 / 0.38 | 0.16 / 0.35 | 0.16 / 0.47 | 0.16 / 0.45 |
| QSentry-ICA (best d,K) | 0.06 / 0.46 | 0.07 / 0.48 | 0.08 / 0.53 | 0.06 / 0.49 | 0.06 / 0.48 | 0.08 / 0.46 |
| QSentry-PCA (best d,K) | 0.06 / 0.47 | 0.05 / 0.46 | 0.08 / 0.52 | 0.02 / 0.37 | 0.01 / 0.36 | 0.01 / 0.35 |
| Spectral signature | 0.04 / 0.50 | 0.05 / 0.50 | 0.05 / 0.51 | 0.06 / 0.51 | 0.07 / 0.51 | 0.08 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.532 ± 0.033 | 0.640 ± 0.022 | 0.800 ± 0.033 | 0.974 ± 0.005 | 0.999 ± 0.001 | 0.947 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.494 ± 0.025 | 0.598 ± 0.030 | 0.690 ± 0.022 | 0.803 ± 0.021 | 0.833 ± 0.008 | 0.874 ± 0.012 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.539 ± 0.043 | 0.590 ± 0.032 | 0.790 ± 0.026 | 0.968 ± 0.013 | 0.999 ± 0.001 | 0.874 ± 0.012 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.472 ± 0.041 | 0.484 ± 0.035 | 0.603 ± 0.044 | 0.688 ± 0.039 | 0.842 ± 0.039 | 0.928 ± 0.018 |
| Readout (Z, model output) + IF  [reference-set control] | 0.552 ± 0.019 | 0.533 ± 0.043 | 0.761 ± 0.033 | 0.801 ± 0.040 | 0.844 ± 0.006 | 0.928 ± 0.017 |
| QAE++ full score [as designed: clean training set] | 0.624 ± 0.042 | 0.690 ± 0.020 | 0.757 ± 0.020 | 0.894 ± 0.015 | 0.922 ± 0.008 | 0.937 ± 0.009 |
| QAE++ fidelity only [as designed: clean training set] | 0.691 ± 0.039 | 0.810 ± 0.041 | 0.874 ± 0.004 | 0.884 ± 0.016 | 0.895 ± 0.013 | 0.900 ± 0.013 |
| QAE++ full score [poisoned training set] | 0.623 ± 0.052 | 0.740 ± 0.025 | 0.763 ± 0.013 | 0.846 ± 0.013 | 0.903 ± 0.013 | 0.914 ± 0.016 |
| QAE++ fidelity only [poisoned training set] | 0.692 ± 0.049 | 0.815 ± 0.035 | 0.834 ± 0.017 | 0.893 ± 0.009 | 0.898 ± 0.011 | 0.897 ± 0.011 |
| QAE++ full score [trusted set only] | 0.646 ± 0.024 | 0.656 ± 0.027 | 0.793 ± 0.030 | 0.927 ± 0.009 | 0.974 ± 0.004 | 0.986 ± 0.001 |
| QAE++ fidelity only [trusted set only] | 0.623 ± 0.025 | 0.751 ± 0.037 | 0.856 ± 0.028 | 0.880 ± 0.026 | 0.901 ± 0.017 | 0.904 ± 0.016 |
| QSentry-ICA (best d,K) | 0.570 ± 0.053 | 0.621 ± 0.052 | 0.720 ± 0.051 | 0.737 ± 0.099 | 0.880 ± 0.032 | 0.917 ± 0.027 |
| QSentry-PCA (best d,K) | 0.512 ± 0.046 | 0.570 ± 0.010 | 0.507 ± 0.073 | 0.668 ± 0.037 | 0.750 ± 0.027 | 0.772 ± 0.040 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.866.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +11.11 | +0.000 | +0.119 |
| <Y2X3> | -8.08 | +0.000 | -0.162 |
| <X2Y3> | +6.92 | +0.000 | +0.120 |
| <Y2> | -6.61 | +0.000 | -0.135 |
| <X7Y0> | -5.64 | +0.000 | -0.098 |
| <Y0> | -5.25 | +0.000 | -0.089 |
| <Y7> | +4.81 | +0.000 | +0.075 |
| <Y2Z3> | -4.68 | +0.000 | -0.055 |
| <Y0X1> | +4.63 | +0.000 | +0.075 |
| <Y1> | -4.14 | +0.000 | -0.085 |
| <Y4> | +4.06 | +0.000 | +0.061 |
| <Y5> | +3.78 | +0.000 | +0.095 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

