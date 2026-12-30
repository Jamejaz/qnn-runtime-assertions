# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.94, "acc_original": 0.983}, "6": {"acc_reconstruction": 0.935, "acc_original": 0.983}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.983}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.715 | 0.937 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.564 | 0.670 | 0.844 | 0.941 | 0.971 | 0.986 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.754 | 0.974 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.523 | 0.562 | 0.777 | 0.930 | 0.992 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.535 | 0.632 | 0.819 | 0.918 | 0.949 | 0.942 |
| QAE++ full score [as designed: clean training set] | 0.717 | 0.779 | 0.851 | 0.896 | 0.906 | 0.912 |
| QAE++ fidelity only [as designed: clean training set] | 0.808 | 0.961 | 0.996 | 0.998 | 0.999 | 0.999 |
| QAE++ full score [poisoned training set] | 0.670 | 0.728 | 0.801 | 0.851 | 0.866 | 0.873 |
| QAE++ fidelity only [poisoned training set] | 0.768 | 0.930 | 0.988 | 0.996 | 0.997 | 0.997 |
| QAE++ full score [trusted set only] | 0.842 | 0.907 | 0.952 | 0.965 | 0.968 | 0.969 |
| QAE++ fidelity only [trusted set only] | 0.948 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.648 | 0.851 | 0.959 | 0.994 | 0.997 | 0.999 |
| QSentry-PCA (best d,K) | 0.646 | 0.800 | 0.943 | 0.981 | 0.988 | 0.991 |
| Spectral signature | 0.458 | 0.538 | 0.708 | 0.796 | 0.825 | 0.838 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.20 / 0.30 | 0.71 / 0.78 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.09 | 0.21 / 0.37 | 0.40 / 0.61 | 0.68 / 0.80 | 0.83 / 0.86 | 0.94 / 0.87 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.27 / 0.42 | 0.86 / 0.87 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.15 | 0.09 / 0.16 | 0.28 / 0.43 | 0.65 / 0.78 | 0.97 / 0.90 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.12 | 0.11 / 0.06 | 0.29 / 0.39 | 0.55 / 0.72 | 0.72 / 0.82 | 0.63 / 0.81 |
| QAE++ full score [as designed: clean training set] | 0.13 / 0.26 | 0.16 / 0.27 | 0.10 / 0.14 | 0.09 / 0.29 | 0.07 / 0.57 | 0.07 / 0.64 |
| QAE++ fidelity only [as designed: clean training set] | 0.46 / 0.58 | 0.80 / 0.85 | 0.99 / 0.90 | 1.00 / 0.89 | 1.00 / 0.89 | 1.00 / 0.88 |
| QAE++ full score [poisoned training set] | 0.10 / 0.23 | 0.11 / 0.25 | 0.04 / 0.12 | 0.02 / 0.06 | 0.02 / 0.31 | 0.02 / 0.25 |
| QAE++ fidelity only [poisoned training set] | 0.38 / 0.50 | 0.68 / 0.78 | 0.95 / 0.91 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.89 |
| QAE++ full score [trusted set only] | 0.26 / 0.42 | 0.39 / 0.54 | 0.52 / 0.82 | 0.74 / 0.91 | 0.87 / 0.91 | 0.93 / 0.91 |
| QAE++ fidelity only [trusted set only] | 0.77 / 0.81 | 0.99 / 0.96 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.95 |
| QSentry-ICA (best d,K) | 0.12 / 0.49 | 0.41 / 0.66 | 0.78 / 0.84 | 0.97 / 0.94 | 0.99 / 0.96 | 1.00 / 0.98 |
| QSentry-PCA (best d,K) | 0.11 / 0.43 | 0.26 / 0.61 | 0.66 / 0.77 | 0.89 / 0.85 | 0.94 / 0.86 | 0.95 / 0.87 |
| Spectral signature | 0.03 / 0.32 | 0.07 / 0.39 | 0.20 / 0.54 | 0.29 / 0.60 | 0.40 / 0.62 | 0.41 / 0.63 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.679 ± 0.064 | 0.943 ± 0.006 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.545 ± 0.047 | 0.643 ± 0.085 | 0.828 ± 0.098 | 0.936 ± 0.029 | 0.973 ± 0.008 | 0.985 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.749 ± 0.036 | 0.973 ± 0.011 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.515 ± 0.027 | 0.559 ± 0.036 | 0.749 ± 0.076 | 0.931 ± 0.038 | 0.996 ± 0.003 | 0.999 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.563 ± 0.053 | 0.555 ± 0.040 | 0.853 ± 0.037 | 0.935 ± 0.011 | 0.965 ± 0.018 | 0.963 ± 0.018 |
| QAE++ full score [as designed: clean training set] | 0.713 ± 0.041 | 0.781 ± 0.017 | 0.882 ± 0.008 | 0.917 ± 0.009 | 0.923 ± 0.007 | 0.932 ± 0.007 |
| QAE++ fidelity only [as designed: clean training set] | 0.794 ± 0.036 | 0.960 ± 0.014 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.692 ± 0.054 | 0.732 ± 0.025 | 0.833 ± 0.020 | 0.884 ± 0.013 | 0.889 ± 0.013 | 0.899 ± 0.013 |
| QAE++ fidelity only [poisoned training set] | 0.757 ± 0.051 | 0.927 ± 0.016 | 0.994 ± 0.002 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.869 ± 0.019 | 0.919 ± 0.010 | 0.954 ± 0.012 | 0.975 ± 0.006 | 0.980 ± 0.004 | 0.980 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.942 ± 0.034 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.657 ± 0.056 | 0.794 ± 0.054 | 0.846 ± 0.147 | 0.959 ± 0.014 | 0.960 ± 0.017 | 0.970 ± 0.011 |
| QSentry-PCA (best d,K) | 0.651 ± 0.084 | 0.829 ± 0.053 | 0.923 ± 0.042 | 0.946 ± 0.013 | 0.964 ± 0.013 | 0.965 ± 0.013 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.993.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -8.86 | +0.818 | +0.105 |
| <Z4X5> | -7.42 | -0.031 | -0.549 |
| <Z3X4> | -7.13 | -0.001 | -0.289 |
| <Z3Y4> | +5.95 | +0.000 | +0.058 |
| <Y3> | -5.31 | +0.000 | -0.225 |
| <X2> | -5.06 | +0.465 | +0.056 |
| <X2X3> | -5.06 | +0.486 | +0.087 |
| <Y1Y2> | -4.89 | +0.285 | -0.195 |
| <X1X2> | -4.68 | +0.291 | -0.117 |
| <Y7> | -4.54 | +0.000 | -0.274 |
| <X6> | -4.46 | +0.444 | +0.001 |
| <Y2X3> | -4.36 | +0.000 | -0.354 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

