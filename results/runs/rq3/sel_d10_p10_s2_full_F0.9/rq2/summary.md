# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.632, "acc_original": 0.985}, "6": {"acc_reconstruction": 0.776, "acc_original": 0.985}, "7": {"acc_reconstruction": 0.833, "acc_original": 0.985}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.554 | 0.634 | 0.784 | 0.947 | 0.990 | 0.976 |
| Shadow, input state, Z only + IF  [ablation] | 0.576 | 0.714 | 0.834 | 0.937 | 0.952 | 0.953 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.587 | 0.692 | 0.859 | 0.974 | 0.997 | 0.963 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.494 | 0.513 | 0.583 | 0.724 | 0.914 | 0.976 |
| Readout (Z, model output) + IF  [reference-set control] | 0.511 | 0.552 | 0.668 | 0.788 | 0.835 | 0.871 |
| QAE++ full score [as designed: clean training set] | 0.643 | 0.700 | 0.777 | 0.855 | 0.896 | 0.909 |
| QAE++ fidelity only [as designed: clean training set] | 0.653 | 0.743 | 0.795 | 0.821 | 0.827 | 0.829 |
| QAE++ full score [poisoned training set] | 0.631 | 0.681 | 0.749 | 0.835 | 0.897 | 0.925 |
| QAE++ fidelity only [poisoned training set] | 0.644 | 0.726 | 0.777 | 0.792 | 0.800 | 0.802 |
| QAE++ full score [trusted set only] | 0.580 | 0.620 | 0.682 | 0.752 | 0.792 | 0.803 |
| QAE++ fidelity only [trusted set only] | 0.594 | 0.681 | 0.748 | 0.787 | 0.800 | 0.806 |
| QSentry-ICA (best d,K) | 0.520 | 0.572 | 0.637 | 0.666 | 0.658 | 0.626 |
| QSentry-PCA (best d,K) | 0.498 | 0.504 | 0.566 | 0.636 | 0.629 | 0.626 |
| Spectral signature | 0.499 | 0.482 | 0.531 | 0.603 | 0.683 | 0.707 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.07 / 0.13 | 0.12 / 0.29 | 0.32 / 0.55 | 0.73 / 0.80 | 0.95 / 0.89 | 0.87 / 0.86 |
| Shadow, input state, Z only + IF  [ablation] | 0.09 / 0.12 | 0.24 / 0.46 | 0.43 / 0.58 | 0.70 / 0.80 | 0.75 / 0.83 | 0.76 / 0.82 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.11 / 0.15 | 0.20 / 0.31 | 0.46 / 0.61 | 0.86 / 0.84 | 0.99 / 0.92 | 0.77 / 0.83 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.05 / 0.14 | 0.05 / 0.10 | 0.09 / 0.21 | 0.21 / 0.46 | 0.56 / 0.70 | 0.88 / 0.88 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.13 | 0.07 / 0.12 | 0.15 / 0.23 | 0.29 / 0.47 | 0.39 / 0.48 | 0.53 / 0.63 |
| QAE++ full score [as designed: clean training set] | 0.09 / 0.11 | 0.09 / 0.18 | 0.15 / 0.24 | 0.25 / 0.38 | 0.38 / 0.49 | 0.44 / 0.74 |
| QAE++ fidelity only [as designed: clean training set] | 0.16 / 0.20 | 0.25 / 0.35 | 0.33 / 0.42 | 0.39 / 0.56 | 0.39 / 0.57 | 0.39 / 0.59 |
| QAE++ full score [poisoned training set] | 0.09 / 0.14 | 0.08 / 0.11 | 0.14 / 0.35 | 0.24 / 0.42 | 0.35 / 0.48 | 0.50 / 0.48 |
| QAE++ fidelity only [poisoned training set] | 0.15 / 0.20 | 0.23 / 0.40 | 0.30 / 0.47 | 0.35 / 0.52 | 0.36 / 0.55 | 0.37 / 0.56 |
| QAE++ full score [trusted set only] | 0.06 / 0.14 | 0.06 / 0.15 | 0.09 / 0.17 | 0.14 / 0.26 | 0.24 / 0.53 | 0.31 / 0.53 |
| QAE++ fidelity only [trusted set only] | 0.15 / 0.23 | 0.21 / 0.37 | 0.28 / 0.49 | 0.35 / 0.53 | 0.36 / 0.58 | 0.38 / 0.58 |
| QSentry-ICA (best d,K) | 0.05 / 0.38 | 0.07 / 0.43 | 0.10 / 0.48 | 0.33 / 0.48 | 0.39 / 0.52 | 0.38 / 0.51 |
| QSentry-PCA (best d,K) | 0.05 / 0.37 | 0.04 / 0.37 | 0.04 / 0.43 | 0.36 / 0.49 | 0.38 / 0.51 | 0.39 / 0.51 |
| Spectral signature | 0.06 / 0.35 | 0.04 / 0.34 | 0.07 / 0.38 | 0.17 / 0.43 | 0.32 / 0.50 | 0.35 / 0.51 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.561 ± 0.069 | 0.709 ± 0.076 | 0.803 ± 0.032 | 0.942 ± 0.020 | 0.986 ± 0.005 | 0.977 ± 0.005 |
| Shadow, input state, Z only + IF  [ablation] | 0.585 ± 0.057 | 0.766 ± 0.071 | 0.867 ± 0.019 | 0.948 ± 0.029 | 0.958 ± 0.020 | 0.956 ± 0.012 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.597 ± 0.092 | 0.718 ± 0.073 | 0.880 ± 0.012 | 0.973 ± 0.011 | 0.999 ± 0.001 | 0.959 ± 0.007 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.505 ± 0.067 | 0.525 ± 0.064 | 0.543 ± 0.055 | 0.775 ± 0.040 | 0.916 ± 0.024 | 0.984 ± 0.009 |
| Readout (Z, model output) + IF  [reference-set control] | 0.492 ± 0.090 | 0.531 ± 0.124 | 0.628 ± 0.069 | 0.779 ± 0.069 | 0.844 ± 0.058 | 0.877 ± 0.059 |
| QAE++ full score [as designed: clean training set] | 0.661 ± 0.043 | 0.665 ± 0.052 | 0.763 ± 0.035 | 0.851 ± 0.032 | 0.901 ± 0.025 | 0.898 ± 0.031 |
| QAE++ fidelity only [as designed: clean training set] | 0.647 ± 0.029 | 0.720 ± 0.048 | 0.805 ± 0.051 | 0.823 ± 0.020 | 0.819 ± 0.033 | 0.821 ± 0.036 |
| QAE++ full score [poisoned training set] | 0.622 ± 0.063 | 0.684 ± 0.047 | 0.737 ± 0.028 | 0.856 ± 0.017 | 0.918 ± 0.006 | 0.942 ± 0.014 |
| QAE++ fidelity only [poisoned training set] | 0.638 ± 0.035 | 0.701 ± 0.057 | 0.772 ± 0.039 | 0.789 ± 0.037 | 0.792 ± 0.037 | 0.794 ± 0.039 |
| QAE++ full score [trusted set only] | 0.576 ± 0.060 | 0.602 ± 0.066 | 0.658 ± 0.069 | 0.774 ± 0.048 | 0.797 ± 0.055 | 0.805 ± 0.041 |
| QAE++ fidelity only [trusted set only] | 0.586 ± 0.010 | 0.661 ± 0.044 | 0.728 ± 0.039 | 0.785 ± 0.040 | 0.787 ± 0.033 | 0.787 ± 0.037 |
| QSentry-ICA (best d,K) | 0.590 ± 0.049 | 0.588 ± 0.041 | 0.579 ± 0.085 | 0.659 ± 0.075 | 0.750 ± 0.065 | 0.743 ± 0.062 |
| QSentry-PCA (best d,K) | 0.563 ± 0.093 | 0.575 ± 0.050 | 0.550 ± 0.040 | 0.679 ± 0.058 | 0.734 ± 0.063 | 0.733 ± 0.046 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.997.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z3Y4> | -7.79 | +0.000 | -0.035 |
| <Y7> | -5.79 | +0.000 | -0.069 |
| <X5Y6> | -4.31 | +0.000 | -0.044 |
| <Y3> | +4.08 | +0.000 | +0.090 |
| <Y2X3> | +3.69 | +0.000 | +0.079 |
| <Y7X0> | -3.65 | +0.000 | -0.049 |
| <Z4Y5> | +3.41 | +0.000 | +0.045 |
| <Y2> | +3.31 | +0.000 | +0.088 |
| <Y1X2> | -3.00 | +0.000 | -0.070 |
| <X7Y0> | -2.88 | +0.000 | -0.044 |
| <Y4Z5> | +2.58 | +0.000 | +0.027 |
| <Y0> | -2.48 | +0.000 | -0.039 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

