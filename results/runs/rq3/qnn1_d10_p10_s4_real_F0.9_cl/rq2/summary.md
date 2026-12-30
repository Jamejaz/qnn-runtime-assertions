# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.684, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.873, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.985, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.496 | 0.526 | 0.537 | 0.632 | 0.685 | 0.871 |
| Shadow, input state, Z only + IF  [ablation] | 0.493 | 0.528 | 0.604 | 0.662 | 0.757 | 0.825 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.489 | 0.526 | 0.590 | 0.691 | 0.758 | 0.742 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 | 0.500 | 0.492 | 0.522 | 0.559 | 0.617 |
| Readout (Z, model output) + IF  [reference-set control] | 0.507 | 0.523 | 0.515 | 0.561 | 0.579 | 0.600 |
| QAE++ full score [as designed: clean training set] | 0.543 | 0.559 | 0.565 | 0.603 | 0.629 | 0.639 |
| QAE++ fidelity only [as designed: clean training set] | 0.551 | 0.605 | 0.659 | 0.686 | 0.691 | 0.696 |
| QAE++ full score [poisoned training set] | 0.518 | 0.536 | 0.555 | 0.570 | 0.587 | 0.600 |
| QAE++ fidelity only [poisoned training set] | 0.540 | 0.583 | 0.635 | 0.647 | 0.651 | 0.659 |
| QAE++ full score [trusted set only] | 0.548 | 0.591 | 0.637 | 0.700 | 0.737 | 0.747 |
| QAE++ fidelity only [trusted set only] | 0.574 | 0.657 | 0.736 | 0.781 | 0.796 | 0.798 |
| QSentry-ICA (best d,K) | 0.536 | 0.497 | 0.439 | 0.684 | 0.688 | 0.717 |
| QSentry-PCA (best d,K) | 0.513 | 0.477 | 0.417 | 0.393 | 0.383 | 0.382 |
| Spectral signature | 0.512 | 0.507 | 0.486 | 0.493 | 0.490 | 0.486 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.05 / 0.07 | 0.06 / 0.18 | 0.06 / 0.17 | 0.12 / 0.29 | 0.15 / 0.26 | 0.34 / 0.66 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.07 | 0.06 / 0.15 | 0.11 / 0.18 | 0.14 / 0.32 | 0.17 / 0.38 | 0.25 / 0.58 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.04 / 0.10 | 0.07 / 0.12 | 0.11 / 0.23 | 0.16 / 0.35 | 0.19 / 0.41 | 0.17 / 0.38 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.05 / 0.08 | 0.05 / 0.05 | 0.05 / 0.10 | 0.07 / 0.17 | 0.10 / 0.22 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.06 / 0.12 | 0.06 / 0.13 | 0.08 / 0.14 | 0.09 / 0.12 | 0.09 / 0.22 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.12 | 0.05 / 0.16 | 0.04 / 0.13 | 0.03 / 0.06 | 0.03 / 0.06 | 0.03 / 0.08 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.08 | 0.11 / 0.18 | 0.12 / 0.22 | 0.14 / 0.18 | 0.13 / 0.20 | 0.13 / 0.21 |
| QAE++ full score [poisoned training set] | 0.05 / 0.04 | 0.05 / 0.15 | 0.05 / 0.09 | 0.03 / 0.09 | 0.03 / 0.06 | 0.04 / 0.08 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.08 | 0.10 / 0.15 | 0.11 / 0.19 | 0.12 / 0.16 | 0.12 / 0.18 | 0.12 / 0.16 |
| QAE++ full score [trusted set only] | 0.05 / 0.07 | 0.05 / 0.11 | 0.04 / 0.10 | 0.03 / 0.07 | 0.04 / 0.04 | 0.04 / 0.06 |
| QAE++ fidelity only [trusted set only] | 0.11 / 0.21 | 0.14 / 0.21 | 0.18 / 0.26 | 0.17 / 0.27 | 0.17 / 0.34 | 0.16 / 0.27 |
| QSentry-ICA (best d,K) | 0.06 / 0.48 | 0.05 / 0.45 | 0.02 / 0.40 | 0.15 / 0.52 | 0.17 / 0.55 | 0.19 / 0.56 |
| QSentry-PCA (best d,K) | 0.06 / 0.47 | 0.05 / 0.44 | 0.02 / 0.37 | 0.01 / 0.35 | 0.01 / 0.34 | 0.01 / 0.34 |
| Spectral signature | 0.05 / 0.51 | 0.05 / 0.51 | 0.04 / 0.50 | 0.03 / 0.51 | 0.03 / 0.50 | 0.03 / 0.50 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.599 ± 0.067 | 0.685 ± 0.050 | 0.715 ± 0.027 | 0.857 ± 0.038 | 0.915 ± 0.022 | 0.989 ± 0.004 |
| Shadow, input state, Z only + IF  [ablation] | 0.582 ± 0.052 | 0.644 ± 0.061 | 0.807 ± 0.042 | 0.932 ± 0.014 | 0.938 ± 0.016 | 0.959 ± 0.009 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.560 ± 0.059 | 0.632 ± 0.050 | 0.809 ± 0.013 | 0.919 ± 0.013 | 0.928 ± 0.007 | 0.972 ± 0.008 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.578 ± 0.038 | 0.496 ± 0.089 | 0.532 ± 0.075 | 0.639 ± 0.022 | 0.862 ± 0.013 | 0.894 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 ± 0.058 | 0.561 ± 0.018 | 0.579 ± 0.045 | 0.823 ± 0.024 | 0.890 ± 0.022 | 0.888 ± 0.016 |
| QAE++ full score [as designed: clean training set] | 0.514 ± 0.037 | 0.517 ± 0.049 | 0.662 ± 0.043 | 0.854 ± 0.030 | 0.925 ± 0.021 | 0.954 ± 0.010 |
| QAE++ fidelity only [as designed: clean training set] | 0.488 ± 0.042 | 0.495 ± 0.045 | 0.534 ± 0.034 | 0.612 ± 0.019 | 0.623 ± 0.013 | 0.627 ± 0.012 |
| QAE++ full score [poisoned training set] | 0.478 ± 0.030 | 0.500 ± 0.020 | 0.623 ± 0.040 | 0.849 ± 0.033 | 0.906 ± 0.027 | 0.936 ± 0.012 |
| QAE++ fidelity only [poisoned training set] | 0.476 ± 0.042 | 0.470 ± 0.045 | 0.502 ± 0.036 | 0.581 ± 0.022 | 0.580 ± 0.012 | 0.590 ± 0.016 |
| QAE++ full score [trusted set only] | 0.542 ± 0.033 | 0.592 ± 0.053 | 0.762 ± 0.042 | 0.908 ± 0.015 | 0.949 ± 0.014 | 0.971 ± 0.005 |
| QAE++ fidelity only [trusted set only] | 0.523 ± 0.044 | 0.568 ± 0.045 | 0.663 ± 0.044 | 0.739 ± 0.022 | 0.758 ± 0.020 | 0.770 ± 0.018 |
| QSentry-ICA (best d,K) | 0.566 ± 0.065 | 0.574 ± 0.069 | 0.730 ± 0.064 | 0.847 ± 0.038 | 0.859 ± 0.022 | 0.904 ± 0.038 |
| QSentry-PCA (best d,K) | 0.510 ± 0.094 | 0.594 ± 0.078 | 0.639 ± 0.076 | 0.740 ± 0.079 | 0.746 ± 0.054 | 0.807 ± 0.048 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.975.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3> | -2.51 | +0.012 | -0.131 |
| <Z3X4> | -2.19 | -0.001 | -0.052 |
| <Z4X5> | -2.00 | -0.031 | -0.132 |
| <Z7X0> | +1.80 | +0.001 | +0.067 |
| <Z3Z4> | +1.77 | +0.016 | +0.117 |
| <X2Z3> | -1.61 | +0.009 | -0.054 |
| <Y3Y4> | -1.51 | +0.022 | -0.036 |
| <Z0> | +1.08 | -0.039 | +0.041 |
| <Z0X1> | +0.96 | -0.053 | +0.008 |
| <X3> | -0.88 | +0.848 | +0.806 |
| <Z4> | -0.76 | -0.041 | -0.104 |
| <X0Z1> | +0.75 | -0.106 | -0.002 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

