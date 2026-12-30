# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9865 | 0.8709 | 0.9962 | 0.090 (0.014–0.187) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.688 | 0.793 | 0.354 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.693 | 0.809 | 0.372 |
| Spectral signature | 128 | 0.527 | 0.553 | 0.084 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.891 | 0.966 | 0.856 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.837 | 0.934 | 0.754 |
| Spectral signature | 1024 | 0.557 | 0.611 | 0.183 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.943 | 0.986 | 0.949 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.860 | 0.954 | 0.799 |
| Spectral signature | 8192 | 0.555 | 0.618 | 0.232 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.950 | 0.988 | 0.957 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.872 | 0.960 | 0.827 |
| Spectral signature | exact | 0.557 | 0.622 | 0.238 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.046 ± 0.007 | 0.745 ± 0.087 | 0.140 ± 0.142 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.044 ± 0.011 | 0.723 ± 0.110 | 0.160 ± 0.167 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.510 ± 0.098 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.062 ± 0.008 | 0.874 ± 0.032 | 0.300 ± 0.152 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.043 ± 0.005 | 0.771 ± 0.080 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.048 ± 0.089 | 0.637 ± 0.200 | 0.100 ± 0.152 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.071 ± 0.007 | 0.898 ± 0.029 | 0.460 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.061 ± 0.008 | 0.859 ± 0.088 | 0.280 ± 0.321 |
| 0.01 | 8192 | Spectral signature | 0.064 ± 0.109 | 0.672 ± 0.127 | 0.120 ± 0.162 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.071 ± 0.005 | 0.892 ± 0.020 | 0.480 ± 0.136 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.061 ± 0.013 | 0.874 ± 0.052 | 0.280 ± 0.239 |
| 0.01 | None | Spectral signature | 0.064 ± 0.109 | 0.683 ± 0.121 | 0.140 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.190 ± 0.041 | 0.800 ± 0.089 | 0.224 ± 0.180 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.212 ± 0.011 | 0.812 ± 0.038 | 0.267 ± 0.112 |
| 0.05 | 128 | Spectral signature | 0.157 ± 0.046 | 0.640 ± 0.056 | 0.176 ± 0.073 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.297 ± 0.040 | 0.909 ± 0.042 | 0.478 ± 0.110 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.284 ± 0.043 | 0.906 ± 0.040 | 0.467 ± 0.095 |
| 0.05 | 1024 | Spectral signature | 0.243 ± 0.056 | 0.725 ± 0.026 | 0.278 ± 0.087 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.336 ± 0.029 | 0.926 ± 0.019 | 0.475 ± 0.027 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.316 ± 0.037 | 0.924 ± 0.026 | 0.463 ± 0.092 |
| 0.05 | 8192 | Spectral signature | 0.277 ± 0.064 | 0.771 ± 0.049 | 0.329 ± 0.096 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.339 ± 0.022 | 0.935 ± 0.022 | 0.600 ± 0.142 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.321 ± 0.030 | 0.924 ± 0.028 | 0.525 ± 0.155 |
| 0.05 | None | Spectral signature | 0.265 ± 0.082 | 0.772 ± 0.063 | 0.325 ± 0.112 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.388 ± 0.016 | 0.828 ± 0.015 | 0.306 ± 0.104 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.386 ± 0.017 | 0.831 ± 0.007 | 0.296 ± 0.074 |
| 0.1 | 128 | Spectral signature | 0.270 ± 0.039 | 0.670 ± 0.039 | 0.178 ± 0.021 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.588 ± 0.096 | 0.951 ± 0.026 | 0.715 ± 0.168 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.518 ± 0.021 | 0.931 ± 0.011 | 0.628 ± 0.051 |
| 0.1 | 1024 | Spectral signature | 0.418 ± 0.031 | 0.789 ± 0.010 | 0.402 ± 0.052 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.842 ± 0.100 | 0.984 ± 0.013 | 0.919 ± 0.087 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.569 ± 0.008 | 0.944 ± 0.005 | 0.676 ± 0.057 |
| 0.1 | 8192 | Spectral signature | 0.471 ± 0.018 | 0.831 ± 0.017 | 0.456 ± 0.048 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.901 ± 0.034 | 0.990 ± 0.007 | 0.956 ± 0.045 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.565 ± 0.005 | 0.945 ± 0.006 | 0.674 ± 0.051 |
| 0.1 | None | Spectral signature | 0.459 ± 0.020 | 0.834 ± 0.015 | 0.472 ± 0.060 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.8709, CA drop=+0.0007 -> NOT VALID: fix the reproduction first

