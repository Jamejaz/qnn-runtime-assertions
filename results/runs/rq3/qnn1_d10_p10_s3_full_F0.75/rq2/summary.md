# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.904, "acc_original": 0.98}, "6": {"acc_reconstruction": 0.949, "acc_original": 0.98}, "7": {"acc_reconstruction": 0.982, "acc_original": 0.98}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.556 | 0.673 | 0.872 | 0.979 | 0.999 | 0.992 |
| Shadow, input state, Z only + IF  [ablation] | 0.547 | 0.671 | 0.802 | 0.897 | 0.932 | 0.954 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.572 | 0.686 | 0.888 | 0.974 | 0.995 | 0.967 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 | 0.539 | 0.619 | 0.830 | 0.955 | 0.986 |
| Readout (Z, model output) + IF  [reference-set control] | 0.525 | 0.583 | 0.695 | 0.886 | 0.926 | 0.944 |
| QAE++ full score [as designed: clean training set] | 0.613 | 0.694 | 0.785 | 0.868 | 0.898 | 0.905 |
| QAE++ fidelity only [as designed: clean training set] | 0.640 | 0.768 | 0.860 | 0.902 | 0.916 | 0.920 |
| QAE++ full score [poisoned training set] | 0.643 | 0.704 | 0.802 | 0.887 | 0.909 | 0.915 |
| QAE++ fidelity only [poisoned training set] | 0.661 | 0.772 | 0.844 | 0.874 | 0.882 | 0.886 |
| QAE++ full score [trusted set only] | 0.628 | 0.716 | 0.811 | 0.893 | 0.918 | 0.922 |
| QAE++ fidelity only [trusted set only] | 0.656 | 0.792 | 0.887 | 0.925 | 0.934 | 0.939 |
| QSentry-ICA (best d,K) | 0.605 | 0.724 | 0.865 | 0.938 | 0.973 | 0.970 |
| QSentry-PCA (best d,K) | 0.547 | 0.671 | 0.861 | 0.940 | 0.961 | 0.970 |
| Spectral signature | 0.489 | 0.545 | 0.624 | 0.700 | 0.739 | 0.748 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.16 | 0.18 / 0.32 | 0.49 / 0.61 | 0.88 / 0.87 | 1.00 / 0.91 | 0.97 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.06 / 0.07 | 0.19 / 0.39 | 0.34 / 0.48 | 0.52 / 0.68 | 0.59 / 0.74 | 0.69 / 0.81 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.10 | 0.19 / 0.27 | 0.53 / 0.69 | 0.85 / 0.87 | 0.98 / 0.91 | 0.80 / 0.84 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.09 | 0.05 / 0.09 | 0.11 / 0.21 | 0.38 / 0.46 | 0.76 / 0.80 | 0.94 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.14 | 0.09 / 0.14 | 0.18 / 0.35 | 0.58 / 0.69 | 0.68 / 0.77 | 0.73 / 0.80 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.13 | 0.08 / 0.09 | 0.11 / 0.28 | 0.18 / 0.44 | 0.30 / 0.72 | 0.35 / 0.74 |
| QAE++ fidelity only [as designed: clean training set] | 0.17 / 0.29 | 0.27 / 0.35 | 0.40 / 0.56 | 0.48 / 0.65 | 0.49 / 0.68 | 0.49 / 0.72 |
| QAE++ full score [poisoned training set] | 0.09 / 0.25 | 0.08 / 0.12 | 0.14 / 0.36 | 0.33 / 0.64 | 0.46 / 0.69 | 0.49 / 0.74 |
| QAE++ fidelity only [poisoned training set] | 0.16 / 0.11 | 0.24 / 0.46 | 0.34 / 0.55 | 0.39 / 0.56 | 0.40 / 0.62 | 0.43 / 0.63 |
| QAE++ full score [trusted set only] | 0.07 / 0.15 | 0.08 / 0.13 | 0.12 / 0.15 | 0.22 / 0.72 | 0.42 / 0.77 | 0.43 / 0.75 |
| QAE++ fidelity only [trusted set only] | 0.18 / 0.31 | 0.31 / 0.39 | 0.48 / 0.66 | 0.55 / 0.76 | 0.57 / 0.76 | 0.58 / 0.76 |
| QSentry-ICA (best d,K) | 0.10 / 0.44 | 0.22 / 0.52 | 0.48 / 0.69 | 0.74 / 0.79 | 0.87 / 0.88 | 0.86 / 0.85 |
| QSentry-PCA (best d,K) | 0.07 / 0.34 | 0.14 / 0.47 | 0.45 / 0.68 | 0.72 / 0.79 | 0.82 / 0.83 | 0.84 / 0.84 |
| Spectral signature | 0.04 / 0.34 | 0.07 / 0.39 | 0.15 / 0.46 | 0.25 / 0.52 | 0.33 / 0.55 | 0.36 / 0.56 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.502 ± 0.056 | 0.685 ± 0.078 | 0.895 ± 0.018 | 0.980 ± 0.020 | 0.999 ± 0.001 | 0.993 ± 0.004 |
| Shadow, input state, Z only + IF  [ablation] | 0.532 ± 0.041 | 0.662 ± 0.076 | 0.808 ± 0.047 | 0.895 ± 0.039 | 0.930 ± 0.038 | 0.950 ± 0.022 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.514 ± 0.127 | 0.688 ± 0.065 | 0.886 ± 0.028 | 0.974 ± 0.018 | 0.996 ± 0.003 | 0.972 ± 0.019 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.513 ± 0.061 | 0.525 ± 0.063 | 0.637 ± 0.067 | 0.835 ± 0.026 | 0.950 ± 0.021 | 0.988 ± 0.007 |
| Readout (Z, model output) + IF  [reference-set control] | 0.576 ± 0.041 | 0.584 ± 0.070 | 0.680 ± 0.033 | 0.871 ± 0.044 | 0.907 ± 0.036 | 0.935 ± 0.025 |
| QAE++ full score [as designed: clean training set] | 0.600 ± 0.055 | 0.682 ± 0.028 | 0.792 ± 0.033 | 0.883 ± 0.017 | 0.910 ± 0.013 | 0.917 ± 0.012 |
| QAE++ fidelity only [as designed: clean training set] | 0.632 ± 0.037 | 0.753 ± 0.053 | 0.855 ± 0.046 | 0.895 ± 0.028 | 0.915 ± 0.021 | 0.920 ± 0.019 |
| QAE++ full score [poisoned training set] | 0.614 ± 0.023 | 0.691 ± 0.023 | 0.821 ± 0.036 | 0.884 ± 0.006 | 0.922 ± 0.011 | 0.915 ± 0.011 |
| QAE++ fidelity only [poisoned training set] | 0.642 ± 0.040 | 0.760 ± 0.049 | 0.822 ± 0.070 | 0.874 ± 0.024 | 0.876 ± 0.023 | 0.878 ± 0.023 |
| QAE++ full score [trusted set only] | 0.627 ± 0.066 | 0.700 ± 0.022 | 0.808 ± 0.030 | 0.903 ± 0.012 | 0.927 ± 0.013 | 0.939 ± 0.009 |
| QAE++ fidelity only [trusted set only] | 0.648 ± 0.040 | 0.778 ± 0.050 | 0.871 ± 0.039 | 0.926 ± 0.018 | 0.936 ± 0.018 | 0.941 ± 0.014 |
| QSentry-ICA (best d,K) | 0.615 ± 0.073 | 0.599 ± 0.055 | 0.756 ± 0.075 | 0.892 ± 0.032 | 0.921 ± 0.023 | 0.925 ± 0.034 |
| QSentry-PCA (best d,K) | 0.615 ± 0.062 | 0.615 ± 0.085 | 0.774 ± 0.016 | 0.905 ± 0.022 | 0.934 ± 0.023 | 0.945 ± 0.021 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X5Y6> | +8.60 | +0.000 | +0.122 |
| <Y3> | +5.56 | +0.000 | +0.107 |
| <Y1Z2> | -5.44 | +0.000 | -0.121 |
| <Y2X3> | -5.38 | +0.000 | -0.089 |
| <Y7> | +5.32 | +0.000 | +0.175 |
| <Y4Z5> | +5.27 | +0.000 | +0.040 |
| <Z3Y4> | -4.33 | +0.000 | -0.039 |
| <Y1X2> | +4.16 | +0.000 | +0.101 |
| <X1Y2> | -4.09 | +0.000 | -0.111 |
| <X5Z6> | +3.21 | +0.029 | +0.276 |
| <Z0Y1> | -3.17 | +0.000 | -0.083 |
| <Y2> | -2.89 | +0.000 | -0.054 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

