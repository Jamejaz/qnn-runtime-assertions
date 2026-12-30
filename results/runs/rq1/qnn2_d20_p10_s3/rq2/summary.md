# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.794, "acc_original": 0.992}, "6": {"acc_reconstruction": 0.959, "acc_original": 0.992}, "7": {"acc_reconstruction": 0.985, "acc_original": 0.992}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.711 | 0.965 | 0.999 | 1.000 | 1.000 | 1.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.666 | 0.931 | 0.990 | 0.999 | 1.000 | 1.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.864 | 0.994 | 0.999 | 1.000 | 1.000 | 0.999 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.523 | 0.538 | 0.696 | 0.889 | 0.981 | 0.997 |
| Readout (Z, model output) + IF  [reference-set control] | 0.506 | 0.596 | 0.758 | 0.894 | 0.926 | 0.947 |
| QAE++ full score [as designed: clean training set] | 0.912 | 0.911 | 0.943 | 0.980 | 0.990 | 0.993 |
| QAE++ fidelity only [as designed: clean training set] | 0.968 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [poisoned training set] | 0.882 | 0.903 | 0.943 | 0.984 | 0.991 | 0.994 |
| QAE++ fidelity only [poisoned training set] | 0.941 | 0.998 | 1.000 | 1.000 | 1.000 | 1.000 |
| QAE++ full score [trusted set only] | 0.892 | 0.916 | 0.949 | 0.983 | 0.992 | 0.994 |
| QAE++ fidelity only [trusted set only] | 0.953 | 0.999 | 1.000 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.614 | 0.665 | 0.850 | 0.957 | 0.977 | 0.983 |
| QSentry-PCA (best d,K) | 0.606 | 0.722 | 0.866 | 0.920 | 0.940 | 0.950 |
| Spectral signature | 0.499 | 0.561 | 0.670 | 0.734 | 0.763 | 0.775 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.18 / 0.33 | 0.81 / 0.85 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 |
| Shadow, input state, Z only + IF  [ablation] | 0.15 / 0.17 | 0.65 / 0.77 | 0.95 / 0.91 | 1.00 / 0.91 | 1.00 / 0.92 | 1.00 / 0.90 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.47 / 0.52 | 0.97 / 0.94 | 1.00 / 0.92 | 1.00 / 0.94 | 1.00 / 0.91 | 1.00 / 0.89 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.06 / 0.10 | 0.07 / 0.10 | 0.18 / 0.32 | 0.49 / 0.69 | 0.89 / 0.89 | 1.00 / 0.94 |
| Readout (Z, model output) + IF  [reference-set control] | 0.05 / 0.07 | 0.09 / 0.16 | 0.26 / 0.32 | 0.52 / 0.58 | 0.63 / 0.63 | 0.74 / 0.80 |
| QAE++ full score [as designed: clean training set] | 0.34 / 0.20 | 0.17 / 0.43 | 0.30 / 0.40 | 1.00 / 0.85 | 1.00 / 0.87 | 1.00 / 0.86 |
| QAE++ fidelity only [as designed: clean training set] | 0.87 / 0.88 | 1.00 / 0.96 | 1.00 / 0.93 | 1.00 / 0.93 | 1.00 / 0.91 | 1.00 / 0.89 |
| QAE++ full score [poisoned training set] | 0.23 / 0.68 | 0.14 / 0.26 | 0.26 / 0.89 | 1.00 / 0.91 | 1.00 / 0.89 | 1.00 / 0.89 |
| QAE++ fidelity only [poisoned training set] | 0.80 / 0.84 | 0.99 / 0.93 | 1.00 / 0.93 | 1.00 / 0.89 | 1.00 / 0.90 | 1.00 / 0.88 |
| QAE++ full score [trusted set only] | 0.26 / 0.42 | 0.17 / 0.22 | 0.32 / 0.88 | 1.00 / 0.86 | 1.00 / 0.88 | 1.00 / 0.87 |
| QAE++ fidelity only [trusted set only] | 0.81 / 0.85 | 1.00 / 0.96 | 1.00 / 0.91 | 1.00 / 0.87 | 1.00 / 0.89 | 1.00 / 0.90 |
| QSentry-ICA (best d,K) | 0.12 / 0.45 | 0.12 / 0.50 | 0.33 / 0.66 | 0.75 / 0.80 | 0.88 / 0.87 | 0.91 / 0.90 |
| QSentry-PCA (best d,K) | 0.09 / 0.45 | 0.18 / 0.54 | 0.45 / 0.67 | 0.62 / 0.73 | 0.69 / 0.77 | 0.73 / 0.78 |
| Spectral signature | 0.05 / 0.35 | 0.09 / 0.40 | 0.15 / 0.50 | 0.20 / 0.56 | 0.25 / 0.58 | 0.27 / 0.59 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.714 ± 0.028 | 0.966 ± 0.014 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.673 ± 0.046 | 0.952 ± 0.016 | 0.994 ± 0.002 | 0.999 ± 0.000 | 0.999 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.871 ± 0.044 | 0.995 ± 0.007 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.494 ± 0.050 | 0.493 ± 0.077 | 0.656 ± 0.104 | 0.918 ± 0.016 | 0.991 ± 0.006 | 0.998 ± 0.001 |
| Readout (Z, model output) + IF  [reference-set control] | 0.564 ± 0.063 | 0.567 ± 0.044 | 0.769 ± 0.059 | 0.907 ± 0.020 | 0.932 ± 0.016 | 0.948 ± 0.015 |
| QAE++ full score [as designed: clean training set] | 0.895 ± 0.030 | 0.903 ± 0.012 | 0.946 ± 0.004 | 0.979 ± 0.003 | 0.996 ± 0.001 | 0.996 ± 0.000 |
| QAE++ fidelity only [as designed: clean training set] | 0.960 ± 0.030 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [poisoned training set] | 0.853 ± 0.032 | 0.900 ± 0.006 | 0.936 ± 0.008 | 0.995 ± 0.000 | 0.996 ± 0.000 | 1.000 ± 0.000 |
| QAE++ fidelity only [poisoned training set] | 0.920 ± 0.030 | 0.998 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QAE++ full score [trusted set only] | 0.878 ± 0.045 | 0.902 ± 0.010 | 0.937 ± 0.004 | 0.992 ± 0.000 | 0.999 ± 0.000 | 0.998 ± 0.000 |
| QAE++ fidelity only [trusted set only] | 0.933 ± 0.034 | 0.999 ± 0.002 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.589 ± 0.048 | 0.697 ± 0.071 | 0.801 ± 0.077 | 0.739 ± 0.084 | 0.745 ± 0.123 | 0.782 ± 0.033 |
| QSentry-PCA (best d,K) | 0.549 ± 0.078 | 0.570 ± 0.121 | 0.699 ± 0.067 | 0.508 ± 0.038 | 0.447 ± 0.126 | 0.341 ± 0.250 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.996.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | +14.20 | +0.000 | +0.266 |
| <X3> | -11.63 | +0.848 | +0.192 |
| <X7> | -9.79 | +0.818 | -0.053 |
| <Z3> | +8.56 | +0.012 | +0.550 |
| <Z3X4> | +7.44 | -0.001 | +0.312 |
| <X5Z6> | +6.19 | +0.029 | +0.275 |
| <Z7> | -5.86 | +0.002 | -0.580 |
| <X2Z3> | +4.92 | +0.009 | +0.316 |
| <X4X5> | -4.68 | +0.390 | -0.109 |
| <X2X3> | -4.58 | +0.486 | +0.005 |
| <Z4Y5> | +4.29 | +0.000 | +0.202 |
| <Y4Y5> | -4.17 | +0.388 | -0.050 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 64 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

