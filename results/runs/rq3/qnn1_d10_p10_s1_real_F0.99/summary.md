# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9519 | 0.8250 | 0.0054 | 0.990 (0.989–0.991) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.595 | 0.774 | 0.244 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.597 | 0.782 | 0.274 |
| Spectral signature | 128 | 0.428 | 0.593 | 0.124 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.727 | 0.895 | 0.476 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.700 | 0.882 | 0.557 |
| Spectral signature | 1024 | 0.504 | 0.685 | 0.314 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.743 | 0.882 | 0.666 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.716 | 0.900 | 0.596 |
| Spectral signature | 8192 | 0.504 | 0.696 | 0.411 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.782 | 0.928 | 0.585 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.719 | 0.902 | 0.603 |
| Spectral signature | exact | 0.505 | 0.699 | 0.425 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.049 ± 0.010 | 0.765 ± 0.080 | 0.280 ± 0.269 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.043 ± 0.009 | 0.748 ± 0.089 | 0.180 ± 0.333 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.617 ± 0.148 | 0.180 ± 0.162 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.059 ± 0.007 | 0.767 ± 0.048 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.047 ± 0.008 | 0.775 ± 0.112 | 0.220 ± 0.283 |
| 0.01 | 1024 | Spectral signature | 0.096 ± 0.083 | 0.745 ± 0.072 | 0.360 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.048 ± 0.007 | 0.730 ± 0.078 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.051 ± 0.012 | 0.784 ± 0.033 | 0.220 ± 0.222 |
| 0.01 | 8192 | Spectral signature | 0.112 ± 0.133 | 0.772 ± 0.066 | 0.380 ± 0.136 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.053 ± 0.013 | 0.771 ± 0.042 | 0.120 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.053 ± 0.019 | 0.768 ± 0.120 | 0.140 ± 0.142 |
| 0.01 | None | Spectral signature | 0.176 ± 0.130 | 0.763 ± 0.076 | 0.400 ± 0.088 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.182 ± 0.026 | 0.716 ± 0.041 | 0.153 ± 0.087 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.188 ± 0.040 | 0.764 ± 0.045 | 0.251 ± 0.105 |
| 0.05 | 128 | Spectral signature | 0.195 ± 0.047 | 0.684 ± 0.067 | 0.180 ± 0.078 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.244 ± 0.023 | 0.797 ± 0.043 | 0.149 ± 0.074 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.199 ± 0.035 | 0.855 ± 0.055 | 0.447 ± 0.169 |
| 0.05 | 1024 | Spectral signature | 0.431 ± 0.056 | 0.821 ± 0.062 | 0.529 ± 0.089 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.266 ± 0.056 | 0.820 ± 0.035 | 0.255 ± 0.079 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.228 ± 0.031 | 0.770 ± 0.060 | 0.086 ± 0.044 |
| 0.05 | 8192 | Spectral signature | 0.501 ± 0.064 | 0.846 ± 0.066 | 0.635 ± 0.092 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.250 ± 0.037 | 0.808 ± 0.067 | 0.173 ± 0.081 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.223 ± 0.016 | 0.804 ± 0.120 | 0.255 ± 0.302 |
| 0.05 | None | Spectral signature | 0.507 ± 0.062 | 0.842 ± 0.064 | 0.635 ± 0.080 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.327 ± 0.023 | 0.751 ± 0.052 | 0.232 ± 0.138 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.270 ± 0.145 | 0.663 ± 0.215 | 0.217 ± 0.186 |
| 0.1 | 128 | Spectral signature | 0.250 ± 0.038 | 0.621 ± 0.031 | 0.178 ± 0.061 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.403 ± 0.096 | 0.818 ± 0.067 | 0.265 ± 0.290 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.403 ± 0.059 | 0.831 ± 0.053 | 0.368 ± 0.137 |
| 0.1 | 1024 | Spectral signature | 0.437 ± 0.077 | 0.781 ± 0.022 | 0.465 ± 0.115 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.474 ± 0.093 | 0.854 ± 0.051 | 0.469 ± 0.164 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.403 ± 0.027 | 0.842 ± 0.042 | 0.361 ± 0.178 |
| 0.1 | 8192 | Spectral signature | 0.494 ± 0.031 | 0.809 ± 0.012 | 0.572 ± 0.046 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.448 ± 0.076 | 0.840 ± 0.051 | 0.426 ± 0.115 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.407 ± 0.035 | 0.847 ± 0.047 | 0.391 ± 0.204 |
| 0.1 | None | Spectral signature | 0.496 ± 0.027 | 0.809 ± 0.014 | 0.559 ± 0.056 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.8250, CA drop=+0.0315 -> NOT VALID: fix the reproduction first

