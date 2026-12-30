# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 1%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9832 | 0.9729 | 0.9962 | 0.090 (0.014–0.187) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.093 | 0.578 | 0.125 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.102 | 0.592 | 0.121 |
| Spectral signature | 128 | 0.035 | 0.488 | 0.036 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.121 | 0.694 | 0.089 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.109 | 0.612 | 0.028 |
| Spectral signature | 1024 | 0.032 | 0.452 | 0.036 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.126 | 0.706 | 0.056 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.117 | 0.686 | 0.093 |
| Spectral signature | 8192 | 0.035 | 0.446 | 0.040 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.121 | 0.704 | 0.089 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.116 | 0.684 | 0.073 |
| Spectral signature | exact | 0.032 | 0.449 | 0.040 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.005 | 0.637 ± 0.077 | 0.120 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.010 | 0.578 ± 0.164 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.428 ± 0.100 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.036 ± 0.018 | 0.675 ± 0.182 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.032 ± 0.014 | 0.619 ± 0.138 | 0.060 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.406 ± 0.170 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.042 ± 0.009 | 0.747 ± 0.023 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.037 ± 0.009 | 0.698 ± 0.068 | 0.060 ± 0.167 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.375 ± 0.137 | 0.080 ± 0.222 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.042 ± 0.008 | 0.743 ± 0.043 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.029 ± 0.019 | 0.611 ± 0.165 | 0.060 ± 0.167 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.360 ± 0.172 | 0.080 ± 0.222 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.138 ± 0.016 | 0.630 ± 0.066 | 0.110 ± 0.076 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.134 ± 0.036 | 0.629 ± 0.110 | 0.090 ± 0.033 |
| 0.05 | 128 | Spectral signature | 0.047 ± 0.048 | 0.491 ± 0.077 | 0.047 ± 0.041 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.165 ± 0.013 | 0.719 ± 0.033 | 0.086 ± 0.044 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.144 ± 0.012 | 0.678 ± 0.039 | 0.098 ± 0.093 |
| 0.05 | 1024 | Spectral signature | 0.060 ± 0.032 | 0.436 ± 0.028 | 0.047 ± 0.028 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.177 ± 0.031 | 0.744 ± 0.072 | 0.039 ± 0.046 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.161 ± 0.032 | 0.712 ± 0.039 | 0.071 ± 0.028 |
| 0.05 | 8192 | Spectral signature | 0.076 ± 0.009 | 0.415 ± 0.040 | 0.086 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.162 ± 0.024 | 0.730 ± 0.070 | 0.067 ± 0.050 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.155 ± 0.022 | 0.684 ± 0.026 | 0.090 ± 0.066 |
| 0.05 | None | Spectral signature | 0.072 ± 0.011 | 0.405 ± 0.036 | 0.086 ± 0.013 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.243 ± 0.022 | 0.646 ± 0.033 | 0.152 ± 0.029 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.227 ± 0.051 | 0.628 ± 0.069 | 0.117 ± 0.043 |
| 0.1 | 128 | Spectral signature | 0.092 ± 0.041 | 0.478 ± 0.040 | 0.043 ± 0.048 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.318 ± 0.056 | 0.739 ± 0.057 | 0.156 ± 0.117 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.261 ± 0.020 | 0.682 ± 0.019 | 0.167 ± 0.107 |
| 0.1 | 1024 | Spectral signature | 0.101 ± 0.021 | 0.439 ± 0.031 | 0.044 ± 0.010 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.391 ± 0.128 | 0.802 ± 0.092 | 0.291 ± 0.301 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.279 ± 0.012 | 0.693 ± 0.036 | 0.206 ± 0.105 |
| 0.1 | 8192 | Spectral signature | 0.114 ± 0.019 | 0.425 ± 0.012 | 0.069 ± 0.026 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.373 ± 0.132 | 0.773 ± 0.149 | 0.315 ± 0.247 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.269 ± 0.028 | 0.685 ± 0.051 | 0.144 ± 0.107 |
| 0.1 | None | Spectral signature | 0.111 ± 0.009 | 0.419 ± 0.020 | 0.065 ± 0.033 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9729, CA drop=+0.0041 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.102, 1024 shots: 0.121, 8192 shots: 0.126, None shots: 0.121 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

