# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9829 | 1.0000 | 0.9865 | 0.501 (0.435–0.555) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.441 | 0.592 | 0.093 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.471 | 0.633 | 0.097 |
| Spectral signature | 128 | 0.373 | 0.520 | 0.059 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.607 | 0.799 | 0.409 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.554 | 0.750 | 0.325 |
| Spectral signature | 1024 | 0.429 | 0.587 | 0.112 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.649 | 0.833 | 0.526 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.598 | 0.809 | 0.404 |
| Spectral signature | 8192 | 0.493 | 0.667 | 0.215 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | exact | 0.679 | 0.860 | 0.574 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | exact | 0.605 | 0.809 | 0.352 |
| Spectral signature | exact | 0.492 | 0.670 | 0.213 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.008 | 0.630 ± 0.118 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.008 | 0.592 ± 0.113 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.415 ± 0.195 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.031 ± 0.011 | 0.611 ± 0.066 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.022 ± 0.011 | 0.494 ± 0.165 | 0.060 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.032 ± 0.089 | 0.553 ± 0.164 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.034 ± 0.010 | 0.685 ± 0.128 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.020 ± 0.014 | 0.436 ± 0.093 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.494 ± 0.124 | 0.080 ± 0.162 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.035 ± 0.007 | 0.705 ± 0.143 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.016 ± 0.009 | 0.441 ± 0.116 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.490 ± 0.132 | 0.060 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.148 ± 0.033 | 0.643 ± 0.041 | 0.125 ± 0.028 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.131 ± 0.052 | 0.577 ± 0.112 | 0.090 ± 0.044 |
| 0.05 | 128 | Spectral signature | 0.079 ± 0.048 | 0.527 ± 0.054 | 0.071 ± 0.061 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.161 ± 0.023 | 0.737 ± 0.040 | 0.149 ± 0.037 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.114 ± 0.041 | 0.578 ± 0.166 | 0.086 ± 0.092 |
| 0.05 | 1024 | Spectral signature | 0.117 ± 0.045 | 0.596 ± 0.055 | 0.106 ± 0.066 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.171 ± 0.020 | 0.735 ± 0.054 | 0.024 ± 0.020 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.076 ± 0.063 | 0.470 ± 0.236 | 0.051 ± 0.103 |
| 0.05 | 8192 | Spectral signature | 0.120 ± 0.011 | 0.589 ± 0.039 | 0.125 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.167 ± 0.012 | 0.723 ± 0.038 | 0.031 ± 0.013 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.056 ± 0.066 | 0.404 ± 0.246 | 0.043 ± 0.120 |
| 0.05 | None | Spectral signature | 0.117 ± 0.011 | 0.595 ± 0.033 | 0.110 ± 0.033 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.228 ± 0.020 | 0.615 ± 0.035 | 0.108 ± 0.035 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.229 ± 0.025 | 0.621 ± 0.032 | 0.099 ± 0.035 |
| 0.1 | 128 | Spectral signature | 0.129 ± 0.029 | 0.518 ± 0.031 | 0.064 ± 0.042 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.321 ± 0.045 | 0.771 ± 0.058 | 0.191 ± 0.092 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.311 ± 0.029 | 0.754 ± 0.035 | 0.152 ± 0.059 |
| 0.1 | 1024 | Spectral signature | 0.170 ± 0.012 | 0.553 ± 0.020 | 0.090 ± 0.017 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.307 ± 0.049 | 0.742 ± 0.060 | 0.094 ± 0.077 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.166 ± 0.148 | 0.537 ± 0.288 | 0.086 ± 0.142 |
| 0.1 | 8192 | Spectral signature | 0.204 ± 0.021 | 0.589 ± 0.031 | 0.119 ± 0.045 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.294 ± 0.034 | 0.711 ± 0.018 | 0.101 ± 0.117 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.139 ± 0.109 | 0.497 ± 0.213 | 0.046 ± 0.109 |
| 0.1 | None | Spectral signature | 0.210 ± 0.054 | 0.601 ± 0.047 | 0.138 ± 0.036 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0029 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.471, 1024 shots: 0.607, 8192 shots: 0.649, None shots: 0.679 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

