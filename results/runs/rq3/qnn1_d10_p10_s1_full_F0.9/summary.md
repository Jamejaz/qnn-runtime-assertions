# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9815 | 0.9877 | 0.2616 | 0.900 (0.891–0.910) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.479 | 0.637 | 0.085 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.400 | 0.553 | 0.079 |
| Spectral signature | 128 | 0.396 | 0.550 | 0.084 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.544 | 0.713 | 0.072 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.546 | 0.703 | 0.046 |
| Spectral signature | 1024 | 0.307 | 0.443 | 0.027 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.521 | 0.740 | 0.198 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.396 | 0.615 | 0.133 |
| Spectral signature | 8192 | 0.276 | 0.412 | 0.027 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | exact | 0.605 | 0.789 | 0.181 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.517 | 0.766 | 0.150 |
| Spectral signature | exact | 0.275 | 0.412 | 0.027 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.035 ± 0.006 | 0.633 ± 0.050 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.008 | 0.593 ± 0.068 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.482 ± 0.186 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.042 ± 0.013 | 0.703 ± 0.103 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.035 ± 0.005 | 0.659 ± 0.051 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.405 ± 0.176 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.049 ± 0.017 | 0.721 ± 0.093 | 0.060 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.034 ± 0.007 | 0.662 ± 0.032 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.389 ± 0.140 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.047 ± 0.015 | 0.707 ± 0.091 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.034 ± 0.007 | 0.675 ± 0.041 | 0.060 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.396 ± 0.134 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.138 ± 0.028 | 0.630 ± 0.073 | 0.098 ± 0.114 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.116 ± 0.023 | 0.573 ± 0.055 | 0.063 ± 0.080 |
| 0.05 | 128 | Spectral signature | 0.063 ± 0.037 | 0.497 ± 0.065 | 0.071 ± 0.037 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.177 ± 0.028 | 0.696 ± 0.052 | 0.051 ± 0.041 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.142 ± 0.011 | 0.627 ± 0.040 | 0.012 ± 0.022 |
| 0.05 | 1024 | Spectral signature | 0.035 ± 0.016 | 0.439 ± 0.059 | 0.024 ± 0.020 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.177 ± 0.018 | 0.708 ± 0.014 | 0.024 ± 0.020 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.128 ± 0.013 | 0.629 ± 0.038 | 0.031 ± 0.041 |
| 0.05 | 8192 | Spectral signature | 0.028 ± 0.040 | 0.402 ± 0.027 | 0.024 ± 0.032 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.142 ± 0.024 | 0.644 ± 0.036 | 0.043 ± 0.053 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.127 ± 0.008 | 0.601 ± 0.029 | 0.067 ± 0.070 |
| 0.05 | None | Spectral signature | 0.025 ± 0.036 | 0.402 ± 0.038 | 0.016 ± 0.020 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.211 ± 0.030 | 0.580 ± 0.043 | 0.089 ± 0.043 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.200 ± 0.027 | 0.574 ± 0.043 | 0.069 ± 0.031 |
| 0.1 | 128 | Spectral signature | 0.098 ± 0.020 | 0.493 ± 0.034 | 0.043 ± 0.024 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.286 ± 0.044 | 0.685 ± 0.041 | 0.098 ± 0.043 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.252 ± 0.021 | 0.648 ± 0.034 | 0.056 ± 0.059 |
| 0.1 | 1024 | Spectral signature | 0.084 ± 0.012 | 0.441 ± 0.009 | 0.030 ± 0.010 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.290 ± 0.048 | 0.692 ± 0.049 | 0.039 ± 0.030 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.225 ± 0.016 | 0.623 ± 0.032 | 0.076 ± 0.052 |
| 0.1 | 8192 | Spectral signature | 0.074 ± 0.034 | 0.412 ± 0.020 | 0.028 ± 0.014 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.287 ± 0.054 | 0.693 ± 0.065 | 0.050 ± 0.026 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.226 ± 0.010 | 0.626 ± 0.016 | 0.057 ± 0.036 |
| 0.1 | None | Spectral signature | 0.080 ± 0.018 | 0.403 ± 0.020 | 0.024 ± 0.021 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9877, CA drop=+0.0019 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.479, 1024 shots: 0.546, 8192 shots: 0.521, None shots: 0.605 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

