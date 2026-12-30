# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.904, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.916, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.986, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.503 | 0.481 | 0.599 | 0.730 | 0.944 | 0.879 |
| Shadow, input state, Z only + IF  [ablation] | 0.500 | 0.532 | 0.581 | 0.659 | 0.746 | 0.761 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.512 | 0.529 | 0.687 | 0.875 | 0.988 | 0.835 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 | 0.498 | 0.509 | 0.548 | 0.608 | 0.676 |
| Readout (Z, model output) + IF  [reference-set control] | 0.506 | 0.501 | 0.542 | 0.599 | 0.635 | 0.661 |
| QAE++ full score [as designed: clean training set] | 0.574 | 0.608 | 0.650 | 0.728 | 0.785 | 0.807 |
| QAE++ fidelity only [as designed: clean training set] | 0.600 | 0.703 | 0.807 | 0.855 | 0.874 | 0.879 |
| QAE++ full score [poisoned training set] | 0.559 | 0.583 | 0.622 | 0.717 | 0.772 | 0.790 |
| QAE++ fidelity only [poisoned training set] | 0.587 | 0.676 | 0.765 | 0.829 | 0.844 | 0.850 |
| QAE++ full score [trusted set only] | 0.535 | 0.521 | 0.532 | 0.579 | 0.610 | 0.622 |
| QAE++ fidelity only [trusted set only] | 0.549 | 0.584 | 0.619 | 0.641 | 0.654 | 0.657 |
| QSentry-ICA (best d,K) | 0.537 | 0.507 | 0.562 | 0.736 | 0.680 | 0.697 |
| QSentry-PCA (best d,K) | 0.523 | 0.449 | 0.554 | 0.568 | 0.598 | 0.546 |
| Spectral signature | 0.502 | 0.495 | 0.512 | 0.505 | 0.527 | 0.530 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.05 / 0.09 | 0.04 / 0.11 | 0.08 / 0.21 | 0.19 / 0.43 | 0.69 / 0.82 | 0.35 / 0.68 |
| Shadow, input state, Z only + IF  [ablation] | 0.06 / 0.07 | 0.06 / 0.17 | 0.07 / 0.20 | 0.09 / 0.28 | 0.12 / 0.34 | 0.12 / 0.40 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.05 / 0.12 | 0.06 / 0.11 | 0.16 / 0.31 | 0.42 / 0.63 | 0.95 / 0.94 | 0.20 / 0.44 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.12 | 0.04 / 0.07 | 0.06 / 0.15 | 0.07 / 0.16 | 0.10 / 0.28 | 0.09 / 0.32 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.13 | 0.05 / 0.09 | 0.07 / 0.20 | 0.10 / 0.24 | 0.09 / 0.28 | 0.10 / 0.27 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.06 | 0.05 / 0.10 | 0.04 / 0.13 | 0.03 / 0.13 | 0.04 / 0.08 | 0.04 / 0.40 |
| QAE++ fidelity only [as designed: clean training set] | 0.11 / 0.21 | 0.17 / 0.38 | 0.23 / 0.52 | 0.23 / 0.58 | 0.23 / 0.60 | 0.25 / 0.63 |
| QAE++ full score [poisoned training set] | 0.05 / 0.13 | 0.04 / 0.05 | 0.04 / 0.08 | 0.04 / 0.13 | 0.05 / 0.39 | 0.05 / 0.36 |
| QAE++ fidelity only [poisoned training set] | 0.10 / 0.04 | 0.15 / 0.34 | 0.19 / 0.36 | 0.22 / 0.43 | 0.22 / 0.55 | 0.21 / 0.51 |
| QAE++ full score [trusted set only] | 0.05 / 0.12 | 0.05 / 0.10 | 0.03 / 0.12 | 0.03 / 0.05 | 0.02 / 0.04 | 0.02 / 0.09 |
| QAE++ fidelity only [trusted set only] | 0.07 / 0.07 | 0.08 / 0.07 | 0.07 / 0.14 | 0.07 / 0.14 | 0.08 / 0.15 | 0.07 / 0.14 |
| QSentry-ICA (best d,K) | 0.06 / 0.49 | 0.06 / 0.46 | 0.08 / 0.50 | 0.22 / 0.64 | 0.20 / 0.57 | 0.23 / 0.58 |
| QSentry-PCA (best d,K) | 0.05 / 0.47 | 0.04 / 0.42 | 0.07 / 0.49 | 0.12 / 0.42 | 0.14 / 0.45 | 0.12 / 0.42 |
| Spectral signature | 0.04 / 0.51 | 0.06 / 0.50 | 0.05 / 0.51 | 0.05 / 0.50 | 0.05 / 0.52 | 0.06 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.518 ± 0.076 | 0.617 ± 0.026 | 0.782 ± 0.020 | 0.914 ± 0.024 | 0.991 ± 0.002 | 0.984 ± 0.004 |
| Shadow, input state, Z only + IF  [ablation] | 0.558 ± 0.021 | 0.621 ± 0.060 | 0.758 ± 0.052 | 0.878 ± 0.019 | 0.929 ± 0.021 | 0.943 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.549 ± 0.049 | 0.680 ± 0.032 | 0.816 ± 0.023 | 0.955 ± 0.014 | 0.997 ± 0.002 | 0.964 ± 0.008 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.522 ± 0.066 | 0.518 ± 0.052 | 0.570 ± 0.100 | 0.688 ± 0.063 | 0.849 ± 0.042 | 0.933 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.494 ± 0.058 | 0.588 ± 0.047 | 0.693 ± 0.053 | 0.825 ± 0.029 | 0.863 ± 0.031 | 0.900 ± 0.026 |
| QAE++ full score [as designed: clean training set] | 0.651 ± 0.029 | 0.707 ± 0.045 | 0.802 ± 0.040 | 0.938 ± 0.009 | 0.972 ± 0.002 | 0.984 ± 0.004 |
| QAE++ fidelity only [as designed: clean training set] | 0.644 ± 0.032 | 0.747 ± 0.049 | 0.859 ± 0.023 | 0.909 ± 0.006 | 0.924 ± 0.013 | 0.931 ± 0.013 |
| QAE++ full score [poisoned training set] | 0.566 ± 0.027 | 0.683 ± 0.063 | 0.802 ± 0.030 | 0.951 ± 0.009 | 0.973 ± 0.004 | 0.981 ± 0.005 |
| QAE++ fidelity only [poisoned training set] | 0.625 ± 0.033 | 0.731 ± 0.046 | 0.850 ± 0.024 | 0.915 ± 0.014 | 0.926 ± 0.016 | 0.932 ± 0.017 |
| QAE++ full score [trusted set only] | 0.558 ± 0.050 | 0.643 ± 0.038 | 0.719 ± 0.018 | 0.869 ± 0.026 | 0.895 ± 0.020 | 0.936 ± 0.021 |
| QAE++ fidelity only [trusted set only] | 0.553 ± 0.048 | 0.635 ± 0.056 | 0.686 ± 0.058 | 0.740 ± 0.067 | 0.755 ± 0.054 | 0.761 ± 0.049 |
| QSentry-ICA (best d,K) | 0.565 ± 0.017 | 0.661 ± 0.040 | 0.735 ± 0.062 | 0.805 ± 0.050 | 0.787 ± 0.088 | 0.810 ± 0.052 |
| QSentry-PCA (best d,K) | 0.574 ± 0.035 | 0.642 ± 0.094 | 0.732 ± 0.029 | 0.789 ± 0.031 | 0.781 ± 0.032 | 0.769 ± 0.025 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.802.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y7> | +10.37 | +0.000 | +0.113 |
| <Y3> | +8.19 | +0.000 | +0.101 |
| <Y2Z3> | -6.29 | +0.000 | -0.046 |
| <Y5Z6> | -5.96 | +0.000 | -0.058 |
| <X2Y3> | +5.61 | +0.000 | +0.072 |
| <Z3X4> | +5.54 | -0.000 | +0.116 |
| <Y5X6> | +4.73 | +0.000 | +0.057 |
| <Y6X7> | -4.65 | +0.000 | -0.085 |
| <X4Y5> | -4.64 | +0.000 | -0.047 |
| <Z2Y3> | +4.27 | +0.000 | +0.053 |
| <X3Y4> | +4.20 | +0.000 | +0.055 |
| <X6Y7> | +4.09 | +0.000 | +0.062 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

