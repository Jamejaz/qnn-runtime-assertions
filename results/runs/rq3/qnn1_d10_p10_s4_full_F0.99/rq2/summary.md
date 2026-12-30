# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.539, "acc_original": 0.964}, "6": {"acc_reconstruction": 0.748, "acc_original": 0.964}, "7": {"acc_reconstruction": 0.956, "acc_original": 0.964}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.564 | 0.646 | 0.795 | 0.883 | 0.951 | 0.982 |
| Shadow, input state, Z only + IF  [ablation] | 0.572 | 0.696 | 0.839 | 0.898 | 0.923 | 0.934 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.604 | 0.671 | 0.798 | 0.907 | 0.929 | 0.957 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.511 | 0.549 | 0.637 | 0.820 | 0.945 | 0.978 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 | 0.574 | 0.675 | 0.830 | 0.909 | 0.927 |
| QAE++ full score [as designed: clean training set] | 0.510 | 0.521 | 0.566 | 0.673 | 0.786 | 0.850 |
| QAE++ fidelity only [as designed: clean training set] | 0.499 | 0.505 | 0.503 | 0.500 | 0.502 | 0.502 |
| QAE++ full score [poisoned training set] | 0.509 | 0.519 | 0.562 | 0.673 | 0.780 | 0.842 |
| QAE++ fidelity only [poisoned training set] | 0.499 | 0.500 | 0.503 | 0.495 | 0.494 | 0.494 |
| QAE++ full score [trusted set only] | 0.584 | 0.621 | 0.664 | 0.776 | 0.872 | 0.915 |
| QAE++ fidelity only [trusted set only] | 0.595 | 0.675 | 0.715 | 0.733 | 0.742 | 0.745 |
| QSentry-ICA (best d,K) | 0.539 | 0.543 | 0.707 | 0.738 | 0.806 | 0.910 |
| QSentry-PCA (best d,K) | 0.511 | 0.537 | 0.587 | 0.655 | 0.700 | 0.750 |
| Spectral signature | 0.491 | 0.564 | 0.450 | 0.439 | 0.439 | 0.438 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.10 / 0.11 | 0.17 / 0.34 | 0.34 / 0.52 | 0.51 / 0.68 | 0.74 / 0.80 | 0.91 / 0.86 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.14 | 0.22 / 0.38 | 0.42 / 0.54 | 0.56 / 0.72 | 0.63 / 0.76 | 0.65 / 0.79 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.13 / 0.23 | 0.19 / 0.33 | 0.37 / 0.55 | 0.61 / 0.73 | 0.62 / 0.76 | 0.75 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.12 | 0.07 / 0.12 | 0.11 / 0.15 | 0.36 / 0.47 | 0.70 / 0.77 | 0.88 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.09 / 0.15 | 0.16 / 0.26 | 0.37 / 0.60 | 0.56 / 0.69 | 0.64 / 0.77 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.16 | 0.06 / 0.15 | 0.06 / 0.08 | 0.10 / 0.25 | 0.18 / 0.39 | 0.29 / 0.52 |
| QAE++ fidelity only [as designed: clean training set] | 0.06 / 0.05 | 0.06 / 0.09 | 0.05 / 0.09 | 0.05 / 0.07 | 0.05 / 0.08 | 0.05 / 0.08 |
| QAE++ full score [poisoned training set] | 0.05 / 0.10 | 0.06 / 0.17 | 0.06 / 0.10 | 0.09 / 0.14 | 0.18 / 0.22 | 0.24 / 0.45 |
| QAE++ fidelity only [poisoned training set] | 0.06 / 0.05 | 0.06 / 0.09 | 0.05 / 0.09 | 0.05 / 0.06 | 0.05 / 0.08 | 0.05 / 0.08 |
| QAE++ full score [trusted set only] | 0.06 / 0.17 | 0.06 / 0.12 | 0.08 / 0.12 | 0.15 / 0.31 | 0.31 / 0.35 | 0.47 / 0.65 |
| QAE++ fidelity only [trusted set only] | 0.14 / 0.26 | 0.23 / 0.33 | 0.30 / 0.42 | 0.33 / 0.45 | 0.34 / 0.48 | 0.35 / 0.47 |
| QSentry-ICA (best d,K) | 0.06 / 0.40 | 0.07 / 0.40 | 0.13 / 0.53 | 0.39 / 0.52 | 0.44 / 0.55 | 0.44 / 0.76 |
| QSentry-PCA (best d,K) | 0.04 / 0.38 | 0.07 / 0.39 | 0.20 / 0.42 | 0.35 / 0.47 | 0.37 / 0.50 | 0.39 / 0.52 |
| Spectral signature | 0.04 / 0.34 | 0.10 / 0.41 | 0.03 / 0.31 | 0.03 / 0.30 | 0.03 / 0.30 | 0.03 / 0.30 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.550 ± 0.051 | 0.709 ± 0.043 | 0.827 ± 0.049 | 0.887 ± 0.049 | 0.964 ± 0.017 | 0.984 ± 0.009 |
| Shadow, input state, Z only + IF  [ablation] | 0.575 ± 0.054 | 0.698 ± 0.022 | 0.850 ± 0.056 | 0.910 ± 0.026 | 0.926 ± 0.030 | 0.940 ± 0.031 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.619 ± 0.101 | 0.687 ± 0.043 | 0.815 ± 0.043 | 0.919 ± 0.043 | 0.947 ± 0.015 | 0.966 ± 0.020 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.491 ± 0.051 | 0.530 ± 0.070 | 0.613 ± 0.072 | 0.833 ± 0.050 | 0.948 ± 0.016 | 0.979 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.550 ± 0.077 | 0.613 ± 0.042 | 0.672 ± 0.044 | 0.811 ± 0.040 | 0.895 ± 0.033 | 0.919 ± 0.033 |
| QAE++ full score [as designed: clean training set] | 0.479 ± 0.066 | 0.536 ± 0.065 | 0.509 ± 0.098 | 0.703 ± 0.053 | 0.795 ± 0.037 | 0.891 ± 0.037 |
| QAE++ fidelity only [as designed: clean training set] | 0.484 ± 0.051 | 0.475 ± 0.083 | 0.432 ± 0.107 | 0.445 ± 0.114 | 0.425 ± 0.118 | 0.432 ± 0.112 |
| QAE++ full score [poisoned training set] | 0.480 ± 0.025 | 0.509 ± 0.065 | 0.547 ± 0.068 | 0.701 ± 0.089 | 0.788 ± 0.038 | 0.870 ± 0.029 |
| QAE++ fidelity only [poisoned training set] | 0.481 ± 0.049 | 0.475 ± 0.077 | 0.425 ± 0.104 | 0.426 ± 0.103 | 0.423 ± 0.103 | 0.422 ± 0.109 |
| QAE++ full score [trusted set only] | 0.570 ± 0.063 | 0.654 ± 0.052 | 0.700 ± 0.021 | 0.791 ± 0.032 | 0.890 ± 0.037 | 0.939 ± 0.030 |
| QAE++ fidelity only [trusted set only] | 0.602 ± 0.080 | 0.665 ± 0.107 | 0.695 ± 0.083 | 0.707 ± 0.096 | 0.709 ± 0.085 | 0.701 ± 0.092 |
| QSentry-ICA (best d,K) | 0.531 ± 0.032 | 0.578 ± 0.055 | 0.589 ± 0.062 | 0.635 ± 0.085 | 0.670 ± 0.064 | 0.702 ± 0.060 |
| QSentry-PCA (best d,K) | 0.538 ± 0.045 | 0.549 ± 0.029 | 0.529 ± 0.090 | 0.553 ± 0.053 | 0.622 ± 0.030 | 0.619 ± 0.054 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | -7.75 | +0.000 | -0.024 |
| <Y3> | +5.91 | +0.000 | +0.020 |
| <Y7> | -5.32 | +0.000 | -0.026 |
| <Z0Y1> | -4.30 | +0.000 | -0.013 |
| <Y6X7> | +2.78 | +0.000 | +0.029 |
| <Y0Z1> | -2.63 | +0.000 | -0.006 |
| <X2Y3> | +2.58 | +0.000 | +0.011 |
| <Y2> | +2.56 | +0.000 | +0.012 |
| <Z3X4> | -2.53 | -0.001 | -0.050 |
| <X6Y7> | -2.47 | +0.000 | -0.025 |
| <X1Y2> | +2.47 | +0.000 | +0.008 |
| <Y2Z3> | -2.46 | +0.000 | -0.007 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

