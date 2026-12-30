# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9970 | 1.0000 | 0.9580 | 0.898 (0.859–0.926) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.346 | 0.642 | 0.102 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.344 | 0.658 | 0.112 |
| Spectral signature | 128 | 0.200 | 0.517 | 0.074 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.598 | 0.894 | 0.534 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.508 | 0.818 | 0.348 |
| Spectral signature | 1024 | 0.365 | 0.652 | 0.194 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.977 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.948 | 0.997 | 0.984 |
| Spectral signature | 8192 | 0.603 | 0.859 | 0.656 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.988 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.839 | 1.000 | 1.000 |
| Spectral signature | exact | 0.648 | 0.880 | 0.804 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.005 | 0.752 ± 0.146 | 0.120 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.008 | 0.606 ± 0.088 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.398 ± 0.183 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.047 ± 0.013 | 0.802 ± 0.063 | 0.160 ± 0.272 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.042 ± 0.005 | 0.766 ± 0.083 | 0.120 ± 0.222 |
| 0.01 | 1024 | Spectral signature | 0.062 ± 0.105 | 0.550 ± 0.222 | 0.160 ± 0.208 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.070 ± 0.027 | 0.821 ± 0.094 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.062 ± 0.031 | 0.804 ± 0.078 | 0.080 ± 0.222 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.703 ± 0.283 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.856 ± 0.132 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.042 ± 0.039 | 0.764 ± 0.046 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.732 ± 0.212 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.146 ± 0.027 | 0.667 ± 0.050 | 0.100 ± 0.099 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.128 ± 0.019 | 0.596 ± 0.049 | 0.062 ± 0.026 |
| 0.05 | 128 | Spectral signature | 0.055 ± 0.063 | 0.480 ± 0.074 | 0.046 ± 0.040 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.217 ± 0.086 | 0.787 ± 0.123 | 0.223 ± 0.186 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.183 ± 0.060 | 0.727 ± 0.166 | 0.100 ± 0.026 |
| 0.05 | 1024 | Spectral signature | 0.123 ± 0.054 | 0.618 ± 0.117 | 0.115 ± 0.083 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.565 ± 0.465 | 0.891 ± 0.144 | 0.469 ± 0.613 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.233 ± 0.028 | 0.790 ± 0.026 | 0.054 ± 0.125 |
| 0.05 | 8192 | Spectral signature | 0.265 ± 0.128 | 0.738 ± 0.089 | 0.285 ± 0.190 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.958 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.172 ± 0.055 | 0.802 ± 0.022 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.222 ± 0.095 | 0.763 ± 0.109 | 0.138 ± 0.181 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.249 ± 0.039 | 0.652 ± 0.056 | 0.124 ± 0.068 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.207 ± 0.020 | 0.599 ± 0.030 | 0.051 ± 0.010 |
| 0.1 | 128 | Spectral signature | 0.108 ± 0.024 | 0.490 ± 0.034 | 0.051 ± 0.019 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.370 ± 0.042 | 0.815 ± 0.025 | 0.262 ± 0.150 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.358 ± 0.046 | 0.798 ± 0.035 | 0.175 ± 0.121 |
| 0.1 | 1024 | Spectral signature | 0.274 ± 0.055 | 0.657 ± 0.069 | 0.175 ± 0.094 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.968 ± 0.025 | 0.999 ± 0.002 | 0.989 ± 0.012 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.957 ± 0.010 | 0.998 ± 0.001 | 0.989 ± 0.012 |
| 0.1 | 8192 | Spectral signature | 0.508 ± 0.073 | 0.822 ± 0.044 | 0.513 ± 0.108 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.568 ± 0.238 | 0.897 ± 0.072 | 0.393 ± 0.422 |
| 0.1 | None | Spectral signature | 0.575 ± 0.052 | 0.843 ± 0.059 | 0.665 ± 0.076 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0000 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.346, 1024 shots: 0.598, 8192 shots: 0.977, None shots: 0.988 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

