# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9863 | 0.0532 | 0.1149 | 0.900 (0.886–0.914) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.507 | 0.570 | 0.083 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.453 | 0.518 | 0.061 |
| Spectral signature | 128 | 0.513 | 0.519 | 0.073 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.468 | 0.607 | 0.123 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.489 | 0.554 | 0.104 |
| Spectral signature | 1024 | 0.521 | 0.544 | 0.088 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.496 | 0.646 | 0.183 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.480 | 0.551 | 0.069 |
| Spectral signature | 8192 | 0.532 | 0.558 | 0.095 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.510 | 0.661 | 0.201 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.480 | 0.559 | 0.104 |
| Spectral signature | exact | 0.533 | 0.562 | 0.103 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.011 | 0.730 ± 0.103 | 0.140 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.007 | 0.626 ± 0.093 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.529 ± 0.118 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.012 | 0.813 ± 0.097 | 0.300 ± 0.263 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.046 ± 0.016 | 0.712 ± 0.116 | 0.080 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.537 ± 0.051 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.061 ± 0.007 | 0.848 ± 0.009 | 0.180 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.043 ± 0.018 | 0.679 ± 0.160 | 0.140 ± 0.188 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.531 ± 0.034 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.063 ± 0.010 | 0.850 ± 0.061 | 0.240 ± 0.226 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.044 ± 0.025 | 0.687 ± 0.186 | 0.060 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.526 ± 0.053 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.158 ± 0.019 | 0.696 ± 0.030 | 0.122 ± 0.040 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.148 ± 0.025 | 0.673 ± 0.052 | 0.141 ± 0.081 |
| 0.05 | 128 | Spectral signature | 0.098 ± 0.032 | 0.552 ± 0.040 | 0.075 ± 0.040 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.222 ± 0.049 | 0.813 ± 0.077 | 0.298 ± 0.181 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.188 ± 0.053 | 0.741 ± 0.108 | 0.216 ± 0.110 |
| 0.05 | 1024 | Spectral signature | 0.079 ± 0.014 | 0.553 ± 0.063 | 0.055 ± 0.040 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.329 ± 0.064 | 0.928 ± 0.037 | 0.584 ± 0.194 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.247 ± 0.060 | 0.812 ± 0.069 | 0.306 ± 0.100 |
| 0.05 | 8192 | Spectral signature | 0.072 ± 0.030 | 0.526 ± 0.070 | 0.071 ± 0.053 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.330 ± 0.025 | 0.934 ± 0.017 | 0.569 ± 0.161 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.245 ± 0.042 | 0.825 ± 0.040 | 0.200 ± 0.123 |
| 0.05 | None | Spectral signature | 0.079 ± 0.039 | 0.527 ± 0.075 | 0.063 ± 0.032 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.259 ± 0.009 | 0.680 ± 0.027 | 0.122 ± 0.038 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.254 ± 0.015 | 0.665 ± 0.012 | 0.107 ± 0.024 |
| 0.1 | 128 | Spectral signature | 0.154 ± 0.032 | 0.528 ± 0.028 | 0.070 ± 0.028 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.455 ± 0.042 | 0.890 ± 0.043 | 0.463 ± 0.155 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.440 ± 0.068 | 0.855 ± 0.051 | 0.365 ± 0.122 |
| 0.1 | 1024 | Spectral signature | 0.167 ± 0.042 | 0.559 ± 0.040 | 0.122 ± 0.057 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.626 ± 0.037 | 0.958 ± 0.010 | 0.804 ± 0.052 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.572 ± 0.080 | 0.923 ± 0.024 | 0.559 ± 0.128 |
| 0.1 | 8192 | Spectral signature | 0.181 ± 0.026 | 0.577 ± 0.006 | 0.109 ± 0.037 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.666 ± 0.075 | 0.962 ± 0.013 | 0.828 ± 0.055 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.601 ± 0.106 | 0.937 ± 0.033 | 0.652 ± 0.142 |
| 0.1 | None | Spectral signature | 0.167 ± 0.018 | 0.572 ± 0.010 | 0.130 ± 0.018 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0532, CA drop=-0.0029 -> NOT VALID: fix the reproduction first

