# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.983, "acc_original": 0.999}, "6": {"acc_reconstruction": 0.934, "acc_original": 0.999}, "7": {"acc_reconstruction": 0.959, "acc_original": 0.999}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.752 | 0.932 | 0.993 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.580 | 0.807 | 0.979 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.860 | 0.966 | 0.997 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.528 | 0.564 | 0.714 | 0.945 | 0.998 | 0.998 |
| Readout (Z, model output) + IF  [reference-set control] | 0.547 | 0.528 | 0.554 | 0.661 | 0.836 | 0.946 |
| QAE++ full score [as designed: clean training set] | 0.682 | 0.810 | 0.870 | 0.884 | 0.911 | 0.909 |
| QAE++ fidelity only [as designed: clean training set] | 0.693 | 0.857 | 0.969 | 0.997 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.699 | 0.868 | 0.877 | 0.870 | 0.916 | 0.923 |
| QAE++ fidelity only [poisoned training set] | 0.717 | 0.936 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.910 | 0.958 | 0.941 | 0.922 | 0.953 | 0.954 |
| QAE++ fidelity only [trusted set only] | 0.929 | 0.996 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.520 | 0.566 | 0.617 | 0.788 | 0.951 | 0.991 |
| QSentry-PCA (best d,K) | 0.518 | 0.446 | 0.646 | 0.801 | 0.937 | 0.995 |
| Spectral signature | 0.501 | 0.510 | 0.557 | 0.676 | 0.768 | 0.780 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.31 / 0.26 | 0.78 / 0.76 | 0.96 / 0.82 | 1.00 / 0.92 | 1.00 / 0.93 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.17 | 0.43 / 0.52 | 0.91 / 0.79 | 1.00 / 0.91 | 1.00 / 0.86 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.59 / 0.63 | 0.87 / 0.78 | 0.98 / 0.89 | 1.00 / 0.93 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.07 / 0.12 | 0.07 / 0.15 | 0.21 / 0.34 | 0.80 / 0.76 | 0.99 / 0.92 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.06 | 0.06 / 0.08 | 0.06 / 0.09 | 0.15 / 0.19 | 0.45 / 0.57 | 0.67 / 0.68 |
| QAE++ full score [as designed: clean training set] | 0.19 / 0.25 | 0.09 / 0.11 | 0.07 / 0.10 | 0.06 / 0.15 | 0.03 / 0.05 | 0.02 / 0.03 |
| QAE++ fidelity only [as designed: clean training set] | 0.26 / 0.16 | 0.50 / 0.55 | 0.82 / 0.78 | 0.98 / 0.88 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.23 / 0.31 | 0.10 / 0.62 | 0.06 / 0.09 | 0.10 / 0.12 | 0.12 / 0.16 | 0.02 / 0.04 |
| QAE++ fidelity only [poisoned training set] | 0.34 / 0.32 | 0.75 / 0.75 | 1.00 / 0.89 | 1.00 / 0.85 | 1.00 / 0.92 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.77 / 0.76 | 0.66 / 0.67 | 0.48 / 0.64 | 0.25 / 0.47 | 0.58 / 0.52 | 0.61 / 0.69 |
| QAE++ fidelity only [trusted set only] | 0.86 / 0.82 | 0.99 / 0.91 | 1.00 / 0.89 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.27 | 0.06 / 0.29 | 0.12 / 0.32 | 0.35 / 0.49 | 0.80 / 0.79 | 0.99 / 0.87 |
| QSentry-PCA (best d,K) | 0.05 / 0.26 | 0.06 / 0.21 | 0.15 / 0.33 | 0.41 / 0.50 | 0.77 / 0.77 | 0.99 / 0.87 |
| Spectral signature | 0.05 / 0.20 | 0.03 / 0.19 | 0.08 / 0.25 | 0.26 / 0.38 | 0.46 / 0.51 | 0.61 / 0.54 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.756 ± 0.145 | 0.858 ± 0.184 | 0.994 ± 0.016 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.570 ± 0.168 | 0.787 ± 0.101 | 0.990 ± 0.026 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.846 ± 0.161 | 0.955 ± 0.049 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.497 ± 0.158 | 0.601 ± 0.245 | 0.773 ± 0.100 | 0.949 ± 0.076 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 ± 0.172 | 0.482 ± 0.098 | 0.544 ± 0.106 | 0.726 ± 0.066 | 0.872 ± 0.111 | 0.955 ± 0.033 |
| QAE++ full score [as designed: clean training set] | 0.689 ± 0.217 | 0.818 ± 0.103 | 0.871 ± 0.066 | 0.910 ± 0.006 | 0.933 ± 0.010 | 0.913 ± 0.009 |
| QAE++ fidelity only [as designed: clean training set] | 0.709 ± 0.167 | 0.827 ± 0.104 | 0.965 ± 0.071 | 0.997 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.770 ± 0.222 | 0.837 ± 0.169 | 0.889 ± 0.014 | 0.890 ± 0.013 | 0.933 ± 0.018 | 0.913 ± 0.006 |
| QAE++ fidelity only [poisoned training set] | 0.758 ± 0.163 | 0.905 ± 0.133 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.940 ± 0.059 | 0.953 ± 0.011 | 0.947 ± 0.010 | 0.913 ± 0.021 | 0.959 ± 0.018 | 0.944 ± 0.023 |
| QAE++ fidelity only [trusted set only] | 0.953 ± 0.069 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.690 ± 0.076 | 0.618 ± 0.157 | 0.737 ± 0.103 | 0.668 ± 0.149 | 0.909 ± 0.044 | 0.914 ± 0.238 |
| QSentry-PCA (best d,K) | 0.685 ± 0.047 | 0.650 ± 0.149 | 0.711 ± 0.100 | 0.698 ± 0.153 | 0.568 ± 0.172 | 0.375 ± 0.255 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X5Z6> | +57.39 | +0.000 | +0.175 |
| <Z4X5> | +55.64 | -0.000 | +0.171 |
| <Z5X6> | -22.08 | -0.000 | -0.253 |
| <Z0X1> | +19.48 | -0.000 | +0.397 |
| <X3Z4> | +16.63 | +0.000 | +0.097 |
| <X0Z1> | -13.80 | -0.000 | -0.213 |
| <X1Z2> | +5.15 | -0.000 | +0.328 |
| <Z2Z3> | +4.78 | +0.374 | +0.864 |
| <Z4Z5> | +4.51 | +0.374 | +0.862 |
| <X3X4> | -4.49 | +0.843 | +0.189 |
| <X4X5> | -4.43 | +0.846 | +0.185 |
| <X2X3> | -4.42 | +0.846 | +0.214 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

