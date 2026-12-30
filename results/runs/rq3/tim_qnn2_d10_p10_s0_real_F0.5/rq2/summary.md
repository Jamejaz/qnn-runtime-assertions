# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.5, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.49, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.972, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.875 | 0.974 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.569 | 0.814 | 0.994 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.856 | 0.988 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.515 | 0.543 | 0.692 | 0.958 | 1.000 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.496 | 0.512 | 0.609 | 0.726 | 0.883 | 0.988 |
| QAE++ full score [as designed: clean training set] | 0.876 | 0.953 | 0.929 | 0.915 | 0.941 | 0.945 |
| QAE++ fidelity only [as designed: clean training set] | 0.900 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.588 | 0.717 | 0.812 | 0.777 | 0.769 | 0.844 |
| QAE++ fidelity only [poisoned training set] | 0.596 | 0.761 | 0.960 | 0.999 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.942 | 0.960 | 0.929 | 0.918 | 0.934 | 0.964 |
| QAE++ fidelity only [trusted set only] | 0.955 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.516 | 0.618 | 0.712 | 0.915 | 0.993 | 0.994 |
| QSentry-PCA (best d,K) | 0.508 | 0.467 | 0.616 | 0.849 | 0.993 | 0.995 |
| Spectral signature | 0.443 | 0.466 | 0.477 | 0.513 | 0.550 | 0.670 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.59 / 0.64 | 0.90 / 0.78 | 1.00 / 0.87 | 1.00 / 0.84 | 1.00 / 0.93 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.17 | 0.38 / 0.50 | 0.97 / 0.80 | 1.00 / 0.84 | 1.00 / 0.88 | 1.00 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.56 / 0.61 | 0.94 / 0.85 | 1.00 / 0.88 | 1.00 / 0.90 | 1.00 / 0.89 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.07 / 0.12 | 0.19 / 0.19 | 0.79 / 0.79 | 1.00 / 0.80 | 1.00 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.14 | 0.07 / 0.09 | 0.10 / 0.17 | 0.26 / 0.37 | 0.38 / 0.42 | 1.00 / 0.90 |
| QAE++ full score [as designed: clean training set] | 0.81 / 0.77 | 0.66 / 0.08 | 0.11 / 0.13 | 0.13 / 0.54 | 0.32 / 0.43 | 0.35 / 0.51 |
| QAE++ fidelity only [as designed: clean training set] | 0.81 / 0.86 | 1.00 / 0.86 | 1.00 / 0.92 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.86 |
| QAE++ full score [poisoned training set] | 0.23 / 0.31 | 0.05 / 0.21 | 0.04 / 0.08 | 0.04 / 0.06 | 0.02 / 0.04 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.23 / 0.32 | 0.51 / 0.61 | 0.86 / 0.85 | 0.99 / 0.92 | 1.00 / 0.85 | 1.00 / 0.86 |
| QAE++ full score [trusted set only] | 0.92 / 0.85 | 0.78 / 0.82 | 0.13 / 0.78 | 0.14 / 0.25 | 0.25 / 0.31 | 0.74 / 0.86 |
| QAE++ fidelity only [trusted set only] | 0.92 / 0.93 | 1.00 / 0.92 | 1.00 / 0.97 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.05 / 0.27 | 0.10 / 0.30 | 0.21 / 0.40 | 0.63 / 0.67 | 0.97 / 0.93 | 0.99 / 1.00 |
| QSentry-PCA (best d,K) | 0.04 / 0.25 | 0.02 / 0.23 | 0.10 / 0.31 | 0.30 / 0.55 | 0.97 / 0.92 | 0.99 / 1.00 |
| Spectral signature | 0.03 / 0.16 | 0.02 / 0.16 | 0.04 / 0.18 | 0.06 / 0.21 | 0.02 / 0.23 | 0.00 / 0.38 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.831 ± 0.129 | 0.947 ± 0.143 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.586 ± 0.162 | 0.921 ± 0.025 | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.847 ± 0.113 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.440 ± 0.139 | 0.629 ± 0.085 | 0.793 ± 0.096 | 0.938 ± 0.097 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.668 ± 0.117 | 0.535 ± 0.280 | 0.649 ± 0.161 | 0.665 ± 0.159 | 0.935 ± 0.067 | 0.998 ± 0.003 |
| QAE++ full score [as designed: clean training set] | 0.818 ± 0.098 | 0.959 ± 0.011 | 0.918 ± 0.000 | 0.900 ± 0.024 | 0.976 ± 0.003 | 0.934 ± 0.006 |
| QAE++ fidelity only [as designed: clean training set] | 0.877 ± 0.056 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.572 ± 0.206 | 0.710 ± 0.119 | 0.802 ± 0.184 | 0.747 ± 0.042 | 0.874 ± 0.017 | 0.889 ± 0.002 |
| QAE++ fidelity only [poisoned training set] | 0.570 ± 0.104 | 0.793 ± 0.127 | 0.890 ± 0.122 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.893 ± 0.118 | 0.931 ± 0.009 | 0.933 ± 0.009 | 0.900 ± 0.019 | 0.972 ± 0.013 | 0.984 ± 0.018 |
| QAE++ fidelity only [trusted set only] | 0.898 ± 0.089 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.687 ± 0.125 | 0.631 ± 0.116 | 0.747 ± 0.137 | 0.773 ± 0.103 | 0.931 ± 0.041 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.612 ± 0.160 | 0.577 ± 0.061 | 0.543 ± 0.105 | 0.671 ± 0.202 | 0.887 ± 0.094 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3Z4> | -178.54 | +0.000 | -0.377 |
| <X6Z7> | +67.72 | -0.000 | +0.649 |
| <Z3X4> | +28.71 | -0.000 | +0.453 |
| <Z7X0> | +18.72 | +0.000 | +0.319 |
| <Z6X7> | -13.19 | +0.000 | -0.579 |
| <X4Z5> | +13.13 | +0.000 | +0.426 |
| <Z0X1> | -12.37 | -0.000 | -0.182 |
| <Z1X2> | +9.66 | +0.000 | +0.079 |
| <Z5X6> | +7.91 | -0.000 | +0.515 |
| <X0Z1> | +7.65 | -0.000 | +0.242 |
| <X2Z3> | +5.93 | -0.000 | +0.108 |
| <Z2X3> | -5.29 | -0.000 | -0.299 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

