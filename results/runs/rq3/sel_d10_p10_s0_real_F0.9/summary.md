# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9851 | 0.9793 | 0.9912 | 0.0910 | 0.901 (0.885–0.915) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.595 | 0.760 | 0.219 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.565 | 0.754 | 0.213 |
| Spectral signature | 128 | 0.425 | 0.588 | 0.124 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.691 | 0.846 | 0.561 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.676 | 0.863 | 0.518 |
| Spectral signature | 1024 | 0.456 | 0.641 | 0.288 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.748 | 0.863 | 0.666 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.705 | 0.884 | 0.638 |
| Spectral signature | 8192 | 0.462 | 0.648 | 0.344 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.751 | 0.864 | 0.672 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | exact | 0.711 | 0.891 | 0.644 |
| Spectral signature | exact | 0.459 | 0.646 | 0.360 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.009 | 0.643 ± 0.062 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.014 | 0.645 ± 0.172 | 0.100 ± 0.088 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.436 ± 0.135 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.056 ± 0.009 | 0.803 ± 0.077 | 0.220 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.056 ± 0.009 | 0.813 ± 0.069 | 0.200 ± 0.196 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.527 ± 0.155 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.055 ± 0.005 | 0.839 ± 0.044 | 0.240 ± 0.188 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.053 ± 0.007 | 0.837 ± 0.050 | 0.300 ± 0.232 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.505 ± 0.148 | 0.120 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.058 ± 0.005 | 0.837 ± 0.026 | 0.260 ± 0.188 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.051 ± 0.006 | 0.823 ± 0.062 | 0.280 ± 0.222 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.497 ± 0.149 | 0.080 ± 0.104 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.162 ± 0.024 | 0.679 ± 0.056 | 0.125 ± 0.087 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.163 ± 0.024 | 0.684 ± 0.038 | 0.106 ± 0.044 |
| 0.05 | 128 | Spectral signature | 0.041 ± 0.022 | 0.472 ± 0.034 | 0.031 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.236 ± 0.022 | 0.830 ± 0.036 | 0.227 ± 0.213 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.231 ± 0.015 | 0.818 ± 0.020 | 0.129 ± 0.070 |
| 0.05 | 1024 | Spectral signature | 0.082 ± 0.021 | 0.530 ± 0.070 | 0.090 ± 0.033 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.245 ± 0.024 | 0.847 ± 0.032 | 0.294 ± 0.113 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.238 ± 0.017 | 0.859 ± 0.036 | 0.353 ± 0.181 |
| 0.05 | 8192 | Spectral signature | 0.113 ± 0.035 | 0.545 ± 0.056 | 0.106 ± 0.044 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.257 ± 0.018 | 0.858 ± 0.027 | 0.337 ± 0.120 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.243 ± 0.014 | 0.863 ± 0.026 | 0.353 ± 0.128 |
| 0.05 | None | Spectral signature | 0.117 ± 0.033 | 0.551 ± 0.051 | 0.110 ± 0.037 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.292 ± 0.042 | 0.708 ± 0.038 | 0.202 ± 0.048 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.306 ± 0.038 | 0.718 ± 0.042 | 0.204 ± 0.074 |
| 0.1 | 128 | Spectral signature | 0.102 ± 0.018 | 0.483 ± 0.034 | 0.031 ± 0.033 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.417 ± 0.043 | 0.854 ± 0.035 | 0.344 ± 0.090 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.407 ± 0.035 | 0.858 ± 0.032 | 0.337 ± 0.095 |
| 0.1 | 1024 | Spectral signature | 0.236 ± 0.051 | 0.625 ± 0.051 | 0.144 ± 0.054 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.573 ± 0.191 | 0.899 ± 0.033 | 0.594 ± 0.193 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.443 ± 0.037 | 0.889 ± 0.022 | 0.431 ± 0.103 |
| 0.1 | 8192 | Spectral signature | 0.268 ± 0.061 | 0.639 ± 0.052 | 0.200 ± 0.110 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.590 ± 0.222 | 0.902 ± 0.030 | 0.613 ± 0.234 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.438 ± 0.023 | 0.893 ± 0.018 | 0.498 ± 0.065 |
| 0.1 | None | Spectral signature | 0.276 ± 0.054 | 0.648 ± 0.050 | 0.226 ± 0.086 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9912, CA drop=+0.0058 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.595, 1024 shots: 0.691, 8192 shots: 0.748, None shots: 0.751 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

