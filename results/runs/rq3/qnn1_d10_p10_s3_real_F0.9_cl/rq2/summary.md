# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.794, "acc_original": 0.99}, "6": {"acc_reconstruction": 0.938, "acc_original": 0.99}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.99}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.500 | 0.524 | 0.548 | 0.582 | 0.664 | 0.852 |
| Shadow, input state, Z only + IF  [ablation] | 0.498 | 0.526 | 0.580 | 0.668 | 0.762 | 0.785 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.496 | 0.516 | 0.605 | 0.693 | 0.753 | 0.785 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 | 0.519 | 0.516 | 0.543 | 0.628 | 0.679 |
| Readout (Z, model output) + IF  [reference-set control] | 0.503 | 0.531 | 0.537 | 0.587 | 0.666 | 0.678 |
| QAE++ full score [as designed: clean training set] | 0.534 | 0.546 | 0.570 | 0.646 | 0.689 | 0.704 |
| QAE++ fidelity only [as designed: clean training set] | 0.555 | 0.624 | 0.689 | 0.734 | 0.752 | 0.759 |
| QAE++ full score [poisoned training set] | 0.545 | 0.550 | 0.560 | 0.584 | 0.604 | 0.614 |
| QAE++ fidelity only [poisoned training set] | 0.551 | 0.596 | 0.636 | 0.657 | 0.662 | 0.664 |
| QAE++ full score [trusted set only] | 0.537 | 0.549 | 0.576 | 0.646 | 0.684 | 0.694 |
| QAE++ fidelity only [trusted set only] | 0.552 | 0.621 | 0.688 | 0.729 | 0.748 | 0.751 |
| QSentry-ICA (best d,K) | 0.539 | 0.556 | 0.611 | 0.521 | 0.647 | 0.474 |
| QSentry-PCA (best d,K) | 0.504 | 0.500 | 0.475 | 0.451 | 0.702 | 0.703 |
| Spectral signature | 0.507 | 0.514 | 0.499 | 0.499 | 0.500 | 0.497 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.05 / 0.12 | 0.05 / 0.14 | 0.07 / 0.14 | 0.08 / 0.21 | 0.14 / 0.31 | 0.30 / 0.51 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.06 | 0.05 / 0.17 | 0.07 / 0.14 | 0.10 / 0.23 | 0.12 / 0.29 | 0.15 / 0.40 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.04 / 0.04 | 0.05 / 0.06 | 0.11 / 0.22 | 0.15 / 0.27 | 0.18 / 0.39 | 0.17 / 0.44 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.11 | 0.06 / 0.18 | 0.06 / 0.05 | 0.07 / 0.10 | 0.09 / 0.28 | 0.10 / 0.24 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.11 | 0.07 / 0.17 | 0.06 / 0.11 | 0.06 / 0.18 | 0.10 / 0.23 | 0.08 / 0.17 |
| QAE++ full score [as designed: clean training set] | 0.04 / 0.13 | 0.04 / 0.10 | 0.04 / 0.06 | 0.03 / 0.10 | 0.03 / 0.27 | 0.03 / 0.35 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.17 | 0.10 / 0.15 | 0.15 / 0.27 | 0.16 / 0.32 | 0.16 / 0.35 | 0.16 / 0.40 |
| QAE++ full score [poisoned training set] | 0.06 / 0.18 | 0.05 / 0.09 | 0.05 / 0.08 | 0.02 / 0.18 | 0.02 / 0.23 | 0.02 / 0.24 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.06 | 0.08 / 0.13 | 0.10 / 0.21 | 0.11 / 0.27 | 0.11 / 0.30 | 0.12 / 0.29 |
| QAE++ full score [trusted set only] | 0.05 / 0.13 | 0.05 / 0.18 | 0.04 / 0.10 | 0.03 / 0.07 | 0.03 / 0.20 | 0.03 / 0.26 |
| QAE++ fidelity only [trusted set only] | 0.09 / 0.18 | 0.11 / 0.15 | 0.14 / 0.33 | 0.16 / 0.44 | 0.17 / 0.41 | 0.18 / 0.39 |
| QSentry-ICA (best d,K) | 0.07 / 0.48 | 0.08 / 0.50 | 0.11 / 0.55 | 0.05 / 0.47 | 0.14 / 0.56 | 0.04 / 0.41 |
| QSentry-PCA (best d,K) | 0.05 / 0.46 | 0.05 / 0.46 | 0.05 / 0.44 | 0.04 / 0.41 | 0.14 / 0.52 | 0.16 / 0.51 |
| Spectral signature | 0.05 / 0.50 | 0.06 / 0.51 | 0.05 / 0.50 | 0.05 / 0.50 | 0.06 / 0.50 | 0.06 / 0.50 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.480 ± 0.022 | 0.544 ± 0.050 | 0.681 ± 0.041 | 0.811 ± 0.035 | 0.908 ± 0.020 | 0.971 ± 0.011 |
| Shadow, input state, Z only + IF  [ablation] | 0.518 ± 0.053 | 0.571 ± 0.029 | 0.725 ± 0.056 | 0.821 ± 0.017 | 0.892 ± 0.031 | 0.914 ± 0.023 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.551 ± 0.029 | 0.632 ± 0.048 | 0.818 ± 0.049 | 0.893 ± 0.027 | 0.930 ± 0.018 | 0.970 ± 0.017 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.448 ± 0.014 | 0.487 ± 0.056 | 0.551 ± 0.055 | 0.621 ± 0.048 | 0.758 ± 0.060 | 0.883 ± 0.013 |
| Readout (Z, model output) + IF  [reference-set control] | 0.496 ± 0.065 | 0.470 ± 0.043 | 0.595 ± 0.063 | 0.798 ± 0.034 | 0.830 ± 0.045 | 0.885 ± 0.017 |
| QAE++ full score [as designed: clean training set] | 0.576 ± 0.048 | 0.673 ± 0.066 | 0.782 ± 0.032 | 0.892 ± 0.015 | 0.956 ± 0.016 | 0.966 ± 0.008 |
| QAE++ fidelity only [as designed: clean training set] | 0.572 ± 0.047 | 0.701 ± 0.042 | 0.795 ± 0.027 | 0.859 ± 0.021 | 0.870 ± 0.018 | 0.879 ± 0.016 |
| QAE++ full score [poisoned training set] | 0.574 ± 0.034 | 0.614 ± 0.058 | 0.700 ± 0.029 | 0.893 ± 0.023 | 0.930 ± 0.016 | 0.936 ± 0.008 |
| QAE++ fidelity only [poisoned training set] | 0.579 ± 0.042 | 0.669 ± 0.038 | 0.757 ± 0.034 | 0.784 ± 0.022 | 0.798 ± 0.014 | 0.798 ± 0.017 |
| QAE++ full score [trusted set only] | 0.574 ± 0.022 | 0.678 ± 0.042 | 0.757 ± 0.059 | 0.935 ± 0.012 | 0.961 ± 0.007 | 0.969 ± 0.008 |
| QAE++ fidelity only [trusted set only] | 0.598 ± 0.050 | 0.721 ± 0.054 | 0.823 ± 0.019 | 0.883 ± 0.008 | 0.893 ± 0.012 | 0.894 ± 0.014 |
| QSentry-ICA (best d,K) | 0.602 ± 0.043 | 0.608 ± 0.024 | 0.743 ± 0.038 | 0.801 ± 0.057 | 0.841 ± 0.057 | 0.792 ± 0.107 |
| QSentry-PCA (best d,K) | 0.588 ± 0.085 | 0.471 ± 0.139 | 0.705 ± 0.036 | 0.520 ± 0.056 | 0.762 ± 0.032 | 0.787 ± 0.029 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.960.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3> | -2.41 | +0.011 | -0.118 |
| <X6Z7> | -1.71 | +0.004 | -0.063 |
| <Z7X0> | +1.70 | +0.001 | +0.074 |
| <Z7> | -1.37 | +0.001 | -0.103 |
| <Z0> | +1.17 | -0.039 | +0.051 |
| <Z5X6> | -1.05 | +0.015 | -0.071 |
| <X1Z2> | -1.04 | +0.050 | -0.010 |
| <Z2X3> | +0.99 | +0.075 | +0.181 |
| <X7Z0> | +0.94 | -0.027 | +0.057 |
| <Y3Y4> | +0.85 | +0.022 | +0.052 |
| <X3> | -0.84 | +0.848 | +0.807 |
| <X5X6> | +0.79 | +0.176 | +0.272 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

