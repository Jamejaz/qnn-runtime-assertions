# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9567 | 0.6610 | 0.0041 | 0.990 (0.989–0.992) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.481 | 0.687 | 0.164 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.482 | 0.646 | 0.114 |
| Spectral signature | 128 | 0.353 | 0.497 | 0.061 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.605 | 0.776 | 0.400 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.558 | 0.724 | 0.326 |
| Spectral signature | 1024 | 0.374 | 0.519 | 0.067 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.747 | 0.905 | 0.459 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.605 | 0.759 | 0.392 |
| Spectral signature | 8192 | 0.371 | 0.522 | 0.073 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.691 | 0.834 | 0.558 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.610 | 0.764 | 0.417 |
| Spectral signature | exact | 0.379 | 0.524 | 0.081 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.034 ± 0.006 | 0.613 ± 0.103 | 0.100 ± 0.088 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.006 | 0.592 ± 0.082 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.447 ± 0.116 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.047 ± 0.009 | 0.734 ± 0.070 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.041 ± 0.016 | 0.672 ± 0.131 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.453 ± 0.091 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.042 ± 0.008 | 0.671 ± 0.054 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.037 ± 0.005 | 0.690 ± 0.062 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.485 ± 0.064 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.046 ± 0.012 | 0.727 ± 0.106 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.040 ± 0.004 | 0.695 ± 0.029 | 0.080 ± 0.104 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.484 ± 0.061 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.126 ± 0.016 | 0.602 ± 0.047 | 0.102 ± 0.065 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.124 ± 0.022 | 0.575 ± 0.054 | 0.063 ± 0.047 |
| 0.05 | 128 | Spectral signature | 0.066 ± 0.047 | 0.487 ± 0.054 | 0.067 ± 0.044 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.188 ± 0.046 | 0.744 ± 0.110 | 0.188 ± 0.156 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.178 ± 0.046 | 0.719 ± 0.074 | 0.137 ± 0.113 |
| 0.05 | 1024 | Spectral signature | 0.050 ± 0.047 | 0.447 ± 0.036 | 0.051 ± 0.056 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.226 ± 0.054 | 0.793 ± 0.087 | 0.184 ± 0.107 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.182 ± 0.036 | 0.734 ± 0.065 | 0.180 ± 0.149 |
| 0.05 | 8192 | Spectral signature | 0.079 ± 0.031 | 0.469 ± 0.044 | 0.075 ± 0.063 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.248 ± 0.026 | 0.804 ± 0.034 | 0.161 ± 0.027 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.192 ± 0.022 | 0.760 ± 0.033 | 0.224 ± 0.089 |
| 0.05 | None | Spectral signature | 0.082 ± 0.051 | 0.476 ± 0.053 | 0.082 ± 0.063 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.240 ± 0.041 | 0.629 ± 0.084 | 0.110 ± 0.032 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.228 ± 0.041 | 0.623 ± 0.061 | 0.105 ± 0.036 |
| 0.1 | 128 | Spectral signature | 0.117 ± 0.044 | 0.491 ± 0.052 | 0.050 ± 0.027 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.388 ± 0.039 | 0.810 ± 0.036 | 0.288 ± 0.061 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.366 ± 0.025 | 0.796 ± 0.030 | 0.329 ± 0.095 |
| 0.1 | 1024 | Spectral signature | 0.144 ± 0.012 | 0.516 ± 0.023 | 0.058 ± 0.036 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.426 ± 0.023 | 0.846 ± 0.015 | 0.357 ± 0.106 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.351 ± 0.024 | 0.787 ± 0.027 | 0.275 ± 0.057 |
| 0.1 | 8192 | Spectral signature | 0.160 ± 0.029 | 0.521 ± 0.046 | 0.103 ± 0.049 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.452 ± 0.027 | 0.868 ± 0.026 | 0.374 ± 0.056 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.352 ± 0.015 | 0.798 ± 0.016 | 0.316 ± 0.044 |
| 0.1 | None | Spectral signature | 0.174 ± 0.032 | 0.522 ± 0.043 | 0.108 ± 0.052 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.6610, CA drop=+0.0291 -> NOT VALID: fix the reproduction first

