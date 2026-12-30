# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.827, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.937, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.501 | 0.496 | 0.560 | 0.636 | 0.769 | 0.901 |
| Shadow, input state, Z only + IF  [ablation] | 0.501 | 0.538 | 0.561 | 0.632 | 0.683 | 0.723 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.512 | 0.533 | 0.593 | 0.657 | 0.692 | 0.740 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 | 0.511 | 0.531 | 0.559 | 0.624 | 0.701 |
| Readout (Z, model output) + IF  [reference-set control] | 0.511 | 0.519 | 0.560 | 0.601 | 0.655 | 0.672 |
| QAE++ full score [as designed: clean training set] | 0.549 | 0.572 | 0.590 | 0.671 | 0.714 | 0.733 |
| QAE++ fidelity only [as designed: clean training set] | 0.577 | 0.659 | 0.749 | 0.802 | 0.818 | 0.822 |
| QAE++ full score [poisoned training set] | 0.545 | 0.562 | 0.565 | 0.668 | 0.709 | 0.727 |
| QAE++ fidelity only [poisoned training set] | 0.563 | 0.636 | 0.709 | 0.770 | 0.789 | 0.796 |
| QAE++ full score [trusted set only] | 0.569 | 0.610 | 0.653 | 0.715 | 0.742 | 0.756 |
| QAE++ fidelity only [trusted set only] | 0.601 | 0.687 | 0.767 | 0.801 | 0.812 | 0.818 |
| QSentry-ICA (best d,K) | 0.527 | 0.520 | 0.561 | 0.617 | 0.525 | 0.661 |
| QSentry-PCA (best d,K) | 0.504 | 0.491 | 0.533 | 0.552 | 0.555 | 0.559 |
| Spectral signature | 0.501 | 0.508 | 0.529 | 0.538 | 0.557 | 0.562 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.05 / 0.09 | 0.05 / 0.13 | 0.06 / 0.17 | 0.12 / 0.31 | 0.23 / 0.45 | 0.41 / 0.73 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.06 | 0.07 / 0.18 | 0.07 / 0.19 | 0.08 / 0.25 | 0.13 / 0.32 | 0.13 / 0.40 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.05 / 0.12 | 0.06 / 0.12 | 0.09 / 0.20 | 0.13 / 0.27 | 0.15 / 0.29 | 0.18 / 0.37 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.06 / 0.07 | 0.07 / 0.14 | 0.07 / 0.16 | 0.09 / 0.22 | 0.14 / 0.30 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.22 | 0.05 / 0.13 | 0.08 / 0.10 | 0.10 / 0.13 | 0.12 / 0.28 | 0.12 / 0.21 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.14 | 0.05 / 0.09 | 0.04 / 0.08 | 0.04 / 0.11 | 0.03 / 0.13 | 0.03 / 0.22 |
| QAE++ fidelity only [as designed: clean training set] | 0.10 / 0.18 | 0.12 / 0.30 | 0.15 / 0.40 | 0.16 / 0.44 | 0.15 / 0.44 | 0.16 / 0.46 |
| QAE++ full score [poisoned training set] | 0.06 / 0.07 | 0.05 / 0.10 | 0.03 / 0.09 | 0.03 / 0.09 | 0.02 / 0.10 | 0.03 / 0.19 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.14 | 0.11 / 0.22 | 0.12 / 0.33 | 0.14 / 0.37 | 0.13 / 0.40 | 0.13 / 0.38 |
| QAE++ full score [trusted set only] | 0.06 / 0.11 | 0.05 / 0.11 | 0.07 / 0.11 | 0.06 / 0.11 | 0.05 / 0.11 | 0.05 / 0.09 |
| QAE++ fidelity only [trusted set only] | 0.11 / 0.11 | 0.17 / 0.16 | 0.17 / 0.30 | 0.21 / 0.32 | 0.20 / 0.34 | 0.19 / 0.31 |
| QSentry-ICA (best d,K) | 0.05 / 0.48 | 0.05 / 0.47 | 0.07 / 0.50 | 0.16 / 0.48 | 0.06 / 0.47 | 0.20 / 0.51 |
| QSentry-PCA (best d,K) | 0.05 / 0.46 | 0.06 / 0.45 | 0.07 / 0.47 | 0.10 / 0.49 | 0.11 / 0.48 | 0.10 / 0.48 |
| Spectral signature | 0.05 / 0.50 | 0.06 / 0.51 | 0.06 / 0.52 | 0.09 / 0.52 | 0.10 / 0.52 | 0.10 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.539 ± 0.039 | 0.609 ± 0.053 | 0.837 ± 0.044 | 0.926 ± 0.030 | 0.971 ± 0.024 | 0.980 ± 0.006 |
| Shadow, input state, Z only + IF  [ablation] | 0.563 ± 0.034 | 0.652 ± 0.025 | 0.814 ± 0.036 | 0.918 ± 0.024 | 0.947 ± 0.017 | 0.963 ± 0.007 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.555 ± 0.110 | 0.650 ± 0.050 | 0.821 ± 0.036 | 0.896 ± 0.014 | 0.938 ± 0.009 | 0.954 ± 0.006 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.538 ± 0.070 | 0.562 ± 0.075 | 0.608 ± 0.054 | 0.766 ± 0.050 | 0.884 ± 0.035 | 0.946 ± 0.014 |
| Readout (Z, model output) + IF  [reference-set control] | 0.484 ± 0.067 | 0.627 ± 0.046 | 0.709 ± 0.055 | 0.835 ± 0.036 | 0.886 ± 0.034 | 0.913 ± 0.028 |
| QAE++ full score [as designed: clean training set] | 0.609 ± 0.074 | 0.685 ± 0.051 | 0.773 ± 0.025 | 0.909 ± 0.013 | 0.974 ± 0.005 | 0.983 ± 0.004 |
| QAE++ fidelity only [as designed: clean training set] | 0.597 ± 0.059 | 0.698 ± 0.056 | 0.814 ± 0.045 | 0.850 ± 0.052 | 0.859 ± 0.043 | 0.866 ± 0.036 |
| QAE++ full score [poisoned training set] | 0.575 ± 0.041 | 0.680 ± 0.044 | 0.823 ± 0.024 | 0.937 ± 0.014 | 0.984 ± 0.004 | 0.991 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.603 ± 0.056 | 0.712 ± 0.059 | 0.804 ± 0.058 | 0.866 ± 0.028 | 0.872 ± 0.030 | 0.874 ± 0.029 |
| QAE++ full score [trusted set only] | 0.632 ± 0.041 | 0.678 ± 0.038 | 0.814 ± 0.017 | 0.907 ± 0.011 | 0.935 ± 0.007 | 0.945 ± 0.005 |
| QAE++ fidelity only [trusted set only] | 0.654 ± 0.065 | 0.772 ± 0.045 | 0.863 ± 0.039 | 0.903 ± 0.012 | 0.916 ± 0.007 | 0.919 ± 0.008 |
| QSentry-ICA (best d,K) | 0.603 ± 0.071 | 0.620 ± 0.043 | 0.667 ± 0.100 | 0.811 ± 0.098 | 0.913 ± 0.076 | 0.930 ± 0.019 |
| QSentry-PCA (best d,K) | 0.549 ± 0.053 | 0.605 ± 0.058 | 0.670 ± 0.038 | 0.771 ± 0.117 | 0.817 ± 0.021 | 0.823 ± 0.020 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.933.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +3.82 | -0.000 | +0.159 |
| <X1Z2> | +2.83 | +0.051 | +0.204 |
| <Z7> | -2.19 | +0.002 | -0.172 |
| <Z7X0> | -2.08 | +0.001 | -0.078 |
| <Z7Z0> | +1.44 | +0.002 | +0.095 |
| <Z1X2> | +1.43 | +0.003 | +0.115 |
| <Z0X1> | +1.39 | -0.053 | +0.029 |
| <X2Z3> | -1.28 | +0.009 | -0.038 |
| <X6Z7> | -1.13 | +0.004 | -0.062 |
| <X7> | -1.12 | +0.818 | +0.742 |
| <X3> | -0.98 | +0.847 | +0.800 |
| <Z4X5> | -0.93 | -0.031 | -0.078 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

