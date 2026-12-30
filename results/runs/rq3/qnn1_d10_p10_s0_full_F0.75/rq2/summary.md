# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.855, "acc_original": 0.985}, "6": {"acc_reconstruction": 0.77, "acc_original": 0.985}, "7": {"acc_reconstruction": 0.974, "acc_original": 0.985}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.570 | 0.698 | 0.908 | 0.988 | 0.999 | 0.997 |
| Shadow, input state, Z only + IF  [ablation] | 0.583 | 0.728 | 0.865 | 0.937 | 0.969 | 0.970 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.597 | 0.735 | 0.941 | 0.991 | 0.998 | 0.994 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.496 | 0.552 | 0.630 | 0.833 | 0.964 | 0.991 |
| Readout (Z, model output) + IF  [reference-set control] | 0.511 | 0.541 | 0.657 | 0.768 | 0.841 | 0.861 |
| QAE++ full score [as designed: clean training set] | 0.452 | 0.438 | 0.457 | 0.475 | 0.471 | 0.465 |
| QAE++ fidelity only [as designed: clean training set] | 0.454 | 0.433 | 0.422 | 0.421 | 0.420 | 0.420 |
| QAE++ full score [poisoned training set] | 0.546 | 0.567 | 0.586 | 0.639 | 0.673 | 0.686 |
| QAE++ fidelity only [poisoned training set] | 0.578 | 0.643 | 0.697 | 0.720 | 0.734 | 0.736 |
| QAE++ full score [trusted set only] | 0.590 | 0.623 | 0.679 | 0.763 | 0.797 | 0.812 |
| QAE++ fidelity only [trusted set only] | 0.617 | 0.728 | 0.803 | 0.843 | 0.855 | 0.859 |
| QSentry-ICA (best d,K) | 0.574 | 0.612 | 0.765 | 0.841 | 0.865 | 0.881 |
| QSentry-PCA (best d,K) | 0.538 | 0.613 | 0.747 | 0.812 | 0.836 | 0.848 |
| Spectral signature | 0.483 | 0.533 | 0.623 | 0.668 | 0.691 | 0.705 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.17 | 0.20 / 0.35 | 0.59 / 0.71 | 0.94 / 0.91 | 1.00 / 0.93 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.13 | 0.27 / 0.42 | 0.45 / 0.62 | 0.66 / 0.78 | 0.82 / 0.86 | 0.82 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.11 / 0.18 | 0.25 / 0.33 | 0.72 / 0.78 | 0.96 / 0.92 | 0.99 / 0.92 | 0.99 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.11 | 0.07 / 0.20 | 0.12 / 0.30 | 0.38 / 0.57 | 0.80 / 0.84 | 0.97 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.04 / 0.06 | 0.06 / 0.11 | 0.15 / 0.23 | 0.29 / 0.50 | 0.45 / 0.63 | 0.51 / 0.67 |
| QAE++ full score [as designed: clean training set] | 0.04 / 0.08 | 0.04 / 0.07 | 0.03 / 0.06 | 0.02 / 0.04 | 0.02 / 0.06 | 0.02 / 0.03 |
| QAE++ fidelity only [as designed: clean training set] | 0.02 / 0.01 | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.01 | 0.00 / 0.01 | 0.00 / 0.01 |
| QAE++ full score [poisoned training set] | 0.05 / 0.09 | 0.05 / 0.12 | 0.03 / 0.08 | 0.03 / 0.06 | 0.03 / 0.06 | 0.02 / 0.10 |
| QAE++ fidelity only [poisoned training set] | 0.10 / 0.06 | 0.13 / 0.16 | 0.14 / 0.24 | 0.15 / 0.17 | 0.15 / 0.23 | 0.15 / 0.19 |
| QAE++ full score [trusted set only] | 0.06 / 0.15 | 0.04 / 0.07 | 0.05 / 0.11 | 0.05 / 0.11 | 0.04 / 0.07 | 0.05 / 0.07 |
| QAE++ fidelity only [trusted set only] | 0.14 / 0.27 | 0.20 / 0.20 | 0.25 / 0.25 | 0.30 / 0.34 | 0.29 / 0.35 | 0.30 / 0.33 |
| QSentry-ICA (best d,K) | 0.09 / 0.43 | 0.10 / 0.46 | 0.36 / 0.58 | 0.55 / 0.66 | 0.61 / 0.68 | 0.65 / 0.70 |
| QSentry-PCA (best d,K) | 0.07 / 0.40 | 0.11 / 0.46 | 0.33 / 0.57 | 0.52 / 0.65 | 0.59 / 0.69 | 0.61 / 0.69 |
| Spectral signature | 0.04 / 0.35 | 0.07 / 0.38 | 0.15 / 0.46 | 0.25 / 0.49 | 0.29 / 0.51 | 0.31 / 0.52 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.629 ± 0.035 | 0.759 ± 0.038 | 0.905 ± 0.034 | 0.991 ± 0.008 | 0.999 ± 0.000 | 0.999 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.582 ± 0.063 | 0.751 ± 0.050 | 0.899 ± 0.022 | 0.948 ± 0.037 | 0.972 ± 0.022 | 0.971 ± 0.020 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.642 ± 0.085 | 0.767 ± 0.059 | 0.956 ± 0.026 | 0.995 ± 0.004 | 0.999 ± 0.001 | 0.996 ± 0.002 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.522 ± 0.024 | 0.562 ± 0.068 | 0.692 ± 0.063 | 0.828 ± 0.031 | 0.965 ± 0.023 | 0.991 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.495 ± 0.083 | 0.580 ± 0.061 | 0.682 ± 0.036 | 0.773 ± 0.058 | 0.820 ± 0.071 | 0.834 ± 0.046 |
| QAE++ full score [as designed: clean training set] | 0.493 ± 0.071 | 0.452 ± 0.070 | 0.461 ± 0.030 | 0.494 ± 0.046 | 0.506 ± 0.030 | 0.499 ± 0.050 |
| QAE++ fidelity only [as designed: clean training set] | 0.452 ± 0.034 | 0.426 ± 0.019 | 0.424 ± 0.008 | 0.436 ± 0.027 | 0.435 ± 0.016 | 0.435 ± 0.017 |
| QAE++ full score [poisoned training set] | 0.545 ± 0.071 | 0.597 ± 0.044 | 0.583 ± 0.023 | 0.652 ± 0.050 | 0.680 ± 0.050 | 0.690 ± 0.051 |
| QAE++ fidelity only [poisoned training set] | 0.541 ± 0.039 | 0.632 ± 0.062 | 0.679 ± 0.073 | 0.715 ± 0.049 | 0.729 ± 0.053 | 0.735 ± 0.052 |
| QAE++ full score [trusted set only] | 0.588 ± 0.044 | 0.614 ± 0.025 | 0.711 ± 0.041 | 0.786 ± 0.007 | 0.822 ± 0.026 | 0.827 ± 0.022 |
| QAE++ fidelity only [trusted set only] | 0.600 ± 0.043 | 0.707 ± 0.045 | 0.811 ± 0.041 | 0.844 ± 0.020 | 0.867 ± 0.026 | 0.870 ± 0.020 |
| QSentry-ICA (best d,K) | 0.605 ± 0.076 | 0.615 ± 0.022 | 0.696 ± 0.076 | 0.772 ± 0.125 | 0.731 ± 0.049 | 0.796 ± 0.086 |
| QSentry-PCA (best d,K) | 0.574 ± 0.025 | 0.634 ± 0.026 | 0.622 ± 0.054 | 0.639 ± 0.086 | 0.715 ± 0.033 | 0.699 ± 0.023 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4Y5> | +7.96 | +0.000 | +0.182 |
| <Z3X4> | -5.53 | -0.001 | -0.133 |
| <Y4Z5> | +4.76 | +0.000 | +0.153 |
| <Z3> | -4.28 | +0.012 | -0.257 |
| <X0Y1> | -3.93 | +0.000 | -0.099 |
| <Y1> | -3.32 | +0.000 | -0.135 |
| <Z3Y4> | -3.09 | +0.000 | -0.058 |
| <Z0Y1> | +3.06 | +0.000 | +0.140 |
| <X3> | -3.00 | +0.848 | +0.653 |
| <X2Y3> | -2.67 | +0.000 | -0.128 |
| <X2Z3> | -2.60 | +0.009 | -0.149 |
| <Y0Z1> | +2.57 | +0.000 | +0.109 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

