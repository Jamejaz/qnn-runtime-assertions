# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.908, "acc_original": 0.981}, "6": {"acc_reconstruction": 0.857, "acc_original": 0.981}, "7": {"acc_reconstruction": 0.971, "acc_original": 0.981}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.762 | 0.921 | 0.996 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.652 | 0.889 | 0.959 | 0.983 | 0.988 | 0.992 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.811 | 0.987 | 1.000 | 1.000 | 1.000 | 1.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.519 | 0.564 | 0.690 | 0.918 | 0.986 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 | 0.580 | 0.739 | 0.871 | 0.937 | 0.950 |
| QAE++ full score [as designed: clean training set] | 0.601 | 0.608 | 0.584 | 0.630 | 0.666 | 0.681 |
| QAE++ fidelity only [as designed: clean training set] | 0.651 | 0.730 | 0.756 | 0.766 | 0.769 | 0.770 |
| QAE++ full score [poisoned training set] | 0.503 | 0.467 | 0.411 | 0.414 | 0.431 | 0.442 |
| QAE++ fidelity only [poisoned training set] | 0.520 | 0.527 | 0.518 | 0.514 | 0.511 | 0.510 |
| QAE++ full score [trusted set only] | 0.778 | 0.826 | 0.866 | 0.931 | 0.961 | 0.970 |
| QAE++ fidelity only [trusted set only] | 0.853 | 0.971 | 0.995 | 0.998 | 0.999 | 0.999 |
| QSentry-ICA (best d,K) | 0.568 | 0.716 | 0.842 | 0.932 | 0.954 | 0.967 |
| QSentry-PCA (best d,K) | 0.571 | 0.699 | 0.857 | 0.935 | 0.955 | 0.964 |
| Spectral signature | 0.485 | 0.538 | 0.604 | 0.659 | 0.705 | 0.714 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.27 / 0.42 | 0.61 / 0.73 | 0.98 / 0.93 | 1.00 / 0.95 | 1.00 / 0.93 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.15 / 0.18 | 0.53 / 0.68 | 0.75 / 0.82 | 0.91 / 0.88 | 0.95 / 0.89 | 0.99 / 0.91 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.36 / 0.50 | 0.93 / 0.91 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.17 | 0.06 / 0.07 | 0.17 / 0.31 | 0.62 / 0.74 | 0.93 / 0.91 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.09 | 0.10 / 0.10 | 0.26 / 0.31 | 0.51 / 0.65 | 0.71 / 0.78 | 0.77 / 0.80 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.09 | 0.05 / 0.05 | 0.03 / 0.06 | 0.01 / 0.02 | 0.00 / 0.01 | 0.00 / 0.00 |
| QAE++ fidelity only [as designed: clean training set] | 0.10 / 0.09 | 0.09 / 0.13 | 0.06 / 0.10 | 0.06 / 0.10 | 0.05 / 0.10 | 0.06 / 0.09 |
| QAE++ full score [poisoned training set] | 0.05 / 0.06 | 0.04 / 0.07 | 0.01 / 0.04 | 0.01 / 0.01 | 0.00 / 0.00 | 0.00 / 0.01 |
| QAE++ fidelity only [poisoned training set] | 0.03 / 0.03 | 0.01 / 0.02 | 0.01 / 0.03 | 0.01 / 0.03 | 0.01 / 0.02 | 0.01 / 0.02 |
| QAE++ full score [trusted set only] | 0.09 / 0.14 | 0.09 / 0.23 | 0.12 / 0.18 | 0.19 / 0.87 | 0.77 / 0.91 | 0.98 / 0.93 |
| QAE++ fidelity only [trusted set only] | 0.51 / 0.68 | 0.87 / 0.85 | 0.99 / 0.95 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.08 / 0.42 | 0.17 / 0.54 | 0.48 / 0.66 | 0.74 / 0.79 | 0.76 / 0.83 | 0.83 / 0.85 |
| QSentry-PCA (best d,K) | 0.08 / 0.38 | 0.15 / 0.53 | 0.49 / 0.67 | 0.73 / 0.80 | 0.81 / 0.83 | 0.82 / 0.85 |
| Spectral signature | 0.04 / 0.34 | 0.08 / 0.39 | 0.15 / 0.44 | 0.19 / 0.48 | 0.25 / 0.53 | 0.28 / 0.53 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.765 ± 0.035 | 0.914 ± 0.042 | 0.995 ± 0.003 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.638 ± 0.061 | 0.878 ± 0.023 | 0.946 ± 0.026 | 0.985 ± 0.007 | 0.990 ± 0.001 | 0.993 ± 0.002 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.793 ± 0.055 | 0.983 ± 0.006 | 1.000 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.492 ± 0.036 | 0.497 ± 0.060 | 0.685 ± 0.043 | 0.929 ± 0.035 | 0.993 ± 0.003 | 0.999 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 ± 0.035 | 0.605 ± 0.066 | 0.756 ± 0.039 | 0.906 ± 0.050 | 0.957 ± 0.014 | 0.968 ± 0.013 |
| QAE++ full score [as designed: clean training set] | 0.626 ± 0.032 | 0.606 ± 0.061 | 0.591 ± 0.018 | 0.636 ± 0.015 | 0.669 ± 0.010 | 0.680 ± 0.014 |
| QAE++ fidelity only [as designed: clean training set] | 0.643 ± 0.050 | 0.718 ± 0.037 | 0.762 ± 0.013 | 0.753 ± 0.015 | 0.748 ± 0.013 | 0.749 ± 0.016 |
| QAE++ full score [poisoned training set] | 0.507 ± 0.045 | 0.468 ± 0.041 | 0.422 ± 0.042 | 0.425 ± 0.027 | 0.447 ± 0.016 | 0.455 ± 0.017 |
| QAE++ fidelity only [poisoned training set] | 0.494 ± 0.017 | 0.512 ± 0.038 | 0.525 ± 0.021 | 0.512 ± 0.023 | 0.506 ± 0.017 | 0.507 ± 0.017 |
| QAE++ full score [trusted set only] | 0.772 ± 0.033 | 0.806 ± 0.028 | 0.867 ± 0.011 | 0.944 ± 0.002 | 0.979 ± 0.001 | 0.983 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.837 ± 0.035 | 0.966 ± 0.017 | 0.994 ± 0.003 | 0.998 ± 0.001 | 0.998 ± 0.000 | 0.998 ± 0.000 |
| QSentry-ICA (best d,K) | 0.613 ± 0.091 | 0.634 ± 0.069 | 0.706 ± 0.105 | 0.827 ± 0.067 | 0.850 ± 0.067 | 0.841 ± 0.054 |
| QSentry-PCA (best d,K) | 0.572 ± 0.064 | 0.595 ± 0.071 | 0.657 ± 0.040 | 0.822 ± 0.082 | 0.835 ± 0.065 | 0.840 ± 0.054 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.992.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X3> | -18.18 | +0.848 | -0.099 |
| <Z3> | -11.48 | +0.012 | -0.692 |
| <Y3> | -7.54 | +0.000 | -0.328 |
| <X2X3> | -6.90 | +0.486 | -0.024 |
| <X4Z5> | +5.52 | -0.096 | +0.487 |
| <X2Z3> | -5.41 | +0.009 | -0.464 |
| <X2Y3> | -4.08 | +0.000 | -0.230 |
| <Y4Y5> | -3.82 | +0.388 | +0.002 |
| <X4X5> | -3.78 | +0.390 | +0.038 |
| <X3X4> | -3.63 | +0.222 | -0.199 |
| <Y1X2> | -3.57 | +0.000 | -0.136 |
| <X7> | -3.37 | +0.818 | +0.438 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

