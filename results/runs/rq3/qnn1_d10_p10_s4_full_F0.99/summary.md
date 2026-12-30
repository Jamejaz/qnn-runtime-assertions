# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9603 | 0.8118 | 0.0066 | 0.990 (0.987–0.993) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 128 | 0.471 | 0.629 | 0.122 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.429 | 0.571 | 0.064 |
| Spectral signature | 128 | 0.323 | 0.466 | 0.032 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.529 | 0.702 | 0.080 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.454 | 0.633 | 0.334 |
| Spectral signature | 1024 | 0.294 | 0.428 | 0.026 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.727 | 0.879 | 0.286 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.507 | 0.718 | 0.380 |
| Spectral signature | 8192 | 0.298 | 0.441 | 0.032 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.758 | 0.910 | 0.440 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | exact | 0.516 | 0.750 | 0.388 |
| Spectral signature | exact | 0.295 | 0.438 | 0.032 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.006 | 0.638 ± 0.084 | 0.040 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.005 | 0.593 ± 0.057 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.481 ± 0.170 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.042 ± 0.007 | 0.698 ± 0.080 | 0.120 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.039 ± 0.010 | 0.663 ± 0.136 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.388 ± 0.036 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.045 ± 0.011 | 0.710 ± 0.044 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.038 ± 0.011 | 0.613 ± 0.050 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.379 ± 0.082 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.043 ± 0.013 | 0.675 ± 0.110 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.042 ± 0.010 | 0.638 ± 0.093 | 0.100 ± 0.124 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.368 ± 0.076 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.132 ± 0.030 | 0.609 ± 0.061 | 0.098 ± 0.067 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.140 ± 0.036 | 0.599 ± 0.054 | 0.067 ± 0.053 |
| 0.05 | 128 | Spectral signature | 0.050 ± 0.029 | 0.481 ± 0.041 | 0.031 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.196 ± 0.031 | 0.730 ± 0.047 | 0.169 ± 0.174 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.184 ± 0.038 | 0.686 ± 0.089 | 0.176 ± 0.124 |
| 0.05 | 1024 | Spectral signature | 0.038 ± 0.033 | 0.397 ± 0.038 | 0.020 ± 0.024 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.206 ± 0.044 | 0.719 ± 0.043 | 0.243 ± 0.259 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.226 ± 0.046 | 0.694 ± 0.100 | 0.149 ± 0.118 |
| 0.05 | 8192 | Spectral signature | 0.031 ± 0.024 | 0.379 ± 0.054 | 0.035 ± 0.027 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.205 ± 0.025 | 0.724 ± 0.034 | 0.263 ± 0.194 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.233 ± 0.035 | 0.714 ± 0.104 | 0.102 ± 0.087 |
| 0.05 | None | Spectral signature | 0.035 ± 0.016 | 0.382 ± 0.060 | 0.035 ± 0.020 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.231 ± 0.021 | 0.626 ± 0.039 | 0.144 ± 0.062 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.232 ± 0.020 | 0.614 ± 0.047 | 0.103 ± 0.067 |
| 0.1 | 128 | Spectral signature | 0.126 ± 0.027 | 0.506 ± 0.051 | 0.054 ± 0.038 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.309 ± 0.032 | 0.692 ± 0.036 | 0.295 ± 0.180 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.311 ± 0.046 | 0.686 ± 0.064 | 0.321 ± 0.123 |
| 0.1 | 1024 | Spectral signature | 0.057 ± 0.021 | 0.410 ± 0.033 | 0.019 ± 0.012 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.348 ± 0.052 | 0.717 ± 0.092 | 0.269 ± 0.175 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.364 ± 0.079 | 0.748 ± 0.059 | 0.406 ± 0.148 |
| 0.1 | 8192 | Spectral signature | 0.054 ± 0.020 | 0.391 ± 0.026 | 0.017 ± 0.010 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.448 ± 0.121 | 0.822 ± 0.127 | 0.443 ± 0.183 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.379 ± 0.050 | 0.754 ± 0.051 | 0.409 ± 0.129 |
| 0.1 | None | Spectral signature | 0.058 ± 0.027 | 0.389 ± 0.025 | 0.015 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.8118, CA drop=+0.0255 -> NOT VALID: fix the reproduction first

