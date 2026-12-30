# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.52, "acc_original": 0.986}, "6": {"acc_reconstruction": 0.844, "acc_original": 0.986}, "7": {"acc_reconstruction": 0.9, "acc_original": 0.986}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.553 | 0.687 | 0.881 | 0.995 | 1.000 | 0.994 |
| Shadow, input state, Z only + IF  [ablation] | 0.547 | 0.682 | 0.801 | 0.916 | 0.920 | 0.934 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.580 | 0.710 | 0.924 | 0.994 | 0.999 | 0.957 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.497 | 0.522 | 0.601 | 0.775 | 0.911 | 0.980 |
| Readout (Z, model output) + IF  [reference-set control] | 0.538 | 0.602 | 0.737 | 0.868 | 0.921 | 0.929 |
| QAE++ full score [as designed: clean training set] | 0.700 | 0.753 | 0.789 | 0.858 | 0.912 | 0.932 |
| QAE++ fidelity only [as designed: clean training set] | 0.739 | 0.859 | 0.920 | 0.941 | 0.948 | 0.949 |
| QAE++ full score [poisoned training set] | 0.615 | 0.665 | 0.718 | 0.787 | 0.817 | 0.837 |
| QAE++ fidelity only [poisoned training set] | 0.640 | 0.759 | 0.848 | 0.900 | 0.910 | 0.914 |
| QAE++ full score [trusted set only] | 0.624 | 0.675 | 0.736 | 0.829 | 0.870 | 0.887 |
| QAE++ fidelity only [trusted set only] | 0.652 | 0.787 | 0.880 | 0.924 | 0.936 | 0.940 |
| QSentry-ICA (best d,K) | 0.575 | 0.729 | 0.832 | 0.932 | 0.946 | 0.956 |
| QSentry-PCA (best d,K) | 0.631 | 0.732 | 0.843 | 0.904 | 0.922 | 0.930 |
| Spectral signature | 0.466 | 0.560 | 0.656 | 0.719 | 0.738 | 0.743 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.13 | 0.17 / 0.35 | 0.51 / 0.70 | 0.98 / 0.93 | 1.00 / 0.90 | 0.99 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.11 | 0.18 / 0.41 | 0.35 / 0.50 | 0.61 / 0.76 | 0.59 / 0.77 | 0.66 / 0.77 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.11 / 0.16 | 0.21 / 0.34 | 0.65 / 0.75 | 0.98 / 0.94 | 1.00 / 0.93 | 0.73 / 0.82 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.10 | 0.06 / 0.05 | 0.10 / 0.17 | 0.27 / 0.48 | 0.53 / 0.64 | 0.89 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.11 | 0.10 / 0.19 | 0.26 / 0.45 | 0.48 / 0.69 | 0.65 / 0.76 | 0.65 / 0.78 |
| QAE++ full score [as designed: clean training set] | 0.10 / 0.17 | 0.10 / 0.16 | 0.14 / 0.17 | 0.19 / 0.29 | 0.34 / 0.76 | 0.44 / 0.81 |
| QAE++ fidelity only [as designed: clean training set] | 0.24 / 0.30 | 0.44 / 0.55 | 0.62 / 0.67 | 0.67 / 0.78 | 0.68 / 0.79 | 0.69 / 0.79 |
| QAE++ full score [poisoned training set] | 0.07 / 0.08 | 0.06 / 0.09 | 0.07 / 0.18 | 0.07 / 0.22 | 0.07 / 0.19 | 0.08 / 0.45 |
| QAE++ fidelity only [poisoned training set] | 0.18 / 0.12 | 0.29 / 0.39 | 0.41 / 0.59 | 0.50 / 0.69 | 0.52 / 0.71 | 0.54 / 0.72 |
| QAE++ full score [trusted set only] | 0.06 / 0.08 | 0.06 / 0.23 | 0.07 / 0.13 | 0.10 / 0.17 | 0.14 / 0.32 | 0.19 / 0.68 |
| QAE++ fidelity only [trusted set only] | 0.21 / 0.32 | 0.33 / 0.52 | 0.52 / 0.69 | 0.62 / 0.75 | 0.63 / 0.77 | 0.65 / 0.77 |
| QSentry-ICA (best d,K) | 0.08 / 0.43 | 0.20 / 0.55 | 0.48 / 0.65 | 0.74 / 0.80 | 0.82 / 0.84 | 0.84 / 0.85 |
| QSentry-PCA (best d,K) | 0.12 / 0.43 | 0.20 / 0.55 | 0.43 / 0.66 | 0.62 / 0.73 | 0.68 / 0.77 | 0.69 / 0.77 |
| Spectral signature | 0.04 / 0.33 | 0.10 / 0.40 | 0.20 / 0.48 | 0.35 / 0.53 | 0.41 / 0.54 | 0.45 / 0.55 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.550 ± 0.083 | 0.764 ± 0.057 | 0.892 ± 0.034 | 0.997 ± 0.000 | 1.000 ± 0.000 | 0.995 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.543 ± 0.032 | 0.708 ± 0.056 | 0.831 ± 0.037 | 0.934 ± 0.023 | 0.940 ± 0.012 | 0.954 ± 0.013 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.589 ± 0.054 | 0.778 ± 0.057 | 0.942 ± 0.018 | 0.994 ± 0.008 | 0.999 ± 0.001 | 0.962 ± 0.007 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.492 ± 0.044 | 0.461 ± 0.054 | 0.609 ± 0.055 | 0.742 ± 0.057 | 0.898 ± 0.018 | 0.977 ± 0.007 |
| Readout (Z, model output) + IF  [reference-set control] | 0.575 ± 0.060 | 0.604 ± 0.061 | 0.756 ± 0.053 | 0.884 ± 0.022 | 0.919 ± 0.025 | 0.936 ± 0.024 |
| QAE++ full score [as designed: clean training set] | 0.706 ± 0.020 | 0.748 ± 0.020 | 0.813 ± 0.050 | 0.879 ± 0.014 | 0.940 ± 0.011 | 0.954 ± 0.013 |
| QAE++ fidelity only [as designed: clean training set] | 0.718 ± 0.033 | 0.856 ± 0.038 | 0.913 ± 0.037 | 0.937 ± 0.027 | 0.941 ± 0.028 | 0.946 ± 0.024 |
| QAE++ full score [poisoned training set] | 0.601 ± 0.027 | 0.641 ± 0.062 | 0.736 ± 0.045 | 0.773 ± 0.047 | 0.821 ± 0.033 | 0.843 ± 0.031 |
| QAE++ fidelity only [poisoned training set] | 0.619 ± 0.038 | 0.727 ± 0.052 | 0.827 ± 0.057 | 0.870 ± 0.044 | 0.894 ± 0.032 | 0.894 ± 0.034 |
| QAE++ full score [trusted set only] | 0.622 ± 0.030 | 0.654 ± 0.034 | 0.760 ± 0.031 | 0.825 ± 0.030 | 0.886 ± 0.019 | 0.892 ± 0.021 |
| QAE++ fidelity only [trusted set only] | 0.641 ± 0.039 | 0.756 ± 0.047 | 0.867 ± 0.034 | 0.909 ± 0.020 | 0.919 ± 0.020 | 0.920 ± 0.023 |
| QSentry-ICA (best d,K) | 0.568 ± 0.066 | 0.655 ± 0.062 | 0.797 ± 0.051 | 0.825 ± 0.052 | 0.770 ± 0.072 | 0.821 ± 0.056 |
| QSentry-PCA (best d,K) | 0.561 ± 0.053 | 0.643 ± 0.073 | 0.846 ± 0.024 | 0.829 ± 0.053 | 0.829 ± 0.099 | 0.820 ± 0.061 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z4Y5> | +6.45 | +0.000 | +0.377 |
| <Y3> | +5.78 | +0.000 | +0.123 |
| <Z3X4> | +4.75 | -0.001 | +0.130 |
| <X2Y3> | +4.56 | +0.000 | +0.134 |
| <Y2X3> | -3.96 | +0.000 | -0.196 |
| <Y7> | +3.85 | +0.000 | +0.076 |
| <Y5Z6> | -3.84 | +0.000 | -0.300 |
| <Y2> | -3.52 | +0.000 | -0.168 |
| <Y6Z7> | +3.29 | +0.000 | +0.063 |
| <X0Y1> | -3.16 | +0.000 | -0.060 |
| <Y1> | -3.08 | +0.000 | -0.133 |
| <Y3X4> | +2.64 | +0.000 | +0.039 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

