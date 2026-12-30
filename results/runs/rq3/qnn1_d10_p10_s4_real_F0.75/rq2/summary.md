# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.62, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.816, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.98, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.560 | 0.670 | 0.823 | 0.950 | 0.978 | 0.997 |
| Shadow, input state, Z only + IF  [ablation] | 0.561 | 0.705 | 0.875 | 0.941 | 0.959 | 0.970 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.578 | 0.682 | 0.845 | 0.949 | 0.965 | 0.984 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.525 | 0.539 | 0.587 | 0.788 | 0.914 | 0.978 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 | 0.596 | 0.709 | 0.862 | 0.918 | 0.935 |
| QAE++ full score [as designed: clean training set] | 0.631 | 0.694 | 0.795 | 0.898 | 0.930 | 0.943 |
| QAE++ fidelity only [as designed: clean training set] | 0.648 | 0.771 | 0.868 | 0.910 | 0.921 | 0.926 |
| QAE++ full score [poisoned training set] | 0.626 | 0.704 | 0.799 | 0.900 | 0.927 | 0.935 |
| QAE++ fidelity only [poisoned training set] | 0.648 | 0.770 | 0.867 | 0.907 | 0.920 | 0.923 |
| QAE++ full score [trusted set only] | 0.698 | 0.772 | 0.847 | 0.928 | 0.955 | 0.963 |
| QAE++ fidelity only [trusted set only] | 0.733 | 0.885 | 0.958 | 0.977 | 0.982 | 0.983 |
| QSentry-ICA (best d,K) | 0.587 | 0.597 | 0.802 | 0.852 | 0.896 | 0.909 |
| QSentry-PCA (best d,K) | 0.587 | 0.691 | 0.791 | 0.884 | 0.888 | 0.901 |
| Spectral signature | 0.497 | 0.536 | 0.608 | 0.658 | 0.677 | 0.685 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.09 / 0.11 | 0.17 / 0.35 | 0.39 / 0.58 | 0.74 / 0.81 | 0.88 / 0.88 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.13 | 0.23 / 0.39 | 0.52 / 0.64 | 0.71 / 0.80 | 0.77 / 0.83 | 0.83 / 0.84 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.17 | 0.19 / 0.32 | 0.44 / 0.62 | 0.74 / 0.82 | 0.77 / 0.84 | 0.91 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.07 | 0.08 / 0.19 | 0.10 / 0.17 | 0.32 / 0.44 | 0.60 / 0.72 | 0.88 / 0.85 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.10 | 0.10 / 0.25 | 0.25 / 0.37 | 0.53 / 0.67 | 0.66 / 0.77 | 0.70 / 0.79 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.12 | 0.08 / 0.11 | 0.12 / 0.28 | 0.30 / 0.32 | 0.47 / 0.72 | 0.59 / 0.79 |
| QAE++ fidelity only [as designed: clean training set] | 0.16 / 0.16 | 0.25 / 0.36 | 0.34 / 0.50 | 0.42 / 0.49 | 0.44 / 0.53 | 0.46 / 0.57 |
| QAE++ full score [poisoned training set] | 0.06 / 0.12 | 0.08 / 0.15 | 0.13 / 0.30 | 0.29 / 0.50 | 0.45 / 0.69 | 0.56 / 0.75 |
| QAE++ fidelity only [poisoned training set] | 0.16 / 0.15 | 0.25 / 0.35 | 0.36 / 0.49 | 0.43 / 0.51 | 0.46 / 0.59 | 0.46 / 0.56 |
| QAE++ full score [trusted set only] | 0.08 / 0.21 | 0.09 / 0.13 | 0.12 / 0.19 | 0.28 / 0.71 | 0.63 / 0.87 | 0.80 / 0.87 |
| QAE++ fidelity only [trusted set only] | 0.30 / 0.46 | 0.54 / 0.64 | 0.74 / 0.79 | 0.87 / 0.87 | 0.91 / 0.90 | 0.92 / 0.90 |
| QSentry-ICA (best d,K) | 0.07 / 0.44 | 0.08 / 0.45 | 0.33 / 0.59 | 0.52 / 0.65 | 0.62 / 0.72 | 0.66 / 0.74 |
| QSentry-PCA (best d,K) | 0.08 / 0.44 | 0.15 / 0.52 | 0.32 / 0.60 | 0.59 / 0.68 | 0.58 / 0.70 | 0.61 / 0.70 |
| Spectral signature | 0.05 / 0.34 | 0.08 / 0.39 | 0.16 / 0.44 | 0.24 / 0.48 | 0.28 / 0.50 | 0.30 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.560 ± 0.043 | 0.648 ± 0.084 | 0.832 ± 0.051 | 0.946 ± 0.031 | 0.977 ± 0.011 | 0.998 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.528 ± 0.117 | 0.670 ± 0.078 | 0.886 ± 0.025 | 0.955 ± 0.022 | 0.956 ± 0.016 | 0.963 ± 0.015 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.601 ± 0.114 | 0.659 ± 0.076 | 0.847 ± 0.034 | 0.952 ± 0.022 | 0.972 ± 0.009 | 0.987 ± 0.003 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.552 ± 0.057 | 0.510 ± 0.054 | 0.572 ± 0.063 | 0.783 ± 0.041 | 0.901 ± 0.023 | 0.979 ± 0.006 |
| Readout (Z, model output) + IF  [reference-set control] | 0.569 ± 0.037 | 0.573 ± 0.022 | 0.741 ± 0.051 | 0.849 ± 0.048 | 0.931 ± 0.006 | 0.955 ± 0.010 |
| QAE++ full score [as designed: clean training set] | 0.634 ± 0.036 | 0.695 ± 0.061 | 0.788 ± 0.039 | 0.904 ± 0.020 | 0.948 ± 0.009 | 0.957 ± 0.008 |
| QAE++ fidelity only [as designed: clean training set] | 0.622 ± 0.051 | 0.754 ± 0.066 | 0.868 ± 0.047 | 0.904 ± 0.017 | 0.924 ± 0.015 | 0.929 ± 0.015 |
| QAE++ full score [poisoned training set] | 0.609 ± 0.040 | 0.690 ± 0.054 | 0.807 ± 0.042 | 0.908 ± 0.018 | 0.931 ± 0.015 | 0.943 ± 0.004 |
| QAE++ fidelity only [poisoned training set] | 0.623 ± 0.052 | 0.750 ± 0.068 | 0.868 ± 0.050 | 0.910 ± 0.025 | 0.918 ± 0.024 | 0.926 ± 0.017 |
| QAE++ full score [trusted set only] | 0.693 ± 0.053 | 0.777 ± 0.017 | 0.852 ± 0.010 | 0.940 ± 0.002 | 0.975 ± 0.004 | 0.978 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.725 ± 0.053 | 0.884 ± 0.052 | 0.967 ± 0.008 | 0.977 ± 0.008 | 0.982 ± 0.006 | 0.984 ± 0.006 |
| QSentry-ICA (best d,K) | 0.613 ± 0.077 | 0.635 ± 0.024 | 0.700 ± 0.083 | 0.715 ± 0.061 | 0.765 ± 0.052 | 0.777 ± 0.073 |
| QSentry-PCA (best d,K) | 0.567 ± 0.086 | 0.617 ± 0.054 | 0.713 ± 0.079 | 0.611 ± 0.042 | 0.498 ± 0.153 | 0.498 ± 0.097 |

Transparency check: a detector given the classical amplitude files reaches AUC 1.000.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -5.91 | -0.001 | -0.191 |
| <Z3> | -2.76 | +0.012 | -0.189 |
| <Z4X5> | -2.50 | -0.031 | -0.163 |
| <Z5> | +1.64 | -0.079 | +0.201 |
| <X3Z4> | -1.60 | -0.020 | -0.238 |
| <Z4> | -1.57 | -0.040 | -0.243 |
| <X3> | -1.56 | +0.848 | +0.747 |
| <X7> | -1.50 | +0.818 | +0.701 |
| <Z0> | +1.41 | -0.039 | +0.107 |
| <Z3Z4> | +1.26 | +0.016 | +0.101 |
| <Z5Z6> | +1.25 | -0.216 | +0.180 |
| <Z0X1> | +1.24 | -0.053 | +0.067 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

