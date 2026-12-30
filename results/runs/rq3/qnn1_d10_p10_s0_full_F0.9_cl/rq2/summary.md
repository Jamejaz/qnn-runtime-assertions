# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.91, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.9, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.981, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.516 | 0.534 | 0.640 | 0.783 | 0.935 | 0.937 |
| Shadow, input state, Z only + IF  [ablation] | 0.498 | 0.516 | 0.628 | 0.712 | 0.807 | 0.764 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.518 | 0.534 | 0.683 | 0.825 | 0.961 | 0.867 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.503 | 0.498 | 0.516 | 0.542 | 0.626 | 0.671 |
| Readout (Z, model output) + IF  [reference-set control] | 0.516 | 0.528 | 0.541 | 0.561 | 0.599 | 0.614 |
| QAE++ full score [as designed: clean training set] | 0.512 | 0.522 | 0.473 | 0.467 | 0.473 | 0.490 |
| QAE++ fidelity only [as designed: clean training set] | 0.528 | 0.543 | 0.549 | 0.555 | 0.558 | 0.559 |
| QAE++ full score [poisoned training set] | 0.513 | 0.516 | 0.527 | 0.553 | 0.568 | 0.579 |
| QAE++ fidelity only [poisoned training set] | 0.528 | 0.568 | 0.599 | 0.626 | 0.632 | 0.634 |
| QAE++ full score [trusted set only] | 0.507 | 0.536 | 0.541 | 0.598 | 0.621 | 0.634 |
| QAE++ fidelity only [trusted set only] | 0.534 | 0.591 | 0.629 | 0.664 | 0.668 | 0.671 |
| QSentry-ICA (best d,K) | 0.535 | 0.555 | 0.530 | 0.598 | 0.555 | 0.555 |
| QSentry-PCA (best d,K) | 0.504 | 0.522 | 0.560 | 0.398 | 0.494 | 0.486 |
| Spectral signature | 0.492 | 0.501 | 0.486 | 0.491 | 0.502 | 0.500 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.06 / 0.13 | 0.07 / 0.17 | 0.12 / 0.23 | 0.24 / 0.37 | 0.62 / 0.75 | 0.51 / 0.84 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.07 | 0.06 / 0.14 | 0.11 / 0.23 | 0.12 / 0.31 | 0.15 / 0.42 | 0.11 / 0.30 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.06 / 0.11 | 0.07 / 0.08 | 0.18 / 0.25 | 0.33 / 0.46 | 0.76 / 0.86 | 0.23 / 0.61 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.13 | 0.05 / 0.17 | 0.05 / 0.15 | 0.07 / 0.26 | 0.08 / 0.21 | 0.07 / 0.24 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.13 | 0.06 / 0.16 | 0.07 / 0.15 | 0.06 / 0.08 | 0.08 / 0.17 | 0.07 / 0.22 |
| QAE++ full score [as designed: clean training set] | 0.07 / 0.14 | 0.05 / 0.15 | 0.04 / 0.06 | 0.03 / 0.05 | 0.03 / 0.05 | 0.03 / 0.10 |
| QAE++ fidelity only [as designed: clean training set] | 0.05 / 0.06 | 0.06 / 0.09 | 0.06 / 0.10 | 0.06 / 0.11 | 0.06 / 0.11 | 0.06 / 0.10 |
| QAE++ full score [poisoned training set] | 0.05 / 0.10 | 0.04 / 0.12 | 0.04 / 0.07 | 0.02 / 0.06 | 0.02 / 0.06 | 0.01 / 0.06 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.06 | 0.07 / 0.10 | 0.06 / 0.11 | 0.07 / 0.09 | 0.07 / 0.09 | 0.06 / 0.09 |
| QAE++ full score [trusted set only] | 0.05 / 0.12 | 0.05 / 0.12 | 0.03 / 0.08 | 0.02 / 0.03 | 0.02 / 0.08 | 0.02 / 0.07 |
| QAE++ fidelity only [trusted set only] | 0.07 / 0.17 | 0.09 / 0.09 | 0.09 / 0.10 | 0.09 / 0.10 | 0.09 / 0.09 | 0.10 / 0.11 |
| QSentry-ICA (best d,K) | 0.07 / 0.48 | 0.06 / 0.49 | 0.06 / 0.47 | 0.10 / 0.52 | 0.07 / 0.48 | 0.08 / 0.48 |
| QSentry-PCA (best d,K) | 0.04 / 0.46 | 0.05 / 0.47 | 0.08 / 0.50 | 0.03 / 0.36 | 0.06 / 0.36 | 0.05 / 0.35 |
| Spectral signature | 0.04 / 0.50 | 0.04 / 0.50 | 0.05 / 0.49 | 0.04 / 0.50 | 0.04 / 0.50 | 0.05 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.623 ± 0.032 | 0.604 ± 0.102 | 0.766 ± 0.010 | 0.941 ± 0.008 | 0.993 ± 0.004 | 0.994 ± 0.002 |
| Shadow, input state, Z only + IF  [ablation] | 0.576 ± 0.028 | 0.688 ± 0.058 | 0.794 ± 0.052 | 0.906 ± 0.016 | 0.952 ± 0.008 | 0.942 ± 0.010 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.584 ± 0.050 | 0.654 ± 0.087 | 0.839 ± 0.044 | 0.965 ± 0.011 | 0.996 ± 0.002 | 0.981 ± 0.004 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.439 ± 0.046 | 0.542 ± 0.058 | 0.585 ± 0.079 | 0.770 ± 0.027 | 0.906 ± 0.024 | 0.942 ± 0.015 |
| Readout (Z, model output) + IF  [reference-set control] | 0.494 ± 0.022 | 0.548 ± 0.038 | 0.618 ± 0.037 | 0.784 ± 0.010 | 0.840 ± 0.024 | 0.876 ± 0.021 |
| QAE++ full score [as designed: clean training set] | 0.467 ± 0.034 | 0.468 ± 0.029 | 0.539 ± 0.059 | 0.707 ± 0.028 | 0.790 ± 0.011 | 0.863 ± 0.022 |
| QAE++ fidelity only [as designed: clean training set] | 0.418 ± 0.032 | 0.398 ± 0.028 | 0.408 ± 0.031 | 0.401 ± 0.030 | 0.413 ± 0.028 | 0.411 ± 0.028 |
| QAE++ full score [poisoned training set] | 0.476 ± 0.044 | 0.543 ± 0.072 | 0.690 ± 0.063 | 0.879 ± 0.013 | 0.915 ± 0.026 | 0.947 ± 0.010 |
| QAE++ fidelity only [poisoned training set] | 0.518 ± 0.043 | 0.541 ± 0.042 | 0.552 ± 0.037 | 0.560 ± 0.020 | 0.585 ± 0.028 | 0.574 ± 0.022 |
| QAE++ full score [trusted set only] | 0.507 ± 0.043 | 0.624 ± 0.025 | 0.758 ± 0.027 | 0.867 ± 0.036 | 0.945 ± 0.016 | 0.967 ± 0.007 |
| QAE++ fidelity only [trusted set only] | 0.562 ± 0.035 | 0.625 ± 0.052 | 0.684 ± 0.050 | 0.708 ± 0.033 | 0.743 ± 0.025 | 0.739 ± 0.021 |
| QSentry-ICA (best d,K) | 0.565 ± 0.041 | 0.627 ± 0.037 | 0.716 ± 0.043 | 0.746 ± 0.043 | 0.787 ± 0.043 | 0.865 ± 0.034 |
| QSentry-PCA (best d,K) | 0.517 ± 0.036 | 0.533 ± 0.143 | 0.715 ± 0.047 | 0.811 ± 0.056 | 0.781 ± 0.047 | 0.791 ± 0.039 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.908.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y6X7> | -7.25 | +0.000 | -0.052 |
| <X0Y1> | -5.37 | +0.000 | -0.062 |
| <Y2X3> | -5.11 | +0.000 | -0.101 |
| <Y4> | +4.91 | +0.000 | +0.049 |
| <X3Y4> | +4.52 | +0.000 | +0.044 |
| <Z0Y1> | +4.48 | +0.000 | +0.069 |
| <Z3> | -4.39 | +0.012 | -0.221 |
| <Y2> | -4.19 | +0.000 | -0.085 |
| <Z4Y5> | +4.17 | +0.000 | +0.090 |
| <Y0Z1> | +3.86 | +0.000 | +0.091 |
| <Y6> | -3.82 | +0.000 | -0.038 |
| <Y1> | -3.81 | +0.000 | -0.055 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

