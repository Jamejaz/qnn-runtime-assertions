# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.609, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.757, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.839, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.547 | 0.650 | 0.798 | 0.975 | 0.998 | 0.973 |
| Shadow, input state, Z only + IF  [ablation] | 0.548 | 0.673 | 0.785 | 0.903 | 0.903 | 0.913 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.577 | 0.689 | 0.878 | 0.983 | 0.998 | 0.931 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.498 | 0.517 | 0.614 | 0.817 | 0.930 | 0.974 |
| Readout (Z, model output) + IF  [reference-set control] | 0.501 | 0.564 | 0.673 | 0.808 | 0.866 | 0.886 |
| QAE++ full score [as designed: clean training set] | 0.626 | 0.677 | 0.725 | 0.802 | 0.841 | 0.860 |
| QAE++ fidelity only [as designed: clean training set] | 0.649 | 0.735 | 0.785 | 0.809 | 0.813 | 0.815 |
| QAE++ full score [poisoned training set] | 0.620 | 0.662 | 0.701 | 0.771 | 0.825 | 0.853 |
| QAE++ fidelity only [poisoned training set] | 0.646 | 0.728 | 0.773 | 0.794 | 0.800 | 0.801 |
| QAE++ full score [trusted set only] | 0.588 | 0.643 | 0.714 | 0.804 | 0.836 | 0.843 |
| QAE++ fidelity only [trusted set only] | 0.607 | 0.704 | 0.775 | 0.820 | 0.832 | 0.837 |
| QSentry-ICA (best d,K) | 0.554 | 0.567 | 0.720 | 0.714 | 0.722 | 0.710 |
| QSentry-PCA (best d,K) | 0.463 | 0.572 | 0.626 | 0.666 | 0.686 | 0.693 |
| Spectral signature | 0.504 | 0.540 | 0.579 | 0.605 | 0.633 | 0.650 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.13 | 0.13 / 0.31 | 0.34 / 0.57 | 0.87 / 0.87 | 1.00 / 0.90 | 0.84 / 0.85 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.10 | 0.20 / 0.39 | 0.33 / 0.48 | 0.57 / 0.74 | 0.52 / 0.73 | 0.57 / 0.71 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.11 / 0.15 | 0.20 / 0.31 | 0.52 / 0.65 | 0.91 / 0.89 | 1.00 / 0.92 | 0.61 / 0.77 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.07 | 0.06 / 0.15 | 0.11 / 0.19 | 0.34 / 0.48 | 0.62 / 0.69 | 0.85 / 0.87 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.11 | 0.08 / 0.17 | 0.18 / 0.28 | 0.34 / 0.60 | 0.45 / 0.64 | 0.47 / 0.60 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.12 | 0.08 / 0.18 | 0.11 / 0.14 | 0.17 / 0.48 | 0.29 / 0.67 | 0.45 / 0.70 |
| QAE++ fidelity only [as designed: clean training set] | 0.16 / 0.19 | 0.25 / 0.35 | 0.30 / 0.39 | 0.36 / 0.56 | 0.39 / 0.56 | 0.39 / 0.59 |
| QAE++ full score [poisoned training set] | 0.08 / 0.15 | 0.07 / 0.15 | 0.10 / 0.15 | 0.15 / 0.32 | 0.20 / 0.46 | 0.26 / 0.60 |
| QAE++ fidelity only [poisoned training set] | 0.16 / 0.20 | 0.24 / 0.41 | 0.31 / 0.46 | 0.35 / 0.55 | 0.38 / 0.58 | 0.38 / 0.57 |
| QAE++ full score [trusted set only] | 0.06 / 0.09 | 0.07 / 0.13 | 0.08 / 0.16 | 0.18 / 0.43 | 0.24 / 0.64 | 0.26 / 0.57 |
| QAE++ fidelity only [trusted set only] | 0.16 / 0.25 | 0.23 / 0.40 | 0.32 / 0.54 | 0.39 / 0.57 | 0.43 / 0.62 | 0.43 / 0.62 |
| QSentry-ICA (best d,K) | 0.06 / 0.42 | 0.07 / 0.43 | 0.17 / 0.54 | 0.21 / 0.54 | 0.22 / 0.55 | 0.24 / 0.57 |
| QSentry-PCA (best d,K) | 0.04 / 0.35 | 0.09 / 0.42 | 0.16 / 0.45 | 0.20 / 0.48 | 0.20 / 0.50 | 0.21 / 0.51 |
| Spectral signature | 0.06 / 0.36 | 0.08 / 0.39 | 0.12 / 0.42 | 0.17 / 0.45 | 0.21 / 0.46 | 0.22 / 0.46 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.540 ± 0.041 | 0.690 ± 0.047 | 0.812 ± 0.040 | 0.979 ± 0.008 | 0.999 ± 0.001 | 0.979 ± 0.009 |
| Shadow, input state, Z only + IF  [ablation] | 0.535 ± 0.088 | 0.657 ± 0.067 | 0.806 ± 0.039 | 0.915 ± 0.033 | 0.911 ± 0.027 | 0.918 ± 0.023 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.575 ± 0.080 | 0.692 ± 0.079 | 0.887 ± 0.032 | 0.977 ± 0.011 | 0.998 ± 0.001 | 0.939 ± 0.006 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.574 ± 0.064 | 0.530 ± 0.067 | 0.631 ± 0.072 | 0.821 ± 0.032 | 0.940 ± 0.018 | 0.972 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.528 ± 0.053 | 0.579 ± 0.059 | 0.679 ± 0.076 | 0.836 ± 0.049 | 0.860 ± 0.043 | 0.878 ± 0.022 |
| QAE++ full score [as designed: clean training set] | 0.624 ± 0.076 | 0.649 ± 0.055 | 0.719 ± 0.071 | 0.799 ± 0.040 | 0.842 ± 0.057 | 0.857 ± 0.051 |
| QAE++ fidelity only [as designed: clean training set] | 0.641 ± 0.066 | 0.728 ± 0.079 | 0.794 ± 0.090 | 0.809 ± 0.063 | 0.811 ± 0.075 | 0.813 ± 0.072 |
| QAE++ full score [poisoned training set] | 0.647 ± 0.064 | 0.599 ± 0.054 | 0.690 ± 0.085 | 0.788 ± 0.054 | 0.852 ± 0.028 | 0.869 ± 0.035 |
| QAE++ fidelity only [poisoned training set] | 0.646 ± 0.048 | 0.723 ± 0.076 | 0.787 ± 0.078 | 0.802 ± 0.070 | 0.808 ± 0.075 | 0.808 ± 0.077 |
| QAE++ full score [trusted set only] | 0.605 ± 0.044 | 0.597 ± 0.049 | 0.670 ± 0.080 | 0.773 ± 0.042 | 0.838 ± 0.051 | 0.837 ± 0.047 |
| QAE++ fidelity only [trusted set only] | 0.603 ± 0.038 | 0.682 ± 0.059 | 0.753 ± 0.064 | 0.796 ± 0.067 | 0.820 ± 0.056 | 0.822 ± 0.059 |
| QSentry-ICA (best d,K) | 0.603 ± 0.029 | 0.610 ± 0.049 | 0.706 ± 0.085 | 0.756 ± 0.181 | 0.674 ± 0.041 | 0.685 ± 0.073 |
| QSentry-PCA (best d,K) | 0.543 ± 0.025 | 0.619 ± 0.043 | 0.660 ± 0.063 | 0.668 ± 0.110 | 0.662 ± 0.094 | 0.687 ± 0.066 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.994.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +6.64 | +0.000 | +0.092 |
| <Y5Z6> | -6.17 | +0.000 | -0.180 |
| <Z4Y5> | +5.15 | +0.000 | +0.180 |
| <X2Y3> | +4.51 | +0.000 | +0.098 |
| <Y2X3> | -4.22 | +0.000 | -0.149 |
| <X7Y0> | -4.12 | +0.000 | -0.091 |
| <Y0> | -3.87 | +0.000 | -0.080 |
| <Y2> | -3.85 | +0.000 | -0.130 |
| <Y1> | -3.63 | +0.000 | -0.115 |
| <Z3Y4> | +3.51 | +0.000 | +0.067 |
| <Z3X4> | +2.85 | -0.001 | +0.066 |
| <Y0X1> | +2.58 | +0.000 | +0.072 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

