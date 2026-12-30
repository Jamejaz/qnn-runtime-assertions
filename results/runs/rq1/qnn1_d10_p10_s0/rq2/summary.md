# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.685, "acc_original": 0.978}, "6": {"acc_reconstruction": 0.903, "acc_original": 0.978}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.978}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.802 | 0.941 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.597 | 0.745 | 0.917 | 0.976 | 0.990 | 0.990 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.834 | 0.994 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.531 | 0.626 | 0.825 | 0.965 | 0.992 |
| Readout (Z, model output) + IF  [reference-set control] | 0.491 | 0.504 | 0.573 | 0.636 | 0.700 | 0.725 |
| QAE++ full score [as designed: clean training set] | 0.916 | 0.917 | 0.944 | 0.982 | 0.992 | 0.994 |
| QAE++ fidelity only [as designed: clean training set] | 0.974 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.533 | 0.517 | 0.439 | 0.448 | 0.474 | 0.492 |
| QAE++ fidelity only [poisoned training set] | 0.573 | 0.606 | 0.597 | 0.598 | 0.596 | 0.597 |
| QAE++ full score [trusted set only] | 0.814 | 0.864 | 0.899 | 0.948 | 0.963 | 0.972 |
| QAE++ fidelity only [trusted set only] | 0.878 | 0.983 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.584 | 0.654 | 0.765 | 0.840 | 0.854 | 0.925 |
| QSentry-PCA (best d,K) | 0.501 | 0.663 | 0.376 | 0.312 | 0.292 | 0.288 |
| Spectral signature | 0.475 | 0.443 | 0.397 | 0.372 | 0.349 | 0.342 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.34 / 0.49 | 0.71 / 0.79 | 1.00 / 0.91 | 1.00 / 0.95 | 1.00 / 0.88 | 1.00 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.11 / 0.18 | 0.28 / 0.42 | 0.63 / 0.75 | 0.88 / 0.88 | 0.95 / 0.89 | 0.95 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.41 / 0.56 | 0.97 / 0.92 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.89 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.09 | 0.06 / 0.14 | 0.12 / 0.16 | 0.35 / 0.44 | 0.80 / 0.85 | 0.97 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.04 / 0.09 | 0.05 / 0.08 | 0.09 / 0.22 | 0.12 / 0.13 | 0.18 / 0.36 | 0.20 / 0.35 |
| QAE++ full score [as designed: clean training set] | 0.31 / 0.58 | 0.23 / 0.52 | 0.35 / 0.38 | 1.00 / 0.91 | 1.00 / 0.89 | 1.00 / 0.89 |
| QAE++ fidelity only [as designed: clean training set] | 0.88 / 0.88 | 1.00 / 0.93 | 1.00 / 0.91 | 1.00 / 0.90 | 1.00 / 0.91 | 1.00 / 0.93 |
| QAE++ full score [poisoned training set] | 0.05 / 0.08 | 0.04 / 0.07 | 0.01 / 0.04 | 0.01 / 0.02 | 0.00 / 0.01 | 0.00 / 0.00 |
| QAE++ fidelity only [poisoned training set] | 0.05 / 0.08 | 0.04 / 0.06 | 0.03 / 0.04 | 0.04 / 0.07 | 0.04 / 0.05 | 0.04 / 0.07 |
| QAE++ full score [trusted set only] | 0.14 / 0.17 | 0.14 / 0.19 | 0.21 / 0.39 | 0.39 / 0.89 | 0.72 / 0.92 | 0.99 / 0.87 |
| QAE++ fidelity only [trusted set only] | 0.55 / 0.69 | 0.92 / 0.88 | 1.00 / 0.90 | 1.00 / 0.95 | 1.00 / 0.93 | 1.00 / 0.93 |
| QSentry-ICA (best d,K) | 0.07 / 0.43 | 0.11 / 0.45 | 0.21 / 0.58 | 0.35 / 0.66 | 0.35 / 0.68 | 0.71 / 0.79 |
| QSentry-PCA (best d,K) | 0.04 / 0.37 | 0.12 / 0.46 | 0.01 / 0.25 | 0.00 / 0.12 | 0.00 / 0.10 | 0.00 / 0.08 |
| Spectral signature | 0.03 / 0.34 | 0.02 / 0.30 | 0.01 / 0.27 | 0.01 / 0.25 | 0.00 / 0.22 | 0.00 / 0.21 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.786 ± 0.059 | 0.947 ± 0.024 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.543 ± 0.055 | 0.743 ± 0.045 | 0.926 ± 0.034 | 0.971 ± 0.013 | 0.989 ± 0.006 | 0.989 ± 0.003 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.845 ± 0.045 | 0.993 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.592 ± 0.061 | 0.502 ± 0.076 | 0.634 ± 0.066 | 0.837 ± 0.035 | 0.952 ± 0.026 | 0.993 ± 0.003 |
| Readout (Z, model output) + IF  [reference-set control] | 0.490 ± 0.073 | 0.546 ± 0.053 | 0.611 ± 0.102 | 0.667 ± 0.040 | 0.737 ± 0.044 | 0.793 ± 0.033 |
| QAE++ full score [as designed: clean training set] | 0.911 ± 0.027 | 0.911 ± 0.010 | 0.953 ± 0.009 | 0.997 ± 0.001 | 0.998 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.972 ± 0.019 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.584 ± 0.083 | 0.524 ± 0.053 | 0.456 ± 0.060 | 0.477 ± 0.025 | 0.520 ± 0.025 | 0.536 ± 0.023 |
| QAE++ fidelity only [poisoned training set] | 0.571 ± 0.038 | 0.605 ± 0.023 | 0.596 ± 0.033 | 0.601 ± 0.034 | 0.608 ± 0.031 | 0.604 ± 0.029 |
| QAE++ full score [trusted set only] | 0.805 ± 0.023 | 0.869 ± 0.008 | 0.900 ± 0.019 | 0.961 ± 0.007 | 0.986 ± 0.002 | 0.987 ± 0.002 |
| QAE++ fidelity only [trusted set only] | 0.853 ± 0.042 | 0.977 ± 0.012 | 0.999 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.596 ± 0.071 | 0.718 ± 0.052 | 0.720 ± 0.062 | 0.828 ± 0.068 | 0.846 ± 0.033 | 0.864 ± 0.038 |
| QSentry-PCA (best d,K) | 0.620 ± 0.058 | 0.711 ± 0.079 | 0.728 ± 0.060 | 0.418 ± 0.077 | 0.846 ± 0.032 | 0.561 ± 0.324 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.995.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -10.98 | +0.848 | -0.028 |
| <Y7> | -9.37 | +0.000 | -0.457 |
| <Y3> | +9.37 | +0.000 | +0.490 |
| <X2X3> | -6.69 | +0.486 | -0.135 |
| <X5Z6> | +6.64 | +0.029 | +0.353 |
| <Z4Y5> | +6.18 | +0.000 | +0.395 |
| <Z3X4> | -4.58 | -0.001 | -0.162 |
| <X6Z7> | -4.36 | +0.003 | -0.198 |
| <X2Z3> | -4.28 | +0.009 | -0.332 |
| <Z2Z3> | -4.23 | +0.165 | -0.184 |
| <Y1> | +3.88 | +0.000 | +0.100 |
| <Z2Y3> | +3.69 | +0.000 | +0.285 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

