# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9851 | 0.9810 | 0.9830 | 0.1278 | 0.900 (0.882–0.918) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.462 | 0.619 | 0.128 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.408 | 0.594 | 0.125 |
| Spectral signature | 128 | 0.375 | 0.529 | 0.065 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.502 | 0.656 | 0.080 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.442 | 0.604 | 0.284 |
| Spectral signature | 1024 | 0.524 | 0.703 | 0.244 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.514 | 0.700 | 0.169 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.483 | 0.617 | 0.349 |
| Spectral signature | 8192 | 0.541 | 0.722 | 0.278 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 0.505 | 0.710 | 0.350 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.495 | 0.626 | 0.369 |
| Spectral signature | exact | 0.555 | 0.737 | 0.305 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.035 ± 0.004 | 0.650 ± 0.063 | 0.100 ± 0.088 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.010 | 0.605 ± 0.085 | 0.120 ± 0.162 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.539 ± 0.128 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.036 ± 0.005 | 0.645 ± 0.058 | 0.140 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.030 ± 0.006 | 0.574 ± 0.089 | 0.080 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.498 ± 0.119 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.040 ± 0.011 | 0.685 ± 0.023 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.031 ± 0.006 | 0.601 ± 0.041 | 0.080 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.444 ± 0.156 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.043 ± 0.013 | 0.679 ± 0.060 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.030 ± 0.005 | 0.591 ± 0.039 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.413 ± 0.170 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.130 ± 0.029 | 0.599 ± 0.055 | 0.067 ± 0.037 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.115 ± 0.040 | 0.569 ± 0.085 | 0.094 ± 0.074 |
| 0.05 | 128 | Spectral signature | 0.082 ± 0.052 | 0.531 ± 0.025 | 0.082 ± 0.036 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.155 ± 0.015 | 0.660 ± 0.043 | 0.141 ± 0.070 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.148 ± 0.027 | 0.611 ± 0.046 | 0.106 ± 0.084 |
| 0.05 | 1024 | Spectral signature | 0.060 ± 0.032 | 0.536 ± 0.065 | 0.039 ± 0.024 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.173 ± 0.024 | 0.658 ± 0.050 | 0.106 ± 0.082 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.167 ± 0.035 | 0.609 ± 0.069 | 0.149 ± 0.066 |
| 0.05 | 8192 | Spectral signature | 0.050 ± 0.016 | 0.589 ± 0.052 | 0.031 ± 0.028 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.179 ± 0.027 | 0.669 ± 0.077 | 0.133 ± 0.113 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.177 ± 0.029 | 0.641 ± 0.044 | 0.129 ± 0.061 |
| 0.05 | None | Spectral signature | 0.050 ± 0.038 | 0.588 ± 0.041 | 0.031 ± 0.028 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.214 ± 0.031 | 0.574 ± 0.057 | 0.076 ± 0.039 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.200 ± 0.042 | 0.560 ± 0.069 | 0.078 ± 0.055 |
| 0.1 | 128 | Spectral signature | 0.148 ± 0.041 | 0.554 ± 0.033 | 0.063 ± 0.035 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.272 ± 0.031 | 0.663 ± 0.043 | 0.207 ± 0.111 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.255 ± 0.041 | 0.607 ± 0.050 | 0.211 ± 0.107 |
| 0.1 | 1024 | Spectral signature | 0.175 ± 0.048 | 0.578 ± 0.061 | 0.063 ± 0.026 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.292 ± 0.062 | 0.665 ± 0.066 | 0.189 ± 0.228 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.276 ± 0.054 | 0.628 ± 0.055 | 0.215 ± 0.071 |
| 0.1 | 8192 | Spectral signature | 0.178 ± 0.076 | 0.592 ± 0.073 | 0.046 ± 0.022 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.311 ± 0.047 | 0.694 ± 0.019 | 0.217 ± 0.187 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.271 ± 0.054 | 0.626 ± 0.066 | 0.235 ± 0.119 |
| 0.1 | None | Spectral signature | 0.170 ± 0.060 | 0.595 ± 0.059 | 0.044 ± 0.025 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9830, CA drop=+0.0041 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.462, 1024 shots: 0.502, 8192 shots: 0.514, None shots: 0.505 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

