# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.757, "acc_original": 0.955}, "6": {"acc_reconstruction": 0.841, "acc_original": 0.955}, "7": {"acc_reconstruction": 0.931, "acc_original": 0.955}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.550 | 0.633 | 0.780 | 0.895 | 0.937 | 0.973 |
| Shadow, input state, Z only + IF  [ablation] | 0.579 | 0.698 | 0.827 | 0.894 | 0.919 | 0.923 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.568 | 0.680 | 0.802 | 0.882 | 0.901 | 0.932 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.517 | 0.524 | 0.615 | 0.793 | 0.895 | 0.960 |
| Readout (Z, model output) + IF  [reference-set control] | 0.524 | 0.591 | 0.741 | 0.867 | 0.908 | 0.913 |
| QAE++ full score [as designed: clean training set] | 0.551 | 0.566 | 0.643 | 0.790 | 0.906 | 0.959 |
| QAE++ fidelity only [as designed: clean training set] | 0.530 | 0.554 | 0.570 | 0.577 | 0.577 | 0.577 |
| QAE++ full score [poisoned training set] | 0.546 | 0.570 | 0.638 | 0.787 | 0.890 | 0.951 |
| QAE++ fidelity only [poisoned training set] | 0.526 | 0.550 | 0.566 | 0.577 | 0.572 | 0.573 |
| QAE++ full score [trusted set only] | 0.605 | 0.651 | 0.702 | 0.816 | 0.885 | 0.916 |
| QAE++ fidelity only [trusted set only] | 0.614 | 0.697 | 0.762 | 0.789 | 0.799 | 0.801 |
| QSentry-ICA (best d,K) | 0.541 | 0.710 | 0.816 | 0.897 | 0.928 | 0.928 |
| QSentry-PCA (best d,K) | 0.543 | 0.708 | 0.828 | 0.880 | 0.897 | 0.902 |
| Spectral signature | 0.491 | 0.547 | 0.631 | 0.686 | 0.693 | 0.699 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.12 | 0.17 / 0.29 | 0.34 / 0.51 | 0.53 / 0.70 | 0.69 / 0.78 | 0.84 / 0.85 |
| Shadow, input state, Z only + IF  [ablation] | 0.11 / 0.13 | 0.25 / 0.43 | 0.39 / 0.60 | 0.52 / 0.70 | 0.61 / 0.75 | 0.61 / 0.77 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.18 | 0.21 / 0.32 | 0.33 / 0.51 | 0.49 / 0.66 | 0.53 / 0.67 | 0.63 / 0.77 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.07 / 0.20 | 0.11 / 0.27 | 0.29 / 0.53 | 0.50 / 0.70 | 0.79 / 0.84 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.08 | 0.10 / 0.13 | 0.25 / 0.38 | 0.52 / 0.62 | 0.63 / 0.76 | 0.64 / 0.76 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.14 | 0.06 / 0.08 | 0.09 / 0.15 | 0.22 / 0.42 | 0.57 / 0.77 | 0.81 / 0.85 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.14 | 0.11 / 0.22 | 0.15 / 0.32 | 0.17 / 0.34 | 0.17 / 0.35 | 0.17 / 0.36 |
| QAE++ full score [poisoned training set] | 0.05 / 0.09 | 0.07 / 0.09 | 0.09 / 0.21 | 0.21 / 0.52 | 0.51 / 0.75 | 0.75 / 0.81 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.14 | 0.11 / 0.15 | 0.14 / 0.29 | 0.17 / 0.36 | 0.17 / 0.37 | 0.17 / 0.35 |
| QAE++ full score [trusted set only] | 0.07 / 0.10 | 0.07 / 0.10 | 0.11 / 0.19 | 0.18 / 0.24 | 0.34 / 0.67 | 0.52 / 0.68 |
| QAE++ fidelity only [trusted set only] | 0.14 / 0.15 | 0.22 / 0.25 | 0.31 / 0.43 | 0.33 / 0.46 | 0.35 / 0.48 | 0.35 / 0.47 |
| QSentry-ICA (best d,K) | 0.06 / 0.41 | 0.17 / 0.53 | 0.42 / 0.63 | 0.56 / 0.72 | 0.55 / 0.78 | 0.58 / 0.78 |
| QSentry-PCA (best d,K) | 0.06 / 0.41 | 0.19 / 0.53 | 0.39 / 0.63 | 0.55 / 0.69 | 0.60 / 0.72 | 0.60 / 0.72 |
| Spectral signature | 0.04 / 0.34 | 0.10 / 0.39 | 0.19 / 0.46 | 0.31 / 0.50 | 0.39 / 0.50 | 0.43 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.536 ± 0.066 | 0.613 ± 0.062 | 0.759 ± 0.065 | 0.905 ± 0.025 | 0.924 ± 0.016 | 0.969 ± 0.009 |
| Shadow, input state, Z only + IF  [ablation] | 0.570 ± 0.038 | 0.682 ± 0.040 | 0.816 ± 0.038 | 0.893 ± 0.014 | 0.919 ± 0.023 | 0.923 ± 0.026 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.608 ± 0.099 | 0.678 ± 0.058 | 0.785 ± 0.036 | 0.887 ± 0.016 | 0.901 ± 0.017 | 0.932 ± 0.024 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 ± 0.032 | 0.465 ± 0.077 | 0.542 ± 0.045 | 0.781 ± 0.026 | 0.873 ± 0.047 | 0.950 ± 0.025 |
| Readout (Z, model output) + IF  [reference-set control] | 0.548 ± 0.032 | 0.529 ± 0.066 | 0.737 ± 0.072 | 0.837 ± 0.057 | 0.884 ± 0.033 | 0.892 ± 0.032 |
| QAE++ full score [as designed: clean training set] | 0.503 ± 0.069 | 0.604 ± 0.031 | 0.670 ± 0.042 | 0.778 ± 0.065 | 0.919 ± 0.054 | 0.978 ± 0.013 |
| QAE++ fidelity only [as designed: clean training set] | 0.535 ± 0.031 | 0.552 ± 0.025 | 0.551 ± 0.033 | 0.557 ± 0.054 | 0.543 ± 0.053 | 0.540 ± 0.051 |
| QAE++ full score [poisoned training set] | 0.525 ± 0.042 | 0.571 ± 0.041 | 0.671 ± 0.065 | 0.787 ± 0.068 | 0.907 ± 0.040 | 0.979 ± 0.009 |
| QAE++ fidelity only [poisoned training set] | 0.536 ± 0.029 | 0.547 ± 0.032 | 0.551 ± 0.046 | 0.543 ± 0.046 | 0.542 ± 0.062 | 0.542 ± 0.055 |
| QAE++ full score [trusted set only] | 0.591 ± 0.033 | 0.631 ± 0.063 | 0.669 ± 0.054 | 0.803 ± 0.047 | 0.889 ± 0.039 | 0.916 ± 0.016 |
| QAE++ fidelity only [trusted set only] | 0.604 ± 0.053 | 0.699 ± 0.074 | 0.769 ± 0.073 | 0.783 ± 0.081 | 0.787 ± 0.081 | 0.792 ± 0.082 |
| QSentry-ICA (best d,K) | 0.616 ± 0.077 | 0.654 ± 0.070 | 0.808 ± 0.037 | 0.768 ± 0.068 | 0.777 ± 0.063 | 0.780 ± 0.023 |
| QSentry-PCA (best d,K) | 0.593 ± 0.013 | 0.631 ± 0.080 | 0.791 ± 0.058 | 0.763 ± 0.053 | 0.788 ± 0.076 | 0.822 ± 0.055 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.989.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +3.59 | -0.001 | +0.079 |
| <Z5Z6> | +1.94 | -0.216 | +0.399 |
| <X3X4> | -1.50 | +0.222 | +0.037 |
| <X4> | -1.46 | +0.224 | +0.039 |
| <Z5> | +1.37 | -0.079 | +0.185 |
| <X1> | +1.24 | +0.160 | +0.331 |
| <Z4Z5> | -1.23 | -0.669 | -0.907 |
| <X3Z4> | -1.16 | -0.020 | -0.197 |
| <Y3Y4> | -1.02 | +0.022 | -0.013 |
| <Z4> | -1.00 | -0.040 | -0.191 |
| <X4Z5> | +1.00 | -0.096 | -0.002 |
| <Z7X0> | +0.80 | +0.001 | +0.057 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

