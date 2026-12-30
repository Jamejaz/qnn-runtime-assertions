# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 3000 samples labelled 0, 500 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 5 (check: {"5": {"acc_reconstruction": 0.962, "acc_original": 0.997}, "6": {"acc_reconstruction": 0.663, "acc_original": 0.997}, "7": {"acc_reconstruction": 0.761, "acc_original": 0.997}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.734 | 0.906 | 0.978 | 0.996 | 0.999 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.581 | 0.807 | 0.960 | 0.992 | 0.999 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.849 | 0.945 | 0.988 | 0.997 | 0.999 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.551 | 0.571 | 0.713 | 0.931 | 0.987 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.529 | 0.592 | 0.697 | 0.898 | 0.969 | 0.996 |
| QAE++ full score [as designed: clean training set] | 0.512 | 0.521 | 0.529 | 0.513 | 0.540 | 0.636 |
| QAE++ fidelity only [as designed: clean training set] | 0.513 | 0.522 | 0.543 | 0.529 | 0.532 | 0.528 |
| QAE++ full score [poisoned training set] | 0.548 | 0.576 | 0.621 | 0.614 | 0.635 | 0.759 |
| QAE++ fidelity only [poisoned training set] | 0.552 | 0.584 | 0.641 | 0.641 | 0.647 | 0.643 |
| QAE++ full score [trusted set only] | 0.893 | 0.956 | 0.963 | 0.937 | 0.897 | 0.991 |
| QAE++ fidelity only [trusted set only] | 0.897 | 0.974 | 0.995 | 0.999 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.579 | 0.690 | 0.913 | 0.985 | 0.997 | 1.000 |
| QSentry-PCA (best d,K) | 0.539 | 0.456 | 0.866 | 0.977 | 0.992 | 0.998 |
| Spectral signature | 0.483 | 0.567 | 0.805 | 0.932 | 0.964 | 0.978 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.29 / 0.25 | 0.73 / 0.73 | 0.90 / 0.80 | 0.98 / 0.90 | 1.00 / 0.92 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.16 / 0.20 | 0.48 / 0.56 | 0.86 / 0.76 | 0.97 / 0.89 | 0.99 / 0.85 | 1.00 / 0.92 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.57 / 0.62 | 0.82 / 0.76 | 0.95 / 0.87 | 0.98 / 0.92 | 1.00 / 0.92 | 1.00 / 0.94 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.02 | 0.09 / 0.16 | 0.22 / 0.29 | 0.76 / 0.77 | 0.95 / 0.85 | 1.00 / 0.89 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.10 | 0.09 / 0.06 | 0.17 / 0.27 | 0.51 / 0.47 | 0.86 / 0.77 | 1.00 / 0.89 |
| QAE++ full score [as designed: clean training set] | 0.08 / 0.09 | 0.10 / 0.16 | 0.05 / 0.16 | 0.08 / 0.10 | 0.07 / 0.10 | 0.43 / 0.48 |
| QAE++ fidelity only [as designed: clean training set] | 0.08 / 0.07 | 0.11 / 0.12 | 0.18 / 0.27 | 0.27 / 0.35 | 0.30 / 0.40 | 0.31 / 0.38 |
| QAE++ full score [poisoned training set] | 0.11 / 0.14 | 0.14 / 0.20 | 0.07 / 0.31 | 0.06 / 0.11 | 0.07 / 0.09 | 0.56 / 0.59 |
| QAE++ fidelity only [poisoned training set] | 0.10 / 0.11 | 0.17 / 0.25 | 0.30 / 0.39 | 0.40 / 0.49 | 0.44 / 0.50 | 0.46 / 0.52 |
| QAE++ full score [trusted set only] | 0.76 / 0.74 | 0.88 / 0.83 | 0.81 / 0.80 | 0.47 / 0.73 | 0.24 / 0.23 | 1.00 / 0.88 |
| QAE++ fidelity only [trusted set only] | 0.80 / 0.78 | 0.91 / 0.87 | 0.98 / 0.87 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.88 |
| QSentry-ICA (best d,K) | 0.10 / 0.30 | 0.14 / 0.37 | 0.66 / 0.65 | 0.93 / 0.91 | 0.98 / 0.93 | 1.00 / 0.94 |
| QSentry-PCA (best d,K) | 0.06 / 0.27 | 0.04 / 0.18 | 0.49 / 0.55 | 0.90 / 0.86 | 0.95 / 0.94 | 1.00 / 0.93 |
| Spectral signature | 0.06 / 0.20 | 0.08 / 0.26 | 0.45 / 0.52 | 0.80 / 0.68 | 0.89 / 0.74 | 0.94 / 0.76 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.809 ± 0.132 | 0.877 ± 0.124 | 0.986 ± 0.031 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.600 ± 0.138 | 0.871 ± 0.080 | 0.984 ± 0.033 | 0.992 ± 0.013 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.819 ± 0.214 | 0.974 ± 0.031 | 0.997 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.460 ± 0.145 | 0.625 ± 0.142 | 0.827 ± 0.201 | 0.931 ± 0.099 | 0.997 ± 0.009 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.521 ± 0.077 | 0.583 ± 0.125 | 0.648 ± 0.103 | 0.936 ± 0.098 | 0.980 ± 0.029 | 1.000 ± 0.001 |
| QAE++ full score [as designed: clean training set] | 0.532 ± 0.135 | 0.469 ± 0.191 | 0.457 ± 0.271 | 0.503 ± 0.373 | 0.533 ± 0.250 | 0.552 ± 0.243 |
| QAE++ fidelity only [as designed: clean training set] | 0.525 ± 0.121 | 0.450 ± 0.209 | 0.457 ± 0.256 | 0.503 ± 0.291 | 0.452 ± 0.287 | 0.447 ± 0.301 |
| QAE++ full score [poisoned training set] | 0.488 ± 0.165 | 0.467 ± 0.163 | 0.615 ± 0.119 | 0.560 ± 0.330 | 0.597 ± 0.191 | 0.709 ± 0.168 |
| QAE++ fidelity only [poisoned training set] | 0.533 ± 0.166 | 0.487 ± 0.168 | 0.572 ± 0.278 | 0.580 ± 0.281 | 0.573 ± 0.304 | 0.575 ± 0.291 |
| QAE++ full score [trusted set only] | 0.842 ± 0.164 | 0.962 ± 0.014 | 0.976 ± 0.011 | 0.902 ± 0.018 | 0.868 ± 0.066 | 0.988 ± 0.008 |
| QAE++ fidelity only [trusted set only] | 0.853 ± 0.142 | 0.995 ± 0.009 | 0.999 ± 0.003 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.701 ± 0.108 | 0.749 ± 0.111 | 0.910 ± 0.020 | 0.900 ± 0.072 | 0.997 ± 0.008 | 1.000 ± 0.000 |
| QSentry-PCA (best d,K) | 0.684 ± 0.069 | 0.687 ± 0.176 | 0.912 ± 0.023 | 0.923 ± 0.064 | 0.997 ± 0.008 | 1.000 ± 0.000 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.999.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z5X6> | -19.18 | -0.000 | -0.014 |
| <Z4X5> | +14.63 | -0.000 | +0.012 |
| <Z0X1> | +11.52 | -0.000 | +0.051 |
| <X5Z6> | +8.50 | +0.000 | +0.010 |
| <X1Z2> | +5.50 | -0.000 | +0.045 |
| <Z6X7> | -4.70 | +0.000 | -0.007 |
| <Z3Z4> | +4.59 | +0.375 | +0.879 |
| <Z2Z3> | +4.55 | +0.374 | +0.876 |
| <Z4Z5> | +4.55 | +0.374 | +0.876 |
| <Z2X3> | -4.47 | -0.000 | -0.008 |
| <Z5Z6> | +4.35 | +0.369 | +0.864 |
| <Z1Z2> | +4.35 | +0.369 | +0.863 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

