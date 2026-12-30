# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.879, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.934, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.558 | 0.662 | 0.839 | 0.947 | 0.985 | 0.992 |
| Shadow, input state, Z only + IF  [ablation] | 0.573 | 0.720 | 0.862 | 0.935 | 0.958 | 0.966 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.578 | 0.712 | 0.859 | 0.944 | 0.960 | 0.977 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.514 | 0.549 | 0.636 | 0.805 | 0.938 | 0.974 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 | 0.571 | 0.668 | 0.786 | 0.834 | 0.857 |
| QAE++ full score [as designed: clean training set] | 0.590 | 0.651 | 0.747 | 0.841 | 0.883 | 0.898 |
| QAE++ fidelity only [as designed: clean training set] | 0.597 | 0.691 | 0.774 | 0.814 | 0.829 | 0.835 |
| QAE++ full score [poisoned training set] | 0.594 | 0.642 | 0.729 | 0.822 | 0.853 | 0.868 |
| QAE++ fidelity only [poisoned training set] | 0.587 | 0.668 | 0.734 | 0.768 | 0.778 | 0.783 |
| QAE++ full score [trusted set only] | 0.652 | 0.728 | 0.806 | 0.889 | 0.926 | 0.936 |
| QAE++ fidelity only [trusted set only] | 0.671 | 0.796 | 0.881 | 0.912 | 0.921 | 0.923 |
| QSentry-ICA (best d,K) | 0.543 | 0.661 | 0.736 | 0.855 | 0.885 | 0.892 |
| QSentry-PCA (best d,K) | 0.537 | 0.601 | 0.701 | 0.631 | 0.715 | 0.718 |
| Spectral signature | 0.491 | 0.519 | 0.535 | 0.548 | 0.546 | 0.547 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.13 | 0.20 / 0.33 | 0.43 / 0.59 | 0.72 / 0.80 | 0.92 / 0.89 | 0.98 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.26 / 0.45 | 0.46 / 0.65 | 0.66 / 0.78 | 0.79 / 0.84 | 0.82 / 0.85 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.20 | 0.24 / 0.35 | 0.44 / 0.63 | 0.69 / 0.80 | 0.77 / 0.82 | 0.86 / 0.87 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.15 | 0.07 / 0.10 | 0.13 / 0.25 | 0.33 / 0.58 | 0.68 / 0.78 | 0.83 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.14 | 0.08 / 0.14 | 0.16 / 0.20 | 0.30 / 0.51 | 0.38 / 0.51 | 0.44 / 0.57 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.22 | 0.08 / 0.08 | 0.11 / 0.28 | 0.21 / 0.36 | 0.37 / 0.69 | 0.45 / 0.72 |
| QAE++ fidelity only [as designed: clean training set] | 0.14 / 0.22 | 0.20 / 0.37 | 0.31 / 0.52 | 0.33 / 0.54 | 0.34 / 0.56 | 0.35 / 0.57 |
| QAE++ full score [poisoned training set] | 0.06 / 0.20 | 0.08 / 0.10 | 0.11 / 0.11 | 0.22 / 0.31 | 0.39 / 0.52 | 0.47 / 0.69 |
| QAE++ fidelity only [poisoned training set] | 0.13 / 0.21 | 0.19 / 0.24 | 0.28 / 0.45 | 0.34 / 0.54 | 0.34 / 0.54 | 0.35 / 0.56 |
| QAE++ full score [trusted set only] | 0.08 / 0.13 | 0.10 / 0.12 | 0.12 / 0.19 | 0.25 / 0.24 | 0.46 / 0.47 | 0.61 / 0.78 |
| QAE++ fidelity only [trusted set only] | 0.19 / 0.21 | 0.33 / 0.37 | 0.48 / 0.60 | 0.51 / 0.62 | 0.53 / 0.66 | 0.54 / 0.64 |
| QSentry-ICA (best d,K) | 0.07 / 0.40 | 0.13 / 0.49 | 0.20 / 0.56 | 0.41 / 0.67 | 0.42 / 0.71 | 0.57 / 0.71 |
| QSentry-PCA (best d,K) | 0.06 / 0.39 | 0.11 / 0.40 | 0.19 / 0.49 | 0.23 / 0.43 | 0.32 / 0.45 | 0.32 / 0.44 |
| Spectral signature | 0.05 / 0.35 | 0.07 / 0.37 | 0.09 / 0.38 | 0.16 / 0.39 | 0.18 / 0.37 | 0.19 / 0.38 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.554 ± 0.102 | 0.639 ± 0.052 | 0.857 ± 0.032 | 0.957 ± 0.009 | 0.980 ± 0.005 | 0.992 ± 0.003 |
| Shadow, input state, Z only + IF  [ablation] | 0.550 ± 0.035 | 0.721 ± 0.081 | 0.862 ± 0.032 | 0.922 ± 0.014 | 0.947 ± 0.002 | 0.958 ± 0.011 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.578 ± 0.056 | 0.720 ± 0.057 | 0.837 ± 0.053 | 0.934 ± 0.024 | 0.950 ± 0.006 | 0.973 ± 0.007 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.518 ± 0.058 | 0.543 ± 0.111 | 0.630 ± 0.071 | 0.773 ± 0.058 | 0.916 ± 0.024 | 0.965 ± 0.012 |
| Readout (Z, model output) + IF  [reference-set control] | 0.543 ± 0.076 | 0.544 ± 0.088 | 0.643 ± 0.055 | 0.803 ± 0.071 | 0.847 ± 0.055 | 0.870 ± 0.045 |
| QAE++ full score [as designed: clean training set] | 0.637 ± 0.074 | 0.662 ± 0.045 | 0.771 ± 0.057 | 0.862 ± 0.031 | 0.895 ± 0.042 | 0.918 ± 0.041 |
| QAE++ fidelity only [as designed: clean training set] | 0.627 ± 0.038 | 0.711 ± 0.075 | 0.805 ± 0.067 | 0.845 ± 0.043 | 0.846 ± 0.056 | 0.855 ± 0.052 |
| QAE++ full score [poisoned training set] | 0.585 ± 0.058 | 0.674 ± 0.066 | 0.747 ± 0.047 | 0.853 ± 0.048 | 0.863 ± 0.059 | 0.892 ± 0.065 |
| QAE++ fidelity only [poisoned training set] | 0.613 ± 0.038 | 0.701 ± 0.074 | 0.774 ± 0.084 | 0.799 ± 0.074 | 0.814 ± 0.067 | 0.823 ± 0.072 |
| QAE++ full score [trusted set only] | 0.658 ± 0.039 | 0.759 ± 0.006 | 0.829 ± 0.022 | 0.909 ± 0.015 | 0.941 ± 0.013 | 0.955 ± 0.012 |
| QAE++ fidelity only [trusted set only] | 0.671 ± 0.031 | 0.803 ± 0.047 | 0.897 ± 0.021 | 0.919 ± 0.013 | 0.934 ± 0.016 | 0.933 ± 0.014 |
| QSentry-ICA (best d,K) | 0.574 ± 0.041 | 0.601 ± 0.070 | 0.655 ± 0.065 | 0.757 ± 0.059 | 0.808 ± 0.047 | 0.848 ± 0.047 |
| QSentry-PCA (best d,K) | 0.569 ± 0.054 | 0.606 ± 0.079 | 0.556 ± 0.098 | 0.687 ± 0.083 | 0.756 ± 0.032 | 0.795 ± 0.074 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | +6.61 | -0.001 | +0.209 |
| <X6Z7> | -3.38 | +0.003 | -0.183 |
| <X3X4> | -2.07 | +0.222 | -0.041 |
| <X4> | -1.93 | +0.224 | -0.027 |
| <Z5Z6> | +1.84 | -0.216 | +0.358 |
| <X5Z6> | -1.67 | +0.029 | -0.054 |
| <Z7> | -1.52 | +0.002 | -0.173 |
| <Y3Y4> | -1.38 | +0.022 | -0.047 |
| <Z0X1> | +1.35 | -0.053 | +0.086 |
| <Z5> | +1.34 | -0.079 | +0.179 |
| <X3Z4> | -1.30 | -0.020 | -0.215 |
| <X2Z3> | -1.26 | +0.009 | -0.058 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

