# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.864, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.854, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.97, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.535 | 0.660 | 0.783 | 0.921 | 0.964 | 0.990 |
| Shadow, input state, Z only + IF  [ablation] | 0.570 | 0.700 | 0.812 | 0.890 | 0.925 | 0.938 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.566 | 0.715 | 0.856 | 0.922 | 0.950 | 0.950 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.506 | 0.547 | 0.645 | 0.783 | 0.931 | 0.975 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 | 0.592 | 0.740 | 0.865 | 0.910 | 0.935 |
| QAE++ full score [as designed: clean training set] | 0.439 | 0.435 | 0.473 | 0.553 | 0.637 | 0.681 |
| QAE++ fidelity only [as designed: clean training set] | 0.419 | 0.382 | 0.359 | 0.365 | 0.367 | 0.368 |
| QAE++ full score [poisoned training set] | 0.442 | 0.440 | 0.474 | 0.548 | 0.613 | 0.648 |
| QAE++ fidelity only [poisoned training set] | 0.418 | 0.381 | 0.356 | 0.366 | 0.372 | 0.374 |
| QAE++ full score [trusted set only] | 0.631 | 0.692 | 0.754 | 0.857 | 0.911 | 0.935 |
| QAE++ fidelity only [trusted set only] | 0.645 | 0.765 | 0.845 | 0.882 | 0.892 | 0.898 |
| QSentry-ICA (best d,K) | 0.544 | 0.631 | 0.741 | 0.793 | 0.840 | 0.855 |
| QSentry-PCA (best d,K) | 0.529 | 0.605 | 0.696 | 0.748 | 0.774 | 0.787 |
| Spectral signature | 0.506 | 0.586 | 0.680 | 0.767 | 0.795 | 0.806 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.13 | 0.17 / 0.30 | 0.33 / 0.47 | 0.63 / 0.71 | 0.78 / 0.84 | 0.97 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.11 | 0.24 / 0.39 | 0.35 / 0.52 | 0.53 / 0.69 | 0.64 / 0.76 | 0.67 / 0.79 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.10 / 0.16 | 0.25 / 0.32 | 0.45 / 0.56 | 0.63 / 0.72 | 0.72 / 0.81 | 0.70 / 0.81 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.14 | 0.07 / 0.21 | 0.14 / 0.24 | 0.29 / 0.50 | 0.64 / 0.78 | 0.86 / 0.86 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.12 | 0.10 / 0.12 | 0.27 / 0.31 | 0.51 / 0.55 | 0.62 / 0.68 | 0.69 / 0.77 |
| QAE++ full score [as designed: clean training set] | 0.03 / 0.07 | 0.04 / 0.06 | 0.04 / 0.01 | 0.05 / 0.02 | 0.08 / 0.22 | 0.11 / 0.24 |
| QAE++ fidelity only [as designed: clean training set] | 0.01 / 0.01 | 0.00 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [poisoned training set] | 0.04 / 0.08 | 0.04 / 0.08 | 0.05 / 0.08 | 0.06 / 0.01 | 0.10 / 0.23 | 0.12 / 0.33 |
| QAE++ fidelity only [poisoned training set] | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [trusted set only] | 0.07 / 0.11 | 0.09 / 0.11 | 0.10 / 0.20 | 0.19 / 0.57 | 0.42 / 0.53 | 0.59 / 0.76 |
| QAE++ fidelity only [trusted set only] | 0.17 / 0.32 | 0.27 / 0.26 | 0.34 / 0.35 | 0.41 / 0.46 | 0.42 / 0.47 | 0.43 / 0.46 |
| QSentry-ICA (best d,K) | 0.06 / 0.41 | 0.11 / 0.47 | 0.35 / 0.56 | 0.53 / 0.66 | 0.61 / 0.71 | 0.63 / 0.72 |
| QSentry-PCA (best d,K) | 0.06 / 0.39 | 0.11 / 0.45 | 0.30 / 0.52 | 0.47 / 0.60 | 0.53 / 0.64 | 0.55 / 0.66 |
| Spectral signature | 0.06 / 0.36 | 0.12 / 0.42 | 0.24 / 0.51 | 0.44 / 0.57 | 0.48 / 0.59 | 0.52 / 0.61 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.570 ± 0.085 | 0.677 ± 0.073 | 0.801 ± 0.056 | 0.930 ± 0.038 | 0.972 ± 0.008 | 0.994 ± 0.003 |
| Shadow, input state, Z only + IF  [ablation] | 0.541 ± 0.058 | 0.690 ± 0.073 | 0.830 ± 0.035 | 0.892 ± 0.005 | 0.926 ± 0.019 | 0.939 ± 0.018 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.565 ± 0.046 | 0.716 ± 0.077 | 0.858 ± 0.024 | 0.924 ± 0.012 | 0.956 ± 0.018 | 0.956 ± 0.010 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.573 ± 0.067 | 0.538 ± 0.048 | 0.639 ± 0.069 | 0.763 ± 0.040 | 0.927 ± 0.020 | 0.970 ± 0.014 |
| Readout (Z, model output) + IF  [reference-set control] | 0.544 ± 0.075 | 0.573 ± 0.054 | 0.714 ± 0.039 | 0.852 ± 0.023 | 0.898 ± 0.020 | 0.914 ± 0.015 |
| QAE++ full score [as designed: clean training set] | 0.461 ± 0.024 | 0.488 ± 0.072 | 0.452 ± 0.081 | 0.563 ± 0.034 | 0.670 ± 0.045 | 0.686 ± 0.022 |
| QAE++ fidelity only [as designed: clean training set] | 0.423 ± 0.030 | 0.373 ± 0.031 | 0.366 ± 0.038 | 0.373 ± 0.029 | 0.377 ± 0.027 | 0.381 ± 0.022 |
| QAE++ full score [poisoned training set] | 0.470 ± 0.085 | 0.446 ± 0.070 | 0.453 ± 0.068 | 0.566 ± 0.063 | 0.648 ± 0.027 | 0.652 ± 0.049 |
| QAE++ fidelity only [poisoned training set] | 0.416 ± 0.034 | 0.375 ± 0.034 | 0.358 ± 0.041 | 0.377 ± 0.030 | 0.383 ± 0.027 | 0.387 ± 0.025 |
| QAE++ full score [trusted set only] | 0.600 ± 0.050 | 0.672 ± 0.020 | 0.775 ± 0.040 | 0.871 ± 0.016 | 0.923 ± 0.015 | 0.946 ± 0.012 |
| QAE++ fidelity only [trusted set only] | 0.628 ± 0.048 | 0.729 ± 0.032 | 0.811 ± 0.040 | 0.874 ± 0.035 | 0.883 ± 0.026 | 0.891 ± 0.023 |
| QSentry-ICA (best d,K) | 0.600 ± 0.055 | 0.606 ± 0.111 | 0.639 ± 0.103 | 0.689 ± 0.106 | 0.709 ± 0.092 | 0.697 ± 0.088 |
| QSentry-PCA (best d,K) | 0.544 ± 0.109 | 0.575 ± 0.073 | 0.638 ± 0.051 | 0.671 ± 0.142 | 0.734 ± 0.095 | 0.758 ± 0.070 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -6.44 | -0.001 | -0.212 |
| <X3X4> | -1.91 | +0.222 | -0.021 |
| <X4> | -1.86 | +0.224 | -0.019 |
| <Z5Z6> | +1.80 | -0.216 | +0.351 |
| <X1> | +1.59 | +0.160 | +0.392 |
| <X1X2> | +1.19 | +0.291 | +0.453 |
| <Z5> | +1.12 | -0.079 | +0.141 |
| <X5X6> | -1.07 | +0.173 | +0.047 |
| <X7> | -1.03 | +0.818 | +0.722 |
| <Z4Z5> | -1.00 | -0.669 | -0.860 |
| <X6Z7> | -0.94 | +0.003 | -0.057 |
| <Z0Z1> | +0.90 | -0.478 | -0.292 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

