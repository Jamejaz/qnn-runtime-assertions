# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.912, "acc_original": 0.982}, "6": {"acc_reconstruction": 0.925, "acc_original": 0.982}, "7": {"acc_reconstruction": 0.976, "acc_original": 0.982}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.555 | 0.684 | 0.849 | 0.953 | 0.984 | 0.996 |
| Shadow, input state, Z only + IF  [ablation] | 0.574 | 0.703 | 0.839 | 0.921 | 0.960 | 0.971 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.596 | 0.726 | 0.909 | 0.973 | 0.986 | 0.988 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.508 | 0.545 | 0.601 | 0.749 | 0.926 | 0.979 |
| Readout (Z, model output) + IF  [reference-set control] | 0.524 | 0.558 | 0.633 | 0.778 | 0.831 | 0.844 |
| QAE++ full score [as designed: clean training set] | 0.503 | 0.522 | 0.557 | 0.624 | 0.661 | 0.681 |
| QAE++ fidelity only [as designed: clean training set] | 0.509 | 0.522 | 0.508 | 0.505 | 0.503 | 0.503 |
| QAE++ full score [poisoned training set] | 0.487 | 0.499 | 0.530 | 0.590 | 0.615 | 0.623 |
| QAE++ fidelity only [poisoned training set] | 0.483 | 0.482 | 0.472 | 0.480 | 0.480 | 0.479 |
| QAE++ full score [trusted set only] | 0.665 | 0.736 | 0.821 | 0.923 | 0.950 | 0.960 |
| QAE++ fidelity only [trusted set only] | 0.702 | 0.842 | 0.926 | 0.955 | 0.961 | 0.964 |
| QSentry-ICA (best d,K) | 0.517 | 0.618 | 0.725 | 0.806 | 0.839 | 0.853 |
| QSentry-PCA (best d,K) | 0.497 | 0.550 | 0.653 | 0.742 | 0.796 | 0.810 |
| Spectral signature | 0.506 | 0.507 | 0.540 | 0.572 | 0.584 | 0.588 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.14 | 0.20 / 0.34 | 0.49 / 0.62 | 0.77 / 0.81 | 0.91 / 0.90 | 0.99 / 0.89 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.23 / 0.38 | 0.40 / 0.56 | 0.61 / 0.75 | 0.78 / 0.84 | 0.83 / 0.86 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.12 / 0.20 | 0.24 / 0.31 | 0.59 / 0.69 | 0.85 / 0.87 | 0.93 / 0.89 | 0.94 / 0.87 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.08 | 0.06 / 0.10 | 0.09 / 0.22 | 0.22 / 0.40 | 0.65 / 0.77 | 0.87 / 0.84 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.18 | 0.08 / 0.19 | 0.10 / 0.20 | 0.25 / 0.40 | 0.36 / 0.59 | 0.32 / 0.50 |
| QAE++ full score [as designed: clean training set] | 0.06 / 0.07 | 0.06 / 0.13 | 0.06 / 0.11 | 0.07 / 0.21 | 0.12 / 0.07 | 0.15 / 0.25 |
| QAE++ fidelity only [as designed: clean training set] | 0.03 / 0.03 | 0.01 / 0.02 | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [poisoned training set] | 0.05 / 0.12 | 0.05 / 0.15 | 0.06 / 0.13 | 0.09 / 0.19 | 0.14 / 0.17 | 0.15 / 0.22 |
| QAE++ fidelity only [poisoned training set] | 0.02 / 0.02 | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |
| QAE++ full score [trusted set only] | 0.08 / 0.13 | 0.07 / 0.14 | 0.12 / 0.26 | 0.36 / 0.73 | 0.62 / 0.82 | 0.74 / 0.83 |
| QAE++ fidelity only [trusted set only] | 0.23 / 0.40 | 0.41 / 0.40 | 0.58 / 0.56 | 0.71 / 0.71 | 0.74 / 0.74 | 0.75 / 0.74 |
| QSentry-ICA (best d,K) | 0.05 / 0.38 | 0.12 / 0.43 | 0.19 / 0.55 | 0.43 / 0.59 | 0.62 / 0.70 | 0.62 / 0.71 |
| QSentry-PCA (best d,K) | 0.06 / 0.36 | 0.07 / 0.35 | 0.21 / 0.46 | 0.37 / 0.52 | 0.45 / 0.54 | 0.48 / 0.55 |
| Spectral signature | 0.05 / 0.36 | 0.05 / 0.36 | 0.06 / 0.39 | 0.10 / 0.41 | 0.11 / 0.42 | 0.12 / 0.42 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.617 ± 0.078 | 0.722 ± 0.039 | 0.873 ± 0.042 | 0.979 ± 0.007 | 0.993 ± 0.004 | 0.999 ± 0.001 |
| Shadow, input state, Z only + IF  [ablation] | 0.565 ± 0.065 | 0.725 ± 0.081 | 0.844 ± 0.055 | 0.937 ± 0.027 | 0.965 ± 0.015 | 0.976 ± 0.010 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.612 ± 0.111 | 0.726 ± 0.074 | 0.902 ± 0.036 | 0.973 ± 0.011 | 0.987 ± 0.006 | 0.989 ± 0.006 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.526 ± 0.033 | 0.545 ± 0.054 | 0.592 ± 0.079 | 0.749 ± 0.036 | 0.929 ± 0.021 | 0.979 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.510 ± 0.088 | 0.548 ± 0.059 | 0.679 ± 0.028 | 0.793 ± 0.087 | 0.864 ± 0.043 | 0.867 ± 0.044 |
| QAE++ full score [as designed: clean training set] | 0.490 ± 0.057 | 0.500 ± 0.033 | 0.560 ± 0.056 | 0.657 ± 0.033 | 0.674 ± 0.016 | 0.689 ± 0.020 |
| QAE++ fidelity only [as designed: clean training set] | 0.508 ± 0.036 | 0.506 ± 0.037 | 0.509 ± 0.024 | 0.505 ± 0.016 | 0.502 ± 0.025 | 0.502 ± 0.021 |
| QAE++ full score [poisoned training set] | 0.485 ± 0.050 | 0.536 ± 0.046 | 0.521 ± 0.038 | 0.604 ± 0.040 | 0.634 ± 0.034 | 0.626 ± 0.031 |
| QAE++ fidelity only [poisoned training set] | 0.494 ± 0.048 | 0.467 ± 0.032 | 0.477 ± 0.029 | 0.490 ± 0.024 | 0.491 ± 0.023 | 0.490 ± 0.020 |
| QAE++ full score [trusted set only] | 0.637 ± 0.038 | 0.739 ± 0.035 | 0.832 ± 0.030 | 0.935 ± 0.014 | 0.965 ± 0.003 | 0.970 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.687 ± 0.039 | 0.808 ± 0.034 | 0.920 ± 0.028 | 0.957 ± 0.007 | 0.961 ± 0.002 | 0.964 ± 0.004 |
| QSentry-ICA (best d,K) | 0.606 ± 0.049 | 0.636 ± 0.094 | 0.728 ± 0.055 | 0.689 ± 0.048 | 0.649 ± 0.076 | 0.691 ± 0.076 |
| QSentry-PCA (best d,K) | 0.555 ± 0.078 | 0.636 ± 0.069 | 0.559 ± 0.132 | 0.534 ± 0.152 | 0.445 ± 0.093 | 0.524 ± 0.072 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.998.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3X4> | -3.20 | -0.001 | -0.159 |
| <X5Z6> | +2.92 | +0.029 | +0.186 |
| <Z5Z6> | +2.61 | -0.216 | +0.431 |
| <X3> | -2.34 | +0.848 | +0.698 |
| <X3X4> | -2.23 | +0.222 | -0.056 |
| <X4> | -2.20 | +0.224 | -0.054 |
| <X7> | -1.71 | +0.818 | +0.665 |
| <X5X6> | -1.67 | +0.173 | -0.025 |
| <Z3> | -1.60 | +0.012 | -0.113 |
| <Y4Y5> | -1.38 | +0.388 | +0.143 |
| <Z7> | -1.26 | +0.002 | -0.154 |
| <X4X5> | -1.18 | +0.390 | +0.154 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 1024 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

