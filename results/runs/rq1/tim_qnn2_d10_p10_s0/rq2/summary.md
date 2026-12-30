# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.938, "acc_original": 0.999}, "6": {"acc_reconstruction": 0.497, "acc_original": 0.999}, "7": {"acc_reconstruction": 0.998, "acc_original": 0.999}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.905 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.558 | 0.812 | 0.979 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.906 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.500 | 0.597 | 0.765 | 0.992 | 1.000 | 0.996 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.477 | 0.571 | 0.667 | 0.890 | 0.984 |
| QAE++ full score [as designed: clean training set] | 0.663 | 0.855 | 0.891 | 0.884 | 0.939 | 0.959 |
| QAE++ fidelity only [as designed: clean training set] | 0.663 | 0.904 | 0.999 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.601 | 0.772 | 0.845 | 0.797 | 0.788 | 0.835 |
| QAE++ fidelity only [poisoned training set] | 0.614 | 0.816 | 0.982 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.747 | 0.924 | 0.904 | 0.864 | 0.925 | 0.987 |
| QAE++ fidelity only [trusted set only] | 0.753 | 0.960 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.538 | 0.515 | 0.565 | 0.685 | 0.946 | 1.000 |
| QSentry-PCA (best d,K) | 0.477 | 0.521 | 0.510 | 0.661 | 0.877 | 0.805 |
| Spectral signature | 0.471 | 0.469 | 0.450 | 0.486 | 0.509 | 0.554 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.61 / 0.66 | 0.95 / 0.81 | 1.00 / 0.87 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.13 / 0.19 | 0.43 / 0.53 | 0.89 / 0.77 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.63 / 0.66 | 1.00 / 0.88 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.05 | 0.11 / 0.13 | 0.30 / 0.42 | 0.97 / 0.89 | 1.00 / 0.88 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.13 | 0.04 / 0.06 | 0.11 / 0.15 | 0.15 / 0.21 | 0.45 / 0.59 | 1.00 / 0.86 |
| QAE++ full score [as designed: clean training set] | 0.36 / 0.44 | 0.12 / 0.06 | 0.07 / 0.09 | 0.14 / 0.19 | 0.31 / 0.41 | 0.56 / 0.65 |
| QAE++ fidelity only [as designed: clean training set] | 0.36 / 0.48 | 0.75 / 0.78 | 1.00 / 0.92 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.26 / 0.35 | 0.06 / 0.44 | 0.05 / 0.04 | 0.03 / 0.06 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.27 / 0.36 | 0.54 / 0.49 | 0.94 / 0.86 | 1.00 / 0.85 | 1.00 / 0.91 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.53 / 0.37 | 0.59 / 0.08 | 0.06 / 0.17 | 0.06 / 0.13 | 0.10 / 0.18 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.53 / 0.66 | 0.93 / 0.89 | 1.00 / 0.96 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.28 | 0.04 / 0.26 | 0.06 / 0.29 | 0.12 / 0.38 | 0.78 / 0.76 | 1.00 / 0.84 |
| QSentry-PCA (best d,K) | 0.03 / 0.24 | 0.05 / 0.27 | 0.04 / 0.25 | 0.06 / 0.32 | 0.63 / 0.67 | 0.76 / 0.73 |
| Spectral signature | 0.03 / 0.15 | 0.03 / 0.17 | 0.02 / 0.15 | 0.05 / 0.19 | 0.03 / 0.19 | 0.02 / 0.29 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.946 ± 0.036 | 0.990 ± 0.027 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.522 ± 0.304 | 0.815 ± 0.113 | 0.987 ± 0.037 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.886 ± 0.072 | 0.999 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.668 ± 0.070 | 0.613 ± 0.129 | 0.798 ± 0.066 | 0.984 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.668 ± 0.147 | 0.483 ± 0.135 | 0.515 ± 0.171 | 0.724 ± 0.095 | 0.890 ± 0.088 | 0.977 ± 0.007 |
| QAE++ full score [as designed: clean training set] | 0.721 ± 0.109 | 0.817 ± 0.181 | 0.937 ± 0.016 | 0.880 ± 0.006 | 0.928 ± 0.018 | 0.947 ± 0.020 |
| QAE++ fidelity only [as designed: clean training set] | 0.651 ± 0.143 | 0.872 ± 0.139 | 0.996 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.591 ± 0.122 | 0.823 ± 0.117 | 0.783 ± 0.154 | 0.796 ± 0.028 | 0.825 ± 0.011 | 0.870 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.570 ± 0.104 | 0.807 ± 0.107 | 0.920 ± 0.128 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.691 ± 0.184 | 0.868 ± 0.065 | 0.920 ± 0.025 | 0.899 ± 0.032 | 0.925 ± 0.011 | 0.984 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.716 ± 0.163 | 0.897 ± 0.087 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.663 ± 0.087 | 0.647 ± 0.095 | 0.729 ± 0.115 | 0.727 ± 0.097 | 0.790 ± 0.135 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.674 ± 0.110 | 0.657 ± 0.198 | 0.552 ± 0.260 | 0.633 ± 0.168 | 0.758 ± 0.121 | 0.911 ± 0.089 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X6Z7> | +51.68 | -0.000 | +0.306 |
| <X4Z5> | -36.89 | +0.000 | -0.345 |
| <Z4Y5> | +31.71 | +0.000 | +0.155 |
| <Z7X0> | +31.28 | +0.000 | +0.141 |
| <Z4X5> | +27.37 | -0.000 | +0.338 |
| <Z6X7> | -26.69 | +0.000 | -0.252 |
| <Y4Z5> | -23.39 | +0.000 | -0.127 |
| <Y6Z7> | +18.27 | +0.000 | +0.118 |
| <Z3Y4> | -16.98 | +0.000 | -0.108 |
| <Y5Y6> | +16.20 | -0.272 | +0.056 |
| <Y7Y0> | -14.91 | -0.001 | -0.015 |
| <Z3X4> | -13.58 | -0.000 | -0.322 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

