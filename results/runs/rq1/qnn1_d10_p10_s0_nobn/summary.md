# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9815 | 0.9800 | 0.9997 | 0.9975 | 0.089 (0.025–0.148) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.643 | 0.834 | 0.360 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.592 | 0.783 | 0.341 |
| Spectral signature | 128 | 0.330 | 0.469 | 0.032 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.871 | 0.974 | 0.877 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.767 | 0.922 | 0.708 |
| Spectral signature | 1024 | 0.412 | 0.573 | 0.087 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.930 | 0.990 | 0.963 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.797 | 0.943 | 0.743 |
| Spectral signature | 8192 | 0.433 | 0.595 | 0.126 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.938 | 0.992 | 0.972 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | exact | 0.809 | 0.948 | 0.754 |
| Spectral signature | exact | 0.435 | 0.599 | 0.135 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.013 | 0.689 ± 0.133 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.028 ± 0.010 | 0.571 ± 0.082 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.482 ± 0.148 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.051 ± 0.005 | 0.770 ± 0.044 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.026 ± 0.003 | 0.567 ± 0.054 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.410 ± 0.059 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.044 ± 0.007 | 0.746 ± 0.023 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.024 ± 0.009 | 0.553 ± 0.100 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.476 ± 0.119 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.040 ± 0.005 | 0.680 ± 0.106 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.024 ± 0.012 | 0.555 ± 0.125 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.475 ± 0.127 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.164 ± 0.046 | 0.692 ± 0.114 | 0.145 ± 0.118 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.110 ± 0.019 | 0.569 ± 0.067 | 0.051 ± 0.050 |
| 0.05 | 128 | Spectral signature | 0.019 ± 0.021 | 0.460 ± 0.057 | 0.008 ± 0.013 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.198 ± 0.036 | 0.777 ± 0.053 | 0.086 ± 0.085 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.128 ± 0.029 | 0.606 ± 0.079 | 0.004 ± 0.011 |
| 0.05 | 1024 | Spectral signature | 0.019 ± 0.021 | 0.455 ± 0.048 | 0.008 ± 0.013 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.208 ± 0.018 | 0.780 ± 0.050 | 0.027 ± 0.063 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.128 ± 0.030 | 0.621 ± 0.045 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.019 ± 0.025 | 0.458 ± 0.069 | 0.008 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.212 ± 0.038 | 0.764 ± 0.060 | 0.035 ± 0.085 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.131 ± 0.035 | 0.627 ± 0.066 | 0.016 ± 0.044 |
| 0.05 | None | Spectral signature | 0.019 ± 0.016 | 0.466 ± 0.067 | 0.008 ± 0.022 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.329 ± 0.076 | 0.776 ± 0.083 | 0.259 ± 0.157 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.209 ± 0.037 | 0.583 ± 0.040 | 0.056 ± 0.031 |
| 0.1 | 128 | Spectral signature | 0.089 ± 0.029 | 0.471 ± 0.033 | 0.019 ± 0.022 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.514 ± 0.185 | 0.901 ± 0.131 | 0.591 ± 0.382 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.235 ± 0.055 | 0.632 ± 0.093 | 0.024 ± 0.033 |
| 0.1 | 1024 | Spectral signature | 0.053 ± 0.015 | 0.455 ± 0.023 | 0.002 ± 0.005 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.865 ± 0.044 | 0.992 ± 0.003 | 0.965 ± 0.022 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.220 ± 0.023 | 0.639 ± 0.045 | 0.007 ± 0.015 |
| 0.1 | 8192 | Spectral signature | 0.058 ± 0.015 | 0.449 ± 0.011 | 0.000 ± 0.000 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.880 ± 0.029 | 0.993 ± 0.004 | 0.970 ± 0.021 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.246 ± 0.039 | 0.666 ± 0.049 | 0.006 ± 0.006 |
| 0.1 | None | Spectral signature | 0.046 ± 0.016 | 0.448 ± 0.014 | 0.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9997, CA drop=+0.0014 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.643, 1024 shots: 0.871, 8192 shots: 0.930, None shots: 0.938 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

