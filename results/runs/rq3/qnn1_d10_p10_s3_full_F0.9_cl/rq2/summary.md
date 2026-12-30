# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.86, "acc_original": 0.984}, "6": {"acc_reconstruction": 0.934, "acc_original": 0.984}, "7": {"acc_reconstruction": 0.99, "acc_original": 0.984}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.509 | 0.541 | 0.583 | 0.717 | 0.913 | 0.837 |
| Shadow, input state, Z only + IF  [ablation] | 0.496 | 0.529 | 0.576 | 0.631 | 0.714 | 0.728 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.500 | 0.524 | 0.643 | 0.759 | 0.929 | 0.716 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.499 | 0.518 | 0.534 | 0.576 | 0.604 | 0.686 |
| Readout (Z, model output) + IF  [reference-set control] | 0.514 | 0.504 | 0.524 | 0.589 | 0.612 | 0.644 |
| QAE++ full score [as designed: clean training set] | 0.544 | 0.563 | 0.590 | 0.658 | 0.693 | 0.708 |
| QAE++ fidelity only [as designed: clean training set] | 0.566 | 0.642 | 0.720 | 0.766 | 0.785 | 0.790 |
| QAE++ full score [poisoned training set] | 0.543 | 0.556 | 0.580 | 0.652 | 0.690 | 0.703 |
| QAE++ fidelity only [poisoned training set] | 0.562 | 0.634 | 0.712 | 0.756 | 0.778 | 0.782 |
| QAE++ full score [trusted set only] | 0.550 | 0.583 | 0.620 | 0.689 | 0.725 | 0.741 |
| QAE++ fidelity only [trusted set only] | 0.574 | 0.660 | 0.747 | 0.798 | 0.812 | 0.818 |
| QSentry-ICA (best d,K) | 0.532 | 0.522 | 0.582 | 0.570 | 0.550 | 0.629 |
| QSentry-PCA (best d,K) | 0.519 | 0.538 | 0.581 | 0.560 | 0.454 | 0.480 |
| Spectral signature | 0.497 | 0.495 | 0.485 | 0.494 | 0.502 | 0.501 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.14 | 0.07 / 0.16 | 0.09 / 0.17 | 0.18 / 0.39 | 0.56 / 0.75 | 0.25 / 0.47 |
| Shadow, input state, Z only + IF  [ablation] | 0.06 / 0.07 | 0.04 / 0.19 | 0.08 / 0.15 | 0.09 / 0.22 | 0.11 / 0.25 | 0.14 / 0.35 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.05 / 0.06 | 0.06 / 0.08 | 0.15 / 0.27 | 0.22 / 0.37 | 0.61 / 0.78 | 0.14 / 0.37 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.08 | 0.06 / 0.09 | 0.07 / 0.09 | 0.08 / 0.14 | 0.07 / 0.19 | 0.10 / 0.23 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.09 | 0.05 / 0.13 | 0.05 / 0.09 | 0.09 / 0.21 | 0.10 / 0.28 | 0.08 / 0.39 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.07 | 0.06 / 0.07 | 0.05 / 0.17 | 0.04 / 0.09 | 0.03 / 0.26 | 0.02 / 0.39 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.19 | 0.12 / 0.16 | 0.17 / 0.30 | 0.18 / 0.35 | 0.19 / 0.38 | 0.19 / 0.44 |
| QAE++ full score [poisoned training set] | 0.05 / 0.11 | 0.05 / 0.14 | 0.04 / 0.09 | 0.03 / 0.08 | 0.03 / 0.20 | 0.02 / 0.33 |
| QAE++ fidelity only [poisoned training set] | 0.08 / 0.16 | 0.11 / 0.27 | 0.15 / 0.37 | 0.17 / 0.46 | 0.17 / 0.47 | 0.16 / 0.42 |
| QAE++ full score [trusted set only] | 0.06 / 0.11 | 0.05 / 0.11 | 0.05 / 0.12 | 0.04 / 0.09 | 0.03 / 0.16 | 0.03 / 0.33 |
| QAE++ fidelity only [trusted set only] | 0.10 / 0.20 | 0.13 / 0.19 | 0.20 / 0.40 | 0.23 / 0.54 | 0.24 / 0.50 | 0.24 / 0.48 |
| QSentry-ICA (best d,K) | 0.05 / 0.48 | 0.06 / 0.47 | 0.07 / 0.52 | 0.09 / 0.50 | 0.06 / 0.49 | 0.13 / 0.56 |
| QSentry-PCA (best d,K) | 0.05 / 0.47 | 0.06 / 0.49 | 0.09 / 0.51 | 0.08 / 0.49 | 0.02 / 0.42 | 0.03 / 0.43 |
| Spectral signature | 0.06 / 0.50 | 0.06 / 0.49 | 0.04 / 0.49 | 0.04 / 0.50 | 0.04 / 0.51 | 0.03 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.564 ± 0.039 | 0.608 ± 0.037 | 0.789 ± 0.059 | 0.915 ± 0.025 | 0.992 ± 0.007 | 0.977 ± 0.009 |
| Shadow, input state, Z only + IF  [ablation] | 0.547 ± 0.083 | 0.660 ± 0.039 | 0.788 ± 0.035 | 0.881 ± 0.019 | 0.917 ± 0.029 | 0.933 ± 0.017 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.552 ± 0.047 | 0.683 ± 0.041 | 0.821 ± 0.017 | 0.924 ± 0.014 | 0.990 ± 0.004 | 0.946 ± 0.016 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.475 ± 0.046 | 0.457 ± 0.063 | 0.669 ± 0.052 | 0.758 ± 0.036 | 0.880 ± 0.016 | 0.935 ± 0.008 |
| Readout (Z, model output) + IF  [reference-set control] | 0.480 ± 0.025 | 0.631 ± 0.066 | 0.630 ± 0.067 | 0.773 ± 0.045 | 0.836 ± 0.044 | 0.885 ± 0.016 |
| QAE++ full score [as designed: clean training set] | 0.597 ± 0.026 | 0.654 ± 0.066 | 0.795 ± 0.042 | 0.931 ± 0.017 | 0.969 ± 0.007 | 0.986 ± 0.002 |
| QAE++ fidelity only [as designed: clean training set] | 0.611 ± 0.034 | 0.744 ± 0.085 | 0.829 ± 0.065 | 0.876 ± 0.039 | 0.884 ± 0.044 | 0.897 ± 0.042 |
| QAE++ full score [poisoned training set] | 0.548 ± 0.054 | 0.648 ± 0.075 | 0.740 ± 0.045 | 0.922 ± 0.014 | 0.968 ± 0.009 | 0.982 ± 0.001 |
| QAE++ fidelity only [poisoned training set] | 0.590 ± 0.038 | 0.740 ± 0.094 | 0.838 ± 0.064 | 0.893 ± 0.025 | 0.901 ± 0.030 | 0.910 ± 0.029 |
| QAE++ full score [trusted set only] | 0.585 ± 0.066 | 0.681 ± 0.057 | 0.764 ± 0.045 | 0.928 ± 0.021 | 0.979 ± 0.007 | 0.985 ± 0.004 |
| QAE++ fidelity only [trusted set only] | 0.627 ± 0.040 | 0.752 ± 0.076 | 0.857 ± 0.051 | 0.894 ± 0.037 | 0.911 ± 0.031 | 0.919 ± 0.030 |
| QSentry-ICA (best d,K) | 0.596 ± 0.045 | 0.599 ± 0.031 | 0.662 ± 0.071 | 0.712 ± 0.087 | 0.745 ± 0.114 | 0.815 ± 0.090 |
| QSentry-PCA (best d,K) | 0.554 ± 0.065 | 0.595 ± 0.040 | 0.591 ± 0.085 | 0.667 ± 0.163 | 0.548 ± 0.231 | 0.401 ± 0.048 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.977.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y7> | +10.51 | +0.000 | +0.115 |
| <X3Y4> | -6.77 | +0.000 | -0.082 |
| <Y1Z2> | -6.54 | +0.000 | -0.063 |
| <Y4> | -5.48 | +0.000 | -0.070 |
| <Y5> | -4.70 | +0.000 | -0.035 |
| <Y7X0> | +4.32 | +0.000 | +0.052 |
| <Y3> | -4.16 | +0.000 | -0.038 |
| <Y5X6> | -3.96 | +0.000 | -0.049 |
| <X5Y6> | +3.91 | +0.000 | +0.057 |
| <X6Y7> | +3.91 | +0.000 | +0.058 |
| <X0Y1> | +3.46 | +0.000 | +0.063 |
| <X4Y5> | +3.21 | +0.000 | +0.034 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

