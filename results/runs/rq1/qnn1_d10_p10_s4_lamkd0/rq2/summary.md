# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.723, "acc_original": 0.99}, "6": {"acc_reconstruction": 0.867, "acc_original": 0.99}, "7": {"acc_reconstruction": 0.986, "acc_original": 0.99}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.753 | 0.957 | 0.998 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.556 | 0.672 | 0.822 | 0.907 | 0.938 | 0.962 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.866 | 0.988 | 0.999 | 1.000 | 1.000 | 0.997 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.536 | 0.575 | 0.727 | 0.930 | 0.989 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.530 | 0.575 | 0.731 | 0.836 | 0.916 | 0.928 |
| QAE++ full score [as designed: clean training set] | 0.947 | 0.935 | 0.944 | 0.973 | 0.985 | 0.988 |
| QAE++ fidelity only [as designed: clean training set] | 0.988 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.932 | 0.923 | 0.936 | 0.975 | 0.985 | 0.990 |
| QAE++ fidelity only [poisoned training set] | 0.982 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.936 | 0.927 | 0.948 | 0.974 | 0.984 | 0.986 |
| QAE++ fidelity only [trusted set only] | 0.987 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.578 | 0.730 | 0.871 | 0.939 | 0.960 | 0.968 |
| QSentry-PCA (best d,K) | 0.547 | 0.726 | 0.856 | 0.914 | 0.936 | 0.942 |
| Spectral signature | 0.482 | 0.532 | 0.661 | 0.724 | 0.741 | 0.752 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.26 / 0.32 | 0.76 / 0.82 | 0.99 / 0.91 | 1.00 / 0.91 | 1.00 / 0.94 | 1.00 / 0.87 |
| Shadow, input state, Z only + IF  [ablation] | 0.08 / 0.12 | 0.19 / 0.34 | 0.37 / 0.50 | 0.57 / 0.74 | 0.69 / 0.79 | 0.79 / 0.83 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.47 / 0.61 | 0.94 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.91 | 1.00 / 0.91 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.08 | 0.09 / 0.22 | 0.22 / 0.36 | 0.67 / 0.74 | 0.96 / 0.92 | 1.00 / 0.91 |
| Readout (Z, model output) + IF  [reference-set control] | 0.07 / 0.08 | 0.09 / 0.19 | 0.25 / 0.30 | 0.43 / 0.58 | 0.64 / 0.72 | 0.65 / 0.75 |
| QAE++ full score [as designed: clean training set] | 0.67 / 0.75 | 0.30 / 0.48 | 0.38 / 0.86 | 0.92 / 0.92 | 1.00 / 0.96 | 1.00 / 0.93 |
| QAE++ fidelity only [as designed: clean training set] | 0.94 / 0.94 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.96 | 1.00 / 0.95 | 1.00 / 0.95 |
| QAE++ full score [poisoned training set] | 0.44 / 0.39 | 0.27 / 0.28 | 0.34 / 0.84 | 0.95 / 0.93 | 1.00 / 0.92 | 1.00 / 0.89 |
| QAE++ fidelity only [poisoned training set] | 0.91 / 0.91 | 1.00 / 0.95 | 1.00 / 0.97 | 1.00 / 0.94 | 1.00 / 0.94 | 1.00 / 0.93 |
| QAE++ full score [trusted set only] | 0.44 / 0.38 | 0.26 / 0.65 | 0.38 / 0.43 | 0.99 / 0.92 | 1.00 / 0.92 | 1.00 / 0.91 |
| QAE++ fidelity only [trusted set only] | 0.95 / 0.91 | 1.00 / 0.95 | 1.00 / 0.95 | 1.00 / 0.94 | 1.00 / 0.92 | 1.00 / 0.94 |
| QSentry-ICA (best d,K) | 0.09 / 0.43 | 0.26 / 0.54 | 0.57 / 0.70 | 0.80 / 0.83 | 0.86 / 0.85 | 0.88 / 0.87 |
| QSentry-PCA (best d,K) | 0.05 / 0.42 | 0.24 / 0.52 | 0.53 / 0.68 | 0.72 / 0.78 | 0.77 / 0.82 | 0.80 / 0.83 |
| Spectral signature | 0.04 / 0.34 | 0.09 / 0.38 | 0.21 / 0.49 | 0.34 / 0.53 | 0.40 / 0.55 | 0.42 / 0.55 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.729 ± 0.040 | 0.966 ± 0.020 | 0.995 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.549 ± 0.040 | 0.682 ± 0.059 | 0.821 ± 0.056 | 0.923 ± 0.035 | 0.937 ± 0.024 | 0.958 ± 0.018 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.843 ± 0.033 | 0.983 ± 0.013 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.999 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.555 ± 0.049 | 0.522 ± 0.095 | 0.690 ± 0.054 | 0.926 ± 0.041 | 0.986 ± 0.004 | 0.999 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.566 ± 0.040 | 0.555 ± 0.029 | 0.725 ± 0.057 | 0.837 ± 0.059 | 0.906 ± 0.024 | 0.928 ± 0.033 |
| QAE++ full score [as designed: clean training set] | 0.954 ± 0.017 | 0.924 ± 0.006 | 0.948 ± 0.004 | 0.975 ± 0.003 | 0.988 ± 0.002 | 0.992 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.987 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.936 ± 0.011 | 0.920 ± 0.007 | 0.937 ± 0.006 | 0.974 ± 0.004 | 0.991 ± 0.001 | 0.997 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.983 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.929 ± 0.014 | 0.932 ± 0.006 | 0.950 ± 0.005 | 0.980 ± 0.002 | 0.990 ± 0.002 | 0.992 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.986 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.576 ± 0.075 | 0.615 ± 0.027 | 0.734 ± 0.048 | 0.729 ± 0.073 | 0.692 ± 0.067 | 0.683 ± 0.070 |
| QSentry-PCA (best d,K) | 0.581 ± 0.065 | 0.599 ± 0.050 | 0.735 ± 0.038 | 0.774 ± 0.022 | 0.802 ± 0.020 | 0.831 ± 0.014 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.981.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <X7> | -18.92 | +0.818 | -0.407 |
| <X3> | -15.83 | +0.848 | +0.121 |
| <Y3> | +11.12 | +0.000 | +0.578 |
| <Z3X4> | -8.48 | -0.001 | -0.337 |
| <Z3Y4> | -7.24 | +0.000 | -0.045 |
| <Y7> | -6.01 | +0.000 | -0.561 |
| <X2X3> | -5.70 | +0.486 | +0.084 |
| <X2Y3> | +4.97 | +0.000 | +0.408 |
| <X6X7> | -4.65 | +0.494 | +0.030 |
| <Z4X5> | -4.15 | -0.031 | -0.357 |
| <X7X0> | -4.05 | +0.323 | -0.085 |
| <Y2Y3> | -4.05 | +0.131 | -0.090 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

