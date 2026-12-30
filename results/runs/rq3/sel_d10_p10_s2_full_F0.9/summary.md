# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9851 | 0.9808 | 0.9789 | 0.1539 | 0.900 (0.890–0.910) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 128 | 0.478 | 0.640 | 0.095 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.386 | 0.524 | 0.042 |
| Spectral signature | 128 | 0.342 | 0.486 | 0.044 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.497 | 0.620 | 0.366 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.498 | 0.625 | 0.367 |
| Spectral signature | 1024 | 0.463 | 0.644 | 0.242 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.513 | 0.615 | 0.379 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.513 | 0.621 | 0.381 |
| Spectral signature | 8192 | 0.498 | 0.691 | 0.327 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | exact | 0.513 | 0.626 | 0.383 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.510 | 0.626 | 0.389 |
| Spectral signature | exact | 0.514 | 0.707 | 0.353 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.034 ± 0.010 | 0.652 ± 0.144 | 0.120 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.035 ± 0.013 | 0.616 ± 0.123 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.452 ± 0.194 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.047 ± 0.016 | 0.702 ± 0.097 | 0.100 ± 0.088 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.044 ± 0.010 | 0.718 ± 0.067 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.401 ± 0.054 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.052 ± 0.013 | 0.768 ± 0.043 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.051 ± 0.018 | 0.764 ± 0.055 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.339 ± 0.054 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.059 ± 0.009 | 0.786 ± 0.051 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.056 ± 0.017 | 0.760 ± 0.079 | 0.060 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.338 ± 0.077 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.130 ± 0.013 | 0.618 ± 0.024 | 0.129 ± 0.050 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.116 ± 0.020 | 0.580 ± 0.056 | 0.071 ± 0.044 |
| 0.05 | 128 | Spectral signature | 0.050 ± 0.025 | 0.471 ± 0.024 | 0.039 ± 0.038 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.162 ± 0.026 | 0.686 ± 0.042 | 0.094 ± 0.087 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.160 ± 0.020 | 0.692 ± 0.019 | 0.078 ± 0.042 |
| 0.05 | 1024 | Spectral signature | 0.016 ± 0.028 | 0.428 ± 0.036 | 0.016 ± 0.027 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.184 ± 0.019 | 0.696 ± 0.028 | 0.047 ± 0.037 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.172 ± 0.025 | 0.697 ± 0.033 | 0.020 ± 0.042 |
| 0.05 | 8192 | Spectral signature | 0.025 ± 0.017 | 0.406 ± 0.050 | 0.027 ± 0.028 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.191 ± 0.029 | 0.727 ± 0.021 | 0.043 ± 0.044 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.179 ± 0.021 | 0.710 ± 0.019 | 0.020 ± 0.030 |
| 0.05 | None | Spectral signature | 0.022 ± 0.011 | 0.416 ± 0.041 | 0.016 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.233 ± 0.033 | 0.621 ± 0.049 | 0.102 ± 0.054 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.246 ± 0.027 | 0.638 ± 0.032 | 0.093 ± 0.031 |
| 0.1 | 128 | Spectral signature | 0.098 ± 0.038 | 0.473 ± 0.028 | 0.048 ± 0.025 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.287 ± 0.037 | 0.690 ± 0.045 | 0.137 ± 0.097 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.287 ± 0.032 | 0.693 ± 0.043 | 0.117 ± 0.097 |
| 0.1 | 1024 | Spectral signature | 0.070 ± 0.021 | 0.442 ± 0.019 | 0.017 ± 0.010 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.299 ± 0.029 | 0.711 ± 0.038 | 0.091 ± 0.120 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.297 ± 0.031 | 0.722 ± 0.038 | 0.043 ± 0.049 |
| 0.1 | 8192 | Spectral signature | 0.067 ± 0.025 | 0.431 ± 0.030 | 0.024 ± 0.013 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.317 ± 0.022 | 0.727 ± 0.027 | 0.087 ± 0.123 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.301 ± 0.037 | 0.721 ± 0.022 | 0.059 ± 0.133 |
| 0.1 | None | Spectral signature | 0.062 ± 0.030 | 0.428 ± 0.040 | 0.035 ± 0.019 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9789, CA drop=+0.0043 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.478, 1024 shots: 0.498, 8192 shots: 0.513, None shots: 0.513 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

