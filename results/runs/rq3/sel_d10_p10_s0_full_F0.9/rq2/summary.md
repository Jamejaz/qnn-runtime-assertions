# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.875, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.846, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.974, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.560 | 0.677 | 0.839 | 0.954 | 0.995 | 0.987 |
| Shadow, input state, Z only + IF  [ablation] | 0.578 | 0.701 | 0.802 | 0.899 | 0.935 | 0.952 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.575 | 0.702 | 0.852 | 0.955 | 0.988 | 0.959 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.488 | 0.521 | 0.612 | 0.820 | 0.942 | 0.989 |
| Readout (Z, model output) + IF  [reference-set control] | 0.531 | 0.552 | 0.701 | 0.819 | 0.873 | 0.896 |
| QAE++ full score [as designed: clean training set] | 0.426 | 0.411 | 0.440 | 0.501 | 0.535 | 0.557 |
| QAE++ fidelity only [as designed: clean training set] | 0.402 | 0.341 | 0.315 | 0.305 | 0.300 | 0.301 |
| QAE++ full score [poisoned training set] | 0.445 | 0.441 | 0.454 | 0.507 | 0.525 | 0.528 |
| QAE++ fidelity only [poisoned training set] | 0.434 | 0.382 | 0.341 | 0.333 | 0.334 | 0.330 |
| QAE++ full score [trusted set only] | 0.590 | 0.632 | 0.692 | 0.772 | 0.808 | 0.819 |
| QAE++ fidelity only [trusted set only] | 0.605 | 0.701 | 0.762 | 0.802 | 0.813 | 0.816 |
| QSentry-ICA (best d,K) | 0.518 | 0.628 | 0.725 | 0.741 | 0.767 | 0.808 |
| QSentry-PCA (best d,K) | 0.528 | 0.528 | 0.697 | 0.743 | 0.754 | 0.778 |
| Spectral signature | 0.491 | 0.522 | 0.669 | 0.743 | 0.763 | 0.769 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.08 / 0.15 | 0.18 / 0.33 | 0.44 / 0.58 | 0.78 / 0.82 | 0.98 / 0.93 | 0.95 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.10 / 0.12 | 0.25 / 0.40 | 0.34 / 0.51 | 0.55 / 0.71 | 0.69 / 0.79 | 0.74 / 0.83 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.09 / 0.16 | 0.24 / 0.32 | 0.47 / 0.59 | 0.79 / 0.83 | 0.94 / 0.89 | 0.74 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.11 | 0.05 / 0.04 | 0.10 / 0.20 | 0.33 / 0.54 | 0.68 / 0.80 | 0.95 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.14 | 0.09 / 0.05 | 0.21 / 0.33 | 0.40 / 0.54 | 0.51 / 0.61 | 0.56 / 0.69 |
| QAE++ full score [as designed: clean training set] | 0.04 / 0.07 | 0.05 / 0.05 | 0.04 / 0.08 | 0.06 / 0.05 | 0.08 / 0.22 | 0.10 / 0.21 |
| QAE++ fidelity only [as designed: clean training set] | 0.01 / 0.01 | 0.00 / 0.01 | 0.00 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [poisoned training set] | 0.05 / 0.09 | 0.04 / 0.07 | 0.05 / 0.07 | 0.08 / 0.14 | 0.11 / 0.28 | 0.12 / 0.22 |
| QAE++ fidelity only [poisoned training set] | 0.01 / 0.02 | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [trusted set only] | 0.05 / 0.12 | 0.05 / 0.05 | 0.07 / 0.11 | 0.10 / 0.15 | 0.13 / 0.44 | 0.16 / 0.42 |
| QAE++ fidelity only [trusted set only] | 0.12 / 0.24 | 0.18 / 0.18 | 0.22 / 0.23 | 0.26 / 0.31 | 0.26 / 0.27 | 0.26 / 0.31 |
| QSentry-ICA (best d,K) | 0.05 / 0.39 | 0.15 / 0.44 | 0.35 / 0.53 | 0.22 / 0.56 | 0.21 / 0.59 | 0.58 / 0.67 |
| QSentry-PCA (best d,K) | 0.06 / 0.39 | 0.06 / 0.39 | 0.33 / 0.53 | 0.46 / 0.59 | 0.50 / 0.63 | 0.54 / 0.64 |
| Spectral signature | 0.04 / 0.35 | 0.06 / 0.37 | 0.24 / 0.49 | 0.41 / 0.55 | 0.45 / 0.56 | 0.47 / 0.57 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.593 ± 0.074 | 0.706 ± 0.062 | 0.865 ± 0.025 | 0.970 ± 0.012 | 0.995 ± 0.002 | 0.990 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.561 ± 0.064 | 0.718 ± 0.058 | 0.804 ± 0.048 | 0.905 ± 0.026 | 0.931 ± 0.021 | 0.946 ± 0.016 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.565 ± 0.044 | 0.676 ± 0.087 | 0.848 ± 0.031 | 0.957 ± 0.012 | 0.985 ± 0.007 | 0.959 ± 0.008 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.509 ± 0.033 | 0.521 ± 0.062 | 0.606 ± 0.027 | 0.839 ± 0.029 | 0.951 ± 0.012 | 0.987 ± 0.005 |
| Readout (Z, model output) + IF  [reference-set control] | 0.556 ± 0.082 | 0.597 ± 0.022 | 0.719 ± 0.034 | 0.823 ± 0.071 | 0.874 ± 0.036 | 0.898 ± 0.030 |
| QAE++ full score [as designed: clean training set] | 0.419 ± 0.055 | 0.360 ± 0.035 | 0.438 ± 0.054 | 0.461 ± 0.031 | 0.534 ± 0.071 | 0.550 ± 0.047 |
| QAE++ fidelity only [as designed: clean training set] | 0.400 ± 0.025 | 0.315 ± 0.049 | 0.290 ± 0.050 | 0.293 ± 0.061 | 0.284 ± 0.060 | 0.281 ± 0.055 |
| QAE++ full score [poisoned training set] | 0.476 ± 0.039 | 0.416 ± 0.064 | 0.441 ± 0.047 | 0.449 ± 0.048 | 0.513 ± 0.040 | 0.521 ± 0.025 |
| QAE++ fidelity only [poisoned training set] | 0.447 ± 0.020 | 0.356 ± 0.044 | 0.328 ± 0.050 | 0.322 ± 0.060 | 0.319 ± 0.047 | 0.321 ± 0.053 |
| QAE++ full score [trusted set only] | 0.608 ± 0.050 | 0.626 ± 0.064 | 0.710 ± 0.042 | 0.753 ± 0.044 | 0.829 ± 0.011 | 0.835 ± 0.019 |
| QAE++ fidelity only [trusted set only] | 0.629 ± 0.048 | 0.703 ± 0.061 | 0.785 ± 0.042 | 0.807 ± 0.043 | 0.844 ± 0.026 | 0.842 ± 0.031 |
| QSentry-ICA (best d,K) | 0.572 ± 0.018 | 0.628 ± 0.083 | 0.656 ± 0.058 | 0.682 ± 0.058 | 0.701 ± 0.047 | 0.715 ± 0.036 |
| QSentry-PCA (best d,K) | 0.540 ± 0.041 | 0.539 ± 0.072 | 0.630 ± 0.070 | 0.570 ± 0.056 | 0.645 ± 0.045 | 0.585 ± 0.061 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | -6.72 | +0.000 | -0.094 |
| <Z4Y5> | -5.31 | +0.000 | -0.084 |
| <Y7> | +4.64 | +0.000 | +0.062 |
| <Y5X6> | +3.95 | +0.000 | +0.042 |
| <Y1Z2> | +3.60 | +0.000 | +0.060 |
| <Y1> | +3.26 | +0.000 | +0.033 |
| <Z3X4> | +3.09 | -0.001 | +0.064 |
| <Y4Z5> | -2.93 | +0.000 | -0.096 |
| <Y2Z3> | -2.79 | +0.000 | -0.046 |
| <Y0X1> | +2.78 | +0.000 | +0.065 |
| <Y0> | +2.70 | +0.000 | +0.068 |
| <X7Y0> | +2.51 | +0.000 | +0.060 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

