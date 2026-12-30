# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.595, "acc_original": 0.962}, "6": {"acc_reconstruction": 0.766, "acc_original": 0.962}, "7": {"acc_reconstruction": 0.786, "acc_original": 0.962}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.546 | 0.628 | 0.764 | 0.895 | 0.929 | 0.972 |
| Shadow, input state, Z only + IF  [ablation] | 0.568 | 0.705 | 0.818 | 0.926 | 0.929 | 0.925 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.578 | 0.676 | 0.820 | 0.907 | 0.945 | 0.948 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.510 | 0.536 | 0.602 | 0.826 | 0.933 | 0.973 |
| Readout (Z, model output) + IF  [reference-set control] | 0.502 | 0.550 | 0.676 | 0.816 | 0.890 | 0.915 |
| QAE++ full score [as designed: clean training set] | 0.589 | 0.612 | 0.638 | 0.685 | 0.708 | 0.708 |
| QAE++ fidelity only [as designed: clean training set] | 0.599 | 0.648 | 0.681 | 0.691 | 0.696 | 0.697 |
| QAE++ full score [poisoned training set] | 0.583 | 0.610 | 0.661 | 0.755 | 0.838 | 0.878 |
| QAE++ fidelity only [poisoned training set] | 0.590 | 0.634 | 0.651 | 0.668 | 0.671 | 0.672 |
| QAE++ full score [trusted set only] | 0.555 | 0.576 | 0.628 | 0.729 | 0.796 | 0.829 |
| QAE++ fidelity only [trusted set only] | 0.561 | 0.607 | 0.647 | 0.666 | 0.669 | 0.671 |
| QSentry-ICA (best d,K) | 0.543 | 0.566 | 0.649 | 0.775 | 0.746 | 0.761 |
| QSentry-PCA (best d,K) | 0.477 | 0.601 | 0.633 | 0.696 | 0.705 | 0.709 |
| Spectral signature | 0.492 | 0.533 | 0.566 | 0.622 | 0.642 | 0.658 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.13 | 0.12 / 0.27 | 0.29 / 0.51 | 0.53 / 0.64 | 0.65 / 0.77 | 0.84 / 0.85 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.22 / 0.44 | 0.39 / 0.55 | 0.67 / 0.78 | 0.64 / 0.78 | 0.63 / 0.75 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.11 / 0.16 | 0.18 / 0.29 | 0.38 / 0.53 | 0.58 / 0.60 | 0.71 / 0.79 | 0.67 / 0.80 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.15 | 0.07 / 0.14 | 0.11 / 0.19 | 0.38 / 0.47 | 0.65 / 0.76 | 0.85 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.16 | 0.07 / 0.10 | 0.17 / 0.31 | 0.35 / 0.55 | 0.51 / 0.68 | 0.59 / 0.74 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.09 | 0.07 / 0.15 | 0.08 / 0.15 | 0.11 / 0.16 | 0.13 / 0.27 | 0.16 / 0.33 |
| QAE++ fidelity only [as designed: clean training set] | 0.12 / 0.15 | 0.18 / 0.26 | 0.21 / 0.28 | 0.25 / 0.44 | 0.27 / 0.45 | 0.27 / 0.48 |
| QAE++ full score [poisoned training set] | 0.07 / 0.12 | 0.07 / 0.16 | 0.10 / 0.29 | 0.16 / 0.23 | 0.30 / 0.52 | 0.45 / 0.69 |
| QAE++ fidelity only [poisoned training set] | 0.12 / 0.15 | 0.16 / 0.31 | 0.19 / 0.32 | 0.25 / 0.45 | 0.26 / 0.45 | 0.26 / 0.47 |
| QAE++ full score [trusted set only] | 0.06 / 0.09 | 0.07 / 0.11 | 0.07 / 0.10 | 0.13 / 0.27 | 0.29 / 0.51 | 0.44 / 0.59 |
| QAE++ fidelity only [trusted set only] | 0.12 / 0.19 | 0.16 / 0.30 | 0.22 / 0.40 | 0.25 / 0.43 | 0.26 / 0.48 | 0.26 / 0.47 |
| QSentry-ICA (best d,K) | 0.06 / 0.40 | 0.06 / 0.42 | 0.16 / 0.47 | 0.13 / 0.60 | 0.11 / 0.58 | 0.13 / 0.59 |
| QSentry-PCA (best d,K) | 0.04 / 0.36 | 0.09 / 0.44 | 0.08 / 0.48 | 0.08 / 0.54 | 0.06 / 0.54 | 0.05 / 0.56 |
| Spectral signature | 0.04 / 0.35 | 0.07 / 0.38 | 0.10 / 0.41 | 0.14 / 0.46 | 0.16 / 0.47 | 0.18 / 0.48 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.588 ± 0.053 | 0.659 ± 0.065 | 0.784 ± 0.067 | 0.896 ± 0.016 | 0.943 ± 0.023 | 0.976 ± 0.013 |
| Shadow, input state, Z only + IF  [ablation] | 0.574 ± 0.083 | 0.700 ± 0.072 | 0.805 ± 0.075 | 0.919 ± 0.038 | 0.926 ± 0.035 | 0.914 ± 0.036 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.610 ± 0.047 | 0.684 ± 0.050 | 0.822 ± 0.068 | 0.919 ± 0.039 | 0.954 ± 0.023 | 0.957 ± 0.021 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.487 ± 0.121 | 0.574 ± 0.091 | 0.636 ± 0.075 | 0.851 ± 0.021 | 0.935 ± 0.015 | 0.975 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.495 ± 0.049 | 0.538 ± 0.053 | 0.715 ± 0.042 | 0.797 ± 0.079 | 0.882 ± 0.060 | 0.918 ± 0.044 |
| QAE++ full score [as designed: clean training set] | 0.555 ± 0.057 | 0.572 ± 0.058 | 0.607 ± 0.086 | 0.640 ± 0.062 | 0.659 ± 0.045 | 0.655 ± 0.050 |
| QAE++ fidelity only [as designed: clean training set] | 0.567 ± 0.049 | 0.613 ± 0.060 | 0.639 ± 0.073 | 0.654 ± 0.072 | 0.642 ± 0.069 | 0.640 ± 0.070 |
| QAE++ full score [poisoned training set] | 0.542 ± 0.055 | 0.593 ± 0.076 | 0.680 ± 0.051 | 0.739 ± 0.052 | 0.854 ± 0.064 | 0.881 ± 0.034 |
| QAE++ fidelity only [poisoned training set] | 0.552 ± 0.056 | 0.598 ± 0.067 | 0.621 ± 0.073 | 0.603 ± 0.060 | 0.618 ± 0.061 | 0.616 ± 0.067 |
| QAE++ full score [trusted set only] | 0.534 ± 0.065 | 0.549 ± 0.042 | 0.607 ± 0.065 | 0.723 ± 0.027 | 0.797 ± 0.066 | 0.798 ± 0.054 |
| QAE++ fidelity only [trusted set only] | 0.538 ± 0.043 | 0.568 ± 0.065 | 0.603 ± 0.068 | 0.613 ± 0.040 | 0.614 ± 0.046 | 0.615 ± 0.049 |
| QSentry-ICA (best d,K) | 0.597 ± 0.062 | 0.571 ± 0.041 | 0.666 ± 0.070 | 0.746 ± 0.031 | 0.771 ± 0.071 | 0.759 ± 0.057 |
| QSentry-PCA (best d,K) | 0.585 ± 0.039 | 0.572 ± 0.048 | 0.682 ± 0.056 | 0.737 ± 0.045 | 0.750 ± 0.073 | 0.743 ± 0.066 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.991.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | +8.95 | +0.000 | +0.011 |
| <Y3> | -6.08 | +0.000 | -0.010 |
| <Y6Z7> | +5.02 | +0.000 | +0.012 |
| <Y2X3> | -4.30 | +0.000 | -0.028 |
| <Y2> | -4.08 | +0.000 | -0.028 |
| <Y1X2> | -3.88 | +0.000 | -0.020 |
| <Y1> | -2.76 | +0.000 | -0.035 |
| <X3Y4> | -2.68 | +0.000 | -0.002 |
| <X6Y7> | -2.62 | +0.000 | -0.007 |
| <Y4Z5> | -2.62 | +0.000 | -0.003 |
| <Y7X0> | -2.59 | +0.000 | -0.009 |
| <X0Y1> | -2.58 | +0.000 | -0.030 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

