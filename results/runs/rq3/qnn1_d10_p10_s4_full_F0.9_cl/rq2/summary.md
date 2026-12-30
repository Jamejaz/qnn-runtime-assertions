# RQ2 results: shadow fingerprints of the input state vs. existing defenses

Training-set pool: 5923 samples labelled 0, 2475 poisoned. Trusted clean set: 400 class-0 states (300 to fit, rest to calibrate). QAE latent size k = 7 (check: {"5": {"acc_reconstruction": 0.715, "acc_original": 0.989}, "6": {"acc_reconstruction": 0.918, "acc_original": 0.989}, "7": {"acc_reconstruction": 0.984, "acc_original": 0.989}}).

## (a) Training-set setting: AUC by copies per input

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.508 | 0.526 | 0.607 | 0.769 | 0.957 | 0.832 |
| Shadow, input state, Z only + IF  [ablation] | 0.494 | 0.506 | 0.573 | 0.622 | 0.699 | 0.724 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.495 | 0.536 | 0.616 | 0.833 | 0.954 | 0.670 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.489 | 0.512 | 0.527 | 0.569 | 0.688 | 0.773 |
| Readout (Z, model output) + IF  [reference-set control] | 0.500 | 0.510 | 0.529 | 0.559 | 0.575 | 0.575 |
| QAE++ full score [as designed: clean training set] | 0.538 | 0.542 | 0.544 | 0.576 | 0.624 | 0.638 |
| QAE++ fidelity only [as designed: clean training set] | 0.554 | 0.611 | 0.675 | 0.708 | 0.717 | 0.722 |
| QAE++ full score [poisoned training set] | 0.520 | 0.521 | 0.526 | 0.552 | 0.584 | 0.598 |
| QAE++ fidelity only [poisoned training set] | 0.533 | 0.572 | 0.617 | 0.631 | 0.644 | 0.647 |
| QAE++ full score [trusted set only] | 0.563 | 0.582 | 0.631 | 0.709 | 0.758 | 0.777 |
| QAE++ fidelity only [trusted set only] | 0.586 | 0.686 | 0.782 | 0.831 | 0.844 | 0.850 |
| QSentry-ICA (best d,K) | 0.525 | 0.531 | 0.550 | 0.537 | 0.545 | 0.532 |
| QSentry-PCA (best d,K) | 0.525 | 0.472 | 0.458 | 0.585 | 0.633 | 0.430 |
| Spectral signature | 0.488 | 0.504 | 0.485 | 0.447 | 0.448 | 0.435 |

## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.06 / 0.08 | 0.07 / 0.19 | 0.10 / 0.25 | 0.27 / 0.49 | 0.76 / 0.84 | 0.25 / 0.56 |
| Shadow, input state, Z only + IF  [ablation] | 0.05 / 0.07 | 0.06 / 0.14 | 0.10 / 0.16 | 0.12 / 0.28 | 0.12 / 0.30 | 0.13 / 0.39 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.05 / 0.12 | 0.06 / 0.11 | 0.13 / 0.28 | 0.40 / 0.63 | 0.73 / 0.85 | 0.09 / 0.23 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.04 / 0.10 | 0.06 / 0.13 | 0.06 / 0.07 | 0.07 / 0.25 | 0.11 / 0.28 | 0.11 / 0.40 |
| Readout (Z, model output) + IF  [reference-set control] | 0.06 / 0.12 | 0.05 / 0.14 | 0.07 / 0.17 | 0.09 / 0.23 | 0.10 / 0.21 | 0.11 / 0.25 |
| QAE++ full score [as designed: clean training set] | 0.05 / 0.13 | 0.04 / 0.08 | 0.04 / 0.03 | 0.02 / 0.02 | 0.01 / 0.05 | 0.02 / 0.04 |
| QAE++ fidelity only [as designed: clean training set] | 0.09 / 0.08 | 0.11 / 0.17 | 0.10 / 0.19 | 0.12 / 0.15 | 0.11 / 0.16 | 0.11 / 0.17 |
| QAE++ full score [poisoned training set] | 0.04 / 0.09 | 0.05 / 0.10 | 0.04 / 0.09 | 0.02 / 0.05 | 0.02 / 0.05 | 0.03 / 0.06 |
| QAE++ fidelity only [poisoned training set] | 0.07 / 0.07 | 0.08 / 0.13 | 0.09 / 0.16 | 0.08 / 0.14 | 0.10 / 0.13 | 0.09 / 0.13 |
| QAE++ full score [trusted set only] | 0.06 / 0.13 | 0.05 / 0.05 | 0.04 / 0.03 | 0.02 / 0.05 | 0.03 / 0.06 | 0.03 / 0.05 |
| QAE++ fidelity only [trusted set only] | 0.11 / 0.23 | 0.15 / 0.23 | 0.18 / 0.26 | 0.17 / 0.26 | 0.18 / 0.36 | 0.16 / 0.27 |
| QSentry-ICA (best d,K) | 0.05 / 0.47 | 0.06 / 0.48 | 0.08 / 0.49 | 0.08 / 0.47 | 0.06 / 0.49 | 0.09 / 0.46 |
| QSentry-PCA (best d,K) | 0.06 / 0.48 | 0.04 / 0.43 | 0.03 / 0.41 | 0.09 / 0.43 | 0.16 / 0.48 | 0.02 / 0.38 |
| Spectral signature | 0.05 / 0.50 | 0.05 / 0.51 | 0.04 / 0.49 | 0.03 / 0.47 | 0.02 / 0.48 | 0.01 / 0.47 |

## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)

| Detector | 16 | 64 | 256 | 1024 | 4096 | exact |
|---|---|---|---|---|---|---|
| Shadow, input state, XYZ 1+2-qubit + IF  [ours] | 0.510 ± 0.056 | 0.598 ± 0.028 | 0.795 ± 0.047 | 0.930 ± 0.021 | 0.990 ± 0.004 | 0.984 ± 0.004 |
| Shadow, input state, Z only + IF  [ablation] | 0.527 ± 0.066 | 0.648 ± 0.056 | 0.797 ± 0.050 | 0.865 ± 0.047 | 0.936 ± 0.021 | 0.942 ± 0.017 |
| Shadow, input state, XYZ 1-qubit only + IF  [ablation] | 0.533 ± 0.029 | 0.637 ± 0.030 | 0.834 ± 0.023 | 0.934 ± 0.020 | 0.987 ± 0.004 | 0.942 ± 0.019 |
| Shadow, after QNN, XYZ 1+2-qubit + IF  [variant] | 0.528 ± 0.071 | 0.516 ± 0.030 | 0.534 ± 0.038 | 0.679 ± 0.053 | 0.843 ± 0.034 | 0.932 ± 0.021 |
| Readout (Z, model output) + IF  [reference-set control] | 0.520 ± 0.023 | 0.544 ± 0.058 | 0.578 ± 0.044 | 0.757 ± 0.053 | 0.817 ± 0.026 | 0.852 ± 0.019 |
| QAE++ full score [as designed: clean training set] | 0.513 ± 0.058 | 0.491 ± 0.054 | 0.614 ± 0.043 | 0.831 ± 0.015 | 0.897 ± 0.021 | 0.926 ± 0.021 |
| QAE++ fidelity only [as designed: clean training set] | 0.513 ± 0.028 | 0.528 ± 0.040 | 0.558 ± 0.048 | 0.599 ± 0.036 | 0.599 ± 0.047 | 0.606 ± 0.037 |
| QAE++ full score [poisoned training set] | 0.471 ± 0.068 | 0.497 ± 0.045 | 0.619 ± 0.036 | 0.785 ± 0.045 | 0.886 ± 0.030 | 0.927 ± 0.029 |
| QAE++ fidelity only [poisoned training set] | 0.496 ± 0.049 | 0.498 ± 0.040 | 0.508 ± 0.045 | 0.526 ± 0.045 | 0.538 ± 0.049 | 0.540 ± 0.044 |
| QAE++ full score [trusted set only] | 0.547 ± 0.060 | 0.533 ± 0.026 | 0.695 ± 0.037 | 0.863 ± 0.027 | 0.921 ± 0.018 | 0.940 ± 0.020 |
| QAE++ fidelity only [trusted set only] | 0.567 ± 0.035 | 0.640 ± 0.051 | 0.719 ± 0.056 | 0.777 ± 0.030 | 0.807 ± 0.038 | 0.803 ± 0.035 |
| QSentry-ICA (best d,K) | 0.570 ± 0.058 | 0.609 ± 0.055 | 0.614 ± 0.035 | 0.693 ± 0.037 | 0.646 ± 0.039 | 0.679 ± 0.046 |
| QSentry-PCA (best d,K) | 0.566 ± 0.046 | 0.598 ± 0.062 | 0.471 ± 0.082 | 0.622 ± 0.120 | 0.668 ± 0.043 | 0.673 ± 0.048 |

Transparency check: a detector given the classical amplitude files reaches AUC 0.942.

## Which observables move most (exact, input state; poisoned vs clean class 0)

| Observable | Cohen's d | Clean mean | Poisoned mean |
|---|---|---|---|
| <Z0Y1> | -10.14 | +0.000 | -0.095 |
| <Y2X3> | -6.25 | +0.000 | -0.065 |
| <Z3Y4> | -5.05 | +0.000 | -0.081 |
| <Y3> | +4.56 | +0.000 | +0.043 |
| <Y2> | -4.04 | +0.000 | -0.041 |
| <Y1X2> | +3.97 | +0.000 | +0.075 |
| <X7Y0> | +3.87 | +0.000 | +0.054 |
| <Y7> | -3.85 | +0.000 | -0.106 |
| <Y0Z1> | -3.70 | +0.000 | -0.062 |
| <Y0> | +3.43 | +0.000 | +0.050 |
| <Y1Z2> | -3.38 | +0.000 | -0.054 |
| <X6Y7> | -3.23 | +0.000 | -0.050 |

## Pre-registered decision

- E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails

