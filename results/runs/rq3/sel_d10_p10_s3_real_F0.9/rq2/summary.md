# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.803, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.914, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.978, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.557 | 0.670 | 0.809 | 0.938 | 0.978 | 0.995 |
| Shadow, input state, Z only + IF  [ablation] | 0.579 | 0.729 | 0.852 | 0.935 | 0.952 | 0.969 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.587 | 0.676 | 0.850 | 0.938 | 0.962 | 0.973 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.512 | 0.541 | 0.595 | 0.765 | 0.920 | 0.961 |
| Readout (Z, model output) + IF  [reference-set control] | 0.517 | 0.595 | 0.694 | 0.831 | 0.887 | 0.903 |
| QAE++ full score [as designed: clean training set] | 0.583 | 0.642 | 0.716 | 0.828 | 0.887 | 0.915 |
| QAE++ fidelity only [as designed: clean training set] | 0.601 | 0.697 | 0.769 | 0.805 | 0.818 | 0.822 |
| QAE++ full score [poisoned training set] | 0.570 | 0.613 | 0.704 | 0.809 | 0.872 | 0.897 |
| QAE++ fidelity only [poisoned training set] | 0.578 | 0.623 | 0.644 | 0.662 | 0.665 | 0.667 |
| QAE++ full score [trusted set only] | 0.604 | 0.669 | 0.735 | 0.845 | 0.884 | 0.906 |
| QAE++ fidelity only [trusted set only] | 0.622 | 0.731 | 0.808 | 0.854 | 0.862 | 0.868 |
| QSentry-ICA (best d,K) | 0.541 | 0.682 | 0.725 | 0.807 | 0.808 | 0.824 |
| QSentry-PCA (best d,K) | 0.530 | 0.656 | 0.716 | 0.793 | 0.823 | 0.835 |
| Spectral signature | 0.474 | 0.552 | 0.534 | 0.625 | 0.634 | 0.646 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.17 | 0.18 / 0.33 | 0.37 / 0.51 | 0.67 / 0.78 | 0.88 / 0.88 | 0.99 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.11 | 0.26 / 0.47 | 0.45 / 0.59 | 0.69 / 0.79 | 0.75 / 0.82 | 0.83 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.11 / 0.11 | 0.18 / 0.25 | 0.44 / 0.61 | 0.68 / 0.76 | 0.80 / 0.84 | 0.83 / 0.85 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.17 | 0.07 / 0.08 | 0.10 / 0.09 | 0.29 / 0.48 | 0.63 / 0.76 | 0.80 / 0.84 |
| Readout (Z, model output) + IF  [reference-set control] | 0.04 / 0.11 | 0.11 / 0.25 | 0.19 / 0.28 | 0.38 / 0.51 | 0.52 / 0.70 | 0.56 / 0.71 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.11 | 0.06 / 0.10 | 0.10 / 0.25 | 0.20 / 0.41 | 0.36 / 0.72 | 0.50 / 0.76 |
| QAE++ fidelity only [as designed: clean training set] | 0.13 / 0.24 | 0.20 / 0.27 | 0.31 / 0.46 | 0.35 / 0.52 | 0.36 / 0.54 | 0.37 / 0.57 |
| QAE++ full score [poisoned training set] | 0.05 / 0.08 | 0.08 / 0.18 | 0.13 / 0.16 | 0.26 / 0.48 | 0.49 / 0.71 | 0.63 / 0.77 |
| QAE++ fidelity only [poisoned training set] | 0.09 / 0.08 | 0.13 / 0.26 | 0.18 / 0.28 | 0.19 / 0.34 | 0.19 / 0.35 | 0.20 / 0.41 |
| QAE++ full score [trusted set only] | 0.05 / 0.21 | 0.07 / 0.11 | 0.10 / 0.36 | 0.20 / 0.37 | 0.30 / 0.69 | 0.43 / 0.74 |
| QAE++ fidelity only [trusted set only] | 0.15 / 0.26 | 0.23 / 0.31 | 0.34 / 0.53 | 0.40 / 0.62 | 0.42 / 0.61 | 0.42 / 0.61 |
| QSentry-ICA (best d,K) | 0.06 / 0.40 | 0.14 / 0.51 | 0.14 / 0.55 | 0.16 / 0.64 | 0.10 / 0.65 | 0.53 / 0.65 |
| QSentry-PCA (best d,K) | 0.05 / 0.39 | 0.14 / 0.49 | 0.09 / 0.55 | 0.44 / 0.60 | 0.49 / 0.62 | 0.50 / 0.62 |
| Spectral signature | 0.03 / 0.34 | 0.09 / 0.40 | 0.07 / 0.38 | 0.18 / 0.46 | 0.22 / 0.46 | 0.25 / 0.47 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.540 ± 0.067 | 0.702 ± 0.033 | 0.826 ± 0.037 | 0.936 ± 0.024 | 0.980 ± 0.015 | 0.995 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.558 ± 0.028 | 0.729 ± 0.051 | 0.842 ± 0.053 | 0.941 ± 0.020 | 0.954 ± 0.015 | 0.973 ± 0.012 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.598 ± 0.055 | 0.689 ± 0.064 | 0.841 ± 0.067 | 0.920 ± 0.037 | 0.955 ± 0.021 | 0.970 ± 0.013 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.516 ± 0.057 | 0.536 ± 0.086 | 0.616 ± 0.064 | 0.737 ± 0.045 | 0.919 ± 0.045 | 0.967 ± 0.026 |
| Readout (Z, model output) + IF  [reference-set control] | 0.554 ± 0.070 | 0.593 ± 0.033 | 0.708 ± 0.054 | 0.812 ± 0.029 | 0.885 ± 0.042 | 0.904 ± 0.031 |
| QAE++ full score [as designed: clean training set] | 0.630 ± 0.070 | 0.638 ± 0.048 | 0.712 ± 0.044 | 0.834 ± 0.035 | 0.905 ± 0.043 | 0.928 ± 0.035 |
| QAE++ fidelity only [as designed: clean training set] | 0.625 ± 0.044 | 0.697 ± 0.039 | 0.765 ± 0.053 | 0.810 ± 0.046 | 0.811 ± 0.044 | 0.817 ± 0.051 |
| QAE++ full score [poisoned training set] | 0.568 ± 0.072 | 0.616 ± 0.062 | 0.722 ± 0.044 | 0.801 ± 0.022 | 0.868 ± 0.015 | 0.890 ± 0.029 |
| QAE++ fidelity only [poisoned training set] | 0.551 ± 0.042 | 0.590 ± 0.054 | 0.630 ± 0.078 | 0.643 ± 0.082 | 0.645 ± 0.096 | 0.646 ± 0.092 |
| QAE++ full score [trusted set only] | 0.599 ± 0.030 | 0.677 ± 0.025 | 0.741 ± 0.042 | 0.867 ± 0.035 | 0.898 ± 0.035 | 0.918 ± 0.034 |
| QAE++ fidelity only [trusted set only] | 0.634 ± 0.038 | 0.712 ± 0.055 | 0.805 ± 0.050 | 0.857 ± 0.051 | 0.862 ± 0.054 | 0.867 ± 0.048 |
| QSentry-ICA (best d,K) | 0.593 ± 0.049 | 0.629 ± 0.030 | 0.684 ± 0.057 | 0.808 ± 0.066 | 0.761 ± 0.058 | 0.818 ± 0.059 |
| QSentry-PCA (best d,K) | 0.567 ± 0.064 | 0.573 ± 0.108 | 0.640 ± 0.055 | 0.824 ± 0.052 | 0.713 ± 0.049 | 0.763 ± 0.099 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +5.29 | -0.001 | +0.183 |
| <X6Z7> | -2.02 | +0.003 | -0.126 |
| <Z5Z6> | +1.81 | -0.216 | +0.357 |
| <X5Z6> | +1.74 | +0.029 | +0.122 |
| <Z7> | -1.57 | +0.002 | -0.180 |
| <Z3> | +1.41 | +0.012 | +0.112 |
| <X4Z5> | +1.37 | -0.096 | +0.040 |
| <Z5> | +1.37 | -0.079 | +0.177 |
| <Y3Y4> | -1.30 | +0.022 | -0.037 |
| <X3Z4> | -1.24 | -0.020 | -0.192 |
| <Z4> | -1.03 | -0.040 | -0.182 |
| <X7> | -1.02 | +0.818 | +0.735 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

