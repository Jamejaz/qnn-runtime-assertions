# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.697, "acc_original": 0.969}, "6": {"acc_reconstruction": 0.87, "acc_original": 0.969}, "7": {"acc_reconstruction": 0.962, "acc_original": 0.969}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.710 | 0.906 | 0.994 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.582 | 0.722 | 0.898 | 0.960 | 0.980 | 0.981 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.788 | 0.984 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.617 | 0.704 | 0.947 | 0.999 | 1.000 | 1.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.609 | 0.741 | 0.900 | 0.969 | 0.976 | 0.983 |
| QAE++ full score [as designed: clean training set] | 0.744 | 0.765 | 0.802 | 0.878 | 0.919 | 0.933 |
| QAE++ fidelity only [as designed: clean training set] | 0.866 | 0.985 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.659 | 0.701 | 0.792 | 0.878 | 0.916 | 0.929 |
| QAE++ fidelity only [poisoned training set] | 0.757 | 0.917 | 0.984 | 0.995 | 0.997 | 0.997 |
| QAE++ full score [trusted set only] | 0.825 | 0.839 | 0.845 | 0.901 | 0.920 | 0.925 |
| QAE++ fidelity only [trusted set only] | 0.928 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.700 | 0.849 | 0.913 | 0.949 | 0.994 | 0.995 |
| QSentry-PCA (best d,K) | 0.684 | 0.827 | 0.897 | 0.926 | 0.936 | 0.939 |
| Spectral signature | 0.581 | 0.690 | 0.757 | 0.769 | 0.775 | 0.774 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.19 / 0.29 | 0.61 / 0.72 | 0.97 / 0.91 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.12 | 0.26 / 0.45 | 0.55 / 0.71 | 0.78 / 0.84 | 0.91 / 0.88 | 0.92 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.32 / 0.49 | 0.92 / 0.90 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.11 / 0.18 | 0.19 / 0.26 | 0.75 / 0.82 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.12 / 0.19 | 0.29 / 0.43 | 0.59 / 0.66 | 0.84 / 0.86 | 0.86 / 0.88 | 0.91 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.22 | 0.05 / 0.12 | 0.02 / 0.05 | 0.01 / 0.03 | 0.01 / 0.86 | 0.03 / 0.90 |
| QAE++ fidelity only [as designed: clean training set] | 0.60 / 0.70 | 0.93 / 0.90 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.06 / 0.10 | 0.04 / 0.12 | 0.03 / 0.04 | 0.02 / 0.05 | 0.04 / 0.11 | 0.09 / 0.76 |
| QAE++ fidelity only [poisoned training set] | 0.34 / 0.49 | 0.65 / 0.70 | 0.92 / 0.89 | 0.99 / 0.90 | 1.00 / 0.90 | 1.00 / 0.90 |
| QAE++ full score [trusted set only] | 0.13 / 0.22 | 0.10 / 0.17 | 0.05 / 0.10 | 0.04 / 0.07 | 0.04 / 0.30 | 0.04 / 0.78 |
| QAE++ fidelity only [trusted set only] | 0.69 / 0.74 | 0.99 / 0.96 | 1.00 / 0.94 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.95 |
| QSentry-ICA (best d,K) | 0.20 / 0.51 | 0.54 / 0.69 | 0.74 / 0.80 | 0.80 / 0.84 | 0.98 / 0.94 | 0.99 / 0.95 |
| QSentry-PCA (best d,K) | 0.20 / 0.51 | 0.49 / 0.66 | 0.68 / 0.76 | 0.70 / 0.77 | 0.70 / 0.76 | 0.71 / 0.76 |
| Spectral signature | 0.11 / 0.42 | 0.28 / 0.51 | 0.48 / 0.55 | 0.56 / 0.56 | 0.58 / 0.56 | 0.59 / 0.56 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.710 ± 0.063 | 0.926 ± 0.016 | 0.996 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.581 ± 0.060 | 0.757 ± 0.055 | 0.897 ± 0.041 | 0.961 ± 0.026 | 0.977 ± 0.017 | 0.981 ± 0.014 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.808 ± 0.065 | 0.988 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.592 ± 0.039 | 0.703 ± 0.080 | 0.936 ± 0.015 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.600 ± 0.071 | 0.735 ± 0.044 | 0.897 ± 0.025 | 0.964 ± 0.016 | 0.968 ± 0.013 | 0.976 ± 0.011 |
| QAE++ full score [as designed: clean training set] | 0.720 ± 0.057 | 0.794 ± 0.033 | 0.827 ± 0.007 | 0.916 ± 0.003 | 0.942 ± 0.002 | 0.953 ± 0.001 |
| QAE++ fidelity only [as designed: clean training set] | 0.843 ± 0.055 | 0.985 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.644 ± 0.039 | 0.709 ± 0.017 | 0.789 ± 0.008 | 0.906 ± 0.007 | 0.941 ± 0.004 | 0.948 ± 0.005 |
| QAE++ fidelity only [poisoned training set] | 0.746 ± 0.046 | 0.910 ± 0.036 | 0.984 ± 0.004 | 0.997 ± 0.003 | 0.999 ± 0.001 | 0.999 ± 0.001 |
| QAE++ full score [trusted set only] | 0.824 ± 0.023 | 0.818 ± 0.028 | 0.853 ± 0.020 | 0.907 ± 0.008 | 0.948 ± 0.002 | 0.939 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.912 ± 0.034 | 0.996 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.689 ± 0.028 | 0.737 ± 0.073 | 0.811 ± 0.090 | 0.879 ± 0.066 | 0.851 ± 0.082 | 0.847 ± 0.083 |
| QSentry-PCA (best d,K) | 0.629 ± 0.070 | 0.736 ± 0.062 | 0.804 ± 0.093 | 0.869 ± 0.069 | 0.851 ± 0.084 | 0.849 ± 0.086 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.987.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | -13.90 | +0.000 | -0.497 |
| <X7> | -10.91 | +0.818 | +0.202 |
| <Y7> | -8.39 | +0.000 | -0.735 |
| <Z4Y5> | -5.40 | +0.000 | -0.116 |
| <X3> | -5.33 | +0.848 | +0.548 |
| <X5Z6> | -5.14 | +0.029 | -0.365 |
| <Y2X3> | +5.14 | +0.000 | +0.321 |
| <Y2Y3> | -4.91 | +0.131 | -0.250 |
| <Z4X5> | +4.77 | -0.031 | +0.374 |
| <Y2> | +4.26 | +0.000 | +0.382 |
| <Y5Z6> | +4.00 | +0.000 | +0.082 |
| <X4Z5> | +3.88 | -0.096 | +0.265 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

