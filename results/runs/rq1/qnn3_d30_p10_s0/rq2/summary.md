# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 8398 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.806, "acc_original": 0.969}, "6": {"acc_reconstruction": 0.768, "acc_original": 0.969}, "7": {"acc_reconstruction": 0.96, "acc_original": 0.969}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.647 | 0.832 | 0.983 | 1.000 | 1.000 | 0.999 |
| Shadow, input state, Z only + IF  [ablation] | 0.605 | 0.751 | 0.868 | 0.956 | 0.974 | 0.982 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.693 | 0.931 | 0.994 | 1.000 | 1.000 | 0.997 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.570 | 0.692 | 0.909 | 0.991 | 0.998 | 0.999 |
| Readout (Z, model output) + IF  [reference-set control] | 0.605 | 0.777 | 0.923 | 0.981 | 0.986 | 0.990 |
| QAE++ full score [as designed: clean training set] | 0.499 | 0.464 | 0.410 | 0.408 | 0.410 | 0.416 |
| QAE++ fidelity only [as designed: clean training set] | 0.540 | 0.563 | 0.560 | 0.563 | 0.563 | 0.562 |
| QAE++ full score [poisoned training set] | 0.483 | 0.444 | 0.381 | 0.370 | 0.378 | 0.383 |
| QAE++ fidelity only [poisoned training set] | 0.522 | 0.542 | 0.550 | 0.555 | 0.556 | 0.556 |
| QAE++ full score [trusted set only] | 0.800 | 0.811 | 0.828 | 0.893 | 0.922 | 0.931 |
| QAE++ fidelity only [trusted set only] | 0.891 | 0.989 | 0.999 | 1.000 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) | 0.698 | 0.829 | 0.904 | 0.935 | 0.969 | 0.973 |
| QSentry-PCA (best d,K) | 0.611 | 0.820 | 0.883 | 0.911 | 0.922 | 0.926 |
| Spectral signature | 0.508 | 0.697 | 0.807 | 0.844 | 0.851 | 0.856 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.14 / 0.25 | 0.37 / 0.55 | 0.91 / 0.89 | 1.00 / 0.95 | 1.00 / 0.93 | 1.00 / 0.88 |
| Shadow, input state, Z only + IF  [ablation] | 0.12 / 0.13 | 0.29 / 0.45 | 0.45 / 0.61 | 0.78 / 0.83 | 0.89 / 0.87 | 0.92 / 0.89 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.21 / 0.32 | 0.68 / 0.73 | 0.97 / 0.93 | 1.00 / 0.95 | 1.00 / 0.92 | 1.00 / 0.88 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.08 / 0.13 | 0.15 / 0.27 | 0.59 / 0.69 | 0.96 / 0.92 | 1.00 / 0.91 | 1.00 / 0.90 |
| Readout (Z, model output) + IF  [reference-set control] | 0.11 / 0.12 | 0.30 / 0.50 | 0.67 / 0.77 | 0.90 / 0.89 | 0.94 / 0.91 | 0.96 / 0.92 |
| QAE++ full score [as designed: clean training set] | 0.04 / 0.15 | 0.03 / 0.07 | 0.02 / 0.05 | 0.01 / 0.02 | 0.01 / 0.04 | 0.02 / 0.05 |
| QAE++ fidelity only [as designed: clean training set] | 0.05 / 0.04 | 0.04 / 0.05 | 0.03 / 0.05 | 0.02 / 0.04 | 0.02 / 0.04 | 0.02 / 0.04 |
| QAE++ full score [poisoned training set] | 0.06 / 0.05 | 0.03 / 0.09 | 0.01 / 0.02 | 0.01 / 0.02 | 0.01 / 0.02 | 0.01 / 0.01 |
| QAE++ fidelity only [poisoned training set] | 0.04 / 0.03 | 0.02 / 0.05 | 0.02 / 0.04 | 0.01 / 0.01 | 0.01 / 0.03 | 0.01 / 0.02 |
| QAE++ full score [trusted set only] | 0.11 / 0.13 | 0.09 / 0.18 | 0.12 / 0.23 | 0.12 / 0.28 | 0.13 / 0.13 | 0.13 / 0.38 |
| QAE++ fidelity only [trusted set only] | 0.60 / 0.75 | 0.96 / 0.92 | 1.00 / 0.97 | 1.00 / 0.96 | 1.00 / 0.97 | 1.00 / 0.96 |
| QSentry-ICA (best d,K) | 0.18 / 0.52 | 0.53 / 0.67 | 0.73 / 0.78 | 0.80 / 0.80 | 0.89 / 0.91 | 0.90 / 0.91 |
| QSentry-PCA (best d,K) | 0.09 / 0.46 | 0.49 / 0.65 | 0.67 / 0.75 | 0.74 / 0.77 | 0.75 / 0.77 | 0.75 / 0.77 |
| Spectral signature | 0.06 / 0.35 | 0.25 / 0.51 | 0.52 / 0.61 | 0.65 / 0.64 | 0.68 / 0.65 | 0.70 / 0.65 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.666 ± 0.049 | 0.831 ± 0.070 | 0.986 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Shadow, input state, Z only + IF  [ablation] | 0.575 ± 0.021 | 0.731 ± 0.027 | 0.877 ± 0.035 | 0.970 ± 0.008 | 0.984 ± 0.008 | 0.988 ± 0.006 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.711 ± 0.051 | 0.937 ± 0.023 | 0.997 ± 0.004 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.998 ± 0.001 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.573 ± 0.074 | 0.698 ± 0.056 | 0.917 ± 0.026 | 0.998 ± 0.001 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Readout (Z, model output) + IF  [reference-set control] | 0.667 ± 0.042 | 0.743 ± 0.046 | 0.923 ± 0.010 | 0.984 ± 0.007 | 0.985 ± 0.003 | 0.990 ± 0.004 |
| QAE++ full score [as designed: clean training set] | 0.482 ± 0.052 | 0.453 ± 0.078 | 0.439 ± 0.056 | 0.406 ± 0.062 | 0.424 ± 0.045 | 0.426 ± 0.043 |
| QAE++ fidelity only [as designed: clean training set] | 0.539 ± 0.021 | 0.556 ± 0.030 | 0.575 ± 0.029 | 0.572 ± 0.030 | 0.570 ± 0.026 | 0.573 ± 0.027 |
| QAE++ full score [poisoned training set] | 0.481 ± 0.070 | 0.467 ± 0.031 | 0.414 ± 0.033 | 0.369 ± 0.040 | 0.362 ± 0.047 | 0.383 ± 0.042 |
| QAE++ fidelity only [poisoned training set] | 0.521 ± 0.021 | 0.531 ± 0.039 | 0.569 ± 0.039 | 0.563 ± 0.029 | 0.565 ± 0.025 | 0.568 ± 0.029 |
| QAE++ full score [trusted set only] | 0.797 ± 0.029 | 0.797 ± 0.035 | 0.832 ± 0.017 | 0.898 ± 0.005 | 0.923 ± 0.007 | 0.927 ± 0.005 |
| QAE++ fidelity only [trusted set only] | 0.865 ± 0.040 | 0.983 ± 0.008 | 0.999 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| QSentry-ICA (best d,K) | 0.653 ± 0.029 | 0.714 ± 0.076 | 0.788 ± 0.071 | 0.943 ± 0.042 | 0.976 ± 0.014 | 0.979 ± 0.018 |
| QSentry-PCA (best d,K) | 0.617 ± 0.068 | 0.673 ± 0.037 | 0.756 ± 0.047 | 0.936 ± 0.031 | 0.940 ± 0.049 | 0.944 ± 0.059 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.987.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Y3> | -12.49 | +0.000 | -0.130 |
| <Y7> | -8.55 | +0.000 | -0.646 |
| <Z3X4> | +7.99 | -0.001 | +0.268 |
| <Z3Y4> | +6.29 | +0.000 | +0.057 |
| <X7> | -6.27 | +0.818 | +0.369 |
| <Y2> | -3.64 | +0.000 | -0.120 |
| <Y2X3> | -3.55 | +0.000 | -0.122 |
| <Y4Z5> | -3.48 | +0.000 | -0.074 |
| <Y1X2> | +3.47 | +0.000 | +0.274 |
| <X1Y2> | -3.30 | +0.000 | -0.261 |
| <X7X0> | -3.11 | +0.323 | +0.009 |
| <X6Z7> | +3.08 | +0.003 | +0.147 |

## Pre-registered decision

- E1: our detector reaches AUC >= 0.95 with 256 copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker

