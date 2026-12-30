# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.764, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.857, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.983, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.645 | 0.833 | 0.980 | 0.999 | 1.000 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.557 | 0.685 | 0.841 | 0.917 | 0.943 | 0.957 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.699 | 0.913 | 0.996 | 1.000 | 1.000 | 0.997 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.525 | 0.525 | 0.652 | 0.838 | 0.972 | 0.995 |
| Readout (Z, model output) + IF  [reference-set control] | 0.527 | 0.559 | 0.678 | 0.796 | 0.860 | 0.886 |
| QAE++ full score [as designed: clean training set] | 0.776 | 0.826 | 0.891 | 0.945 | 0.963 | 0.970 |
| QAE++ fidelity only [as designed: clean training set] | 0.829 | 0.961 | 0.995 | 0.999 | 0.999 | 0.999 |
| QAE++ full score [poisoned training set] | 0.564 | 0.586 | 0.606 | 0.650 | 0.655 | 0.656 |
| QAE++ fidelity only [poisoned training set] | 0.591 | 0.654 | 0.677 | 0.683 | 0.684 | 0.684 |
| QAE++ full score [trusted set only] | 0.785 | 0.833 | 0.893 | 0.943 | 0.959 | 0.965 |
| QAE++ fidelity only [trusted set only] | 0.847 | 0.973 | 0.997 | 0.999 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.536 | 0.631 | 0.717 | 0.789 | 0.848 | 0.860 |
| QSentry-PCA (best d,K) | 0.541 | 0.579 | 0.691 | 0.762 | 0.799 | 0.809 |
| Spectral signature | 0.499 | 0.505 | 0.534 | 0.603 | 0.624 | 0.670 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.14 / 0.18 | 0.40 / 0.60 | 0.90 / 0.88 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.20 / 0.35 | 0.42 / 0.55 | 0.62 / 0.77 | 0.71 / 0.80 | 0.77 / 0.83 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.21 / 0.33 | 0.60 / 0.72 | 0.98 / 0.90 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.06 | 0.06 / 0.05 | 0.12 / 0.15 | 0.40 / 0.62 | 0.84 / 0.86 | 0.99 / 0.93 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.10 | 0.08 / 0.16 | 0.18 / 0.35 | 0.33 / 0.47 | 0.46 / 0.69 | 0.54 / 0.71 |
| QAE++ full score [as designed: clean training set] | 0.11 / 0.24 | 0.09 / 0.18 | 0.15 / 0.30 | 0.28 / 0.49 | 0.92 / 0.86 | 1.00 / 0.93 |
| QAE++ fidelity only [as designed: clean training set] | 0.43 / 0.47 | 0.81 / 0.84 | 0.98 / 0.93 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.05 / 0.07 | 0.05 / 0.12 | 0.05 / 0.11 | 0.03 / 0.07 | 0.02 / 0.02 | 0.01 / 0.03 |
| QAE++ fidelity only [poisoned training set] | 0.06 / 0.05 | 0.04 / 0.10 | 0.03 / 0.04 | 0.02 / 0.02 | 0.02 / 0.04 | 0.02 / 0.02 |
| QAE++ full score [trusted set only] | 0.12 / 0.10 | 0.09 / 0.13 | 0.13 / 0.16 | 0.28 / 0.90 | 0.82 / 0.90 | 1.00 / 0.93 |
| QAE++ fidelity only [trusted set only] | 0.51 / 0.67 | 0.87 / 0.88 | 0.99 / 0.94 | 1.00 / 0.94 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.07 / 0.39 | 0.12 / 0.42 | 0.16 / 0.54 | 0.43 / 0.60 | 0.54 / 0.66 | 0.57 / 0.68 |
| QSentry-PCA (best d,K) | 0.06 / 0.40 | 0.07 / 0.44 | 0.13 / 0.51 | 0.28 / 0.56 | 0.41 / 0.58 | 0.35 / 0.61 |
| Spectral signature | 0.05 / 0.36 | 0.05 / 0.35 | 0.06 / 0.38 | 0.12 / 0.44 | 0.12 / 0.46 | 0.21 / 0.49 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.629 ± 0.066 | 0.886 ± 0.051 | 0.982 ± 0.008 | 0.999 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.544 ± 0.029 | 0.732 ± 0.069 | 0.879 ± 0.032 | 0.931 ± 0.023 | 0.941 ± 0.014 | 0.954 ± 0.016 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.707 ± 0.064 | 0.930 ± 0.040 | 0.996 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.488 ± 0.026 | 0.467 ± 0.075 | 0.638 ± 0.037 | 0.832 ± 0.027 | 0.965 ± 0.011 | 0.996 ± 0.002 |
| Readout (Z, model output) + IF  [reference-set control] | 0.551 ± 0.050 | 0.581 ± 0.046 | 0.646 ± 0.051 | 0.777 ± 0.076 | 0.852 ± 0.034 | 0.874 ± 0.036 |
| QAE++ full score [as designed: clean training set] | 0.742 ± 0.059 | 0.831 ± 0.023 | 0.893 ± 0.005 | 0.958 ± 0.005 | 0.977 ± 0.004 | 0.983 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.811 ± 0.067 | 0.957 ± 0.024 | 0.996 ± 0.003 | 0.999 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.537 ± 0.058 | 0.595 ± 0.024 | 0.608 ± 0.036 | 0.663 ± 0.041 | 0.672 ± 0.021 | 0.676 ± 0.020 |
| QAE++ fidelity only [poisoned training set] | 0.576 ± 0.048 | 0.652 ± 0.039 | 0.677 ± 0.032 | 0.692 ± 0.035 | 0.690 ± 0.029 | 0.688 ± 0.024 |
| QAE++ full score [trusted set only] | 0.755 ± 0.078 | 0.846 ± 0.017 | 0.897 ± 0.012 | 0.954 ± 0.003 | 0.979 ± 0.003 | 0.983 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.822 ± 0.058 | 0.967 ± 0.018 | 0.997 ± 0.003 | 0.999 ± 0.000 | 0.999 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.573 ± 0.060 | 0.611 ± 0.034 | 0.637 ± 0.064 | 0.695 ± 0.109 | 0.628 ± 0.078 | 0.633 ± 0.129 |
| QSentry-PCA (best d,K) | 0.553 ± 0.018 | 0.557 ± 0.063 | 0.595 ± 0.097 | 0.653 ± 0.064 | 0.664 ± 0.165 | 0.514 ± 0.205 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +14.25 | +0.000 | +0.366 |
| <Z3Y4> | -10.66 | +0.000 | -0.269 |
| <Z3X4> | -10.40 | -0.001 | -0.385 |
| <Y7> | -9.45 | +0.000 | -0.524 |
| <X3> | -5.28 | +0.848 | +0.563 |
| <X2Y3> | +5.07 | +0.000 | +0.245 |
| <X7> | -4.47 | +0.818 | +0.443 |
| <Y2> | -4.27 | +0.000 | -0.066 |
| <Y1X2> | +3.70 | +0.000 | +0.203 |
| <Y5Z6> | -3.58 | +0.000 | -0.117 |
| <X1Y2> | -3.38 | +0.000 | -0.180 |
| <Z4Y5> | +3.32 | +0.000 | +0.127 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

