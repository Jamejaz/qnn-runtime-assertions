# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9836 | 0.0343 | 0.2616 | 0.900 (0.891–0.910) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.465 | 0.517 | 0.051 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.420 | 0.463 | 0.038 |
| Spectral signature | 128 | 0.503 | 0.501 | 0.052 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.535 | 0.611 | 0.107 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.418 | 0.558 | 0.118 |
| Spectral signature | 1024 | 0.505 | 0.513 | 0.061 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.568 | 0.676 | 0.199 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.416 | 0.542 | 0.118 |
| Spectral signature | 8192 | 0.515 | 0.518 | 0.050 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.584 | 0.697 | 0.229 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.420 | 0.546 | 0.123 |
| Spectral signature | exact | 0.512 | 0.530 | 0.056 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.045 ± 0.016 | 0.772 ± 0.128 | 0.280 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.006 | 0.645 ± 0.123 | 0.180 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.080 ± 0.070 | 0.613 ± 0.080 | 0.160 ± 0.142 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.044 ± 0.008 | 0.725 ± 0.049 | 0.140 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.051 ± 0.010 | 0.750 ± 0.067 | 0.140 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.128 ± 0.054 | 0.789 ± 0.139 | 0.380 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.058 ± 0.011 | 0.782 ± 0.071 | 0.120 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.040 ± 0.014 | 0.718 ± 0.105 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.112 ± 0.113 | 0.798 ± 0.132 | 0.440 ± 0.226 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.057 ± 0.014 | 0.807 ± 0.072 | 0.200 ± 0.088 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.048 ± 0.011 | 0.717 ± 0.099 | 0.060 ± 0.068 |
| 0.01 | None | Spectral signature | 0.128 ± 0.089 | 0.798 ± 0.124 | 0.440 ± 0.226 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.157 ± 0.022 | 0.704 ± 0.057 | 0.161 ± 0.081 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.157 ± 0.017 | 0.717 ± 0.031 | 0.157 ± 0.081 |
| 0.05 | 128 | Spectral signature | 0.145 ± 0.047 | 0.629 ± 0.037 | 0.137 ± 0.057 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.202 ± 0.026 | 0.769 ± 0.039 | 0.227 ± 0.092 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.193 ± 0.042 | 0.779 ± 0.058 | 0.255 ± 0.102 |
| 0.05 | 1024 | Spectral signature | 0.293 ± 0.041 | 0.764 ± 0.019 | 0.329 ± 0.044 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.237 ± 0.024 | 0.828 ± 0.025 | 0.298 ± 0.072 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.206 ± 0.024 | 0.785 ± 0.060 | 0.235 ± 0.137 |
| 0.05 | 8192 | Spectral signature | 0.343 ± 0.032 | 0.807 ± 0.024 | 0.388 ± 0.047 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.239 ± 0.025 | 0.825 ± 0.044 | 0.259 ± 0.096 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.198 ± 0.026 | 0.763 ± 0.040 | 0.192 ± 0.083 |
| 0.05 | None | Spectral signature | 0.362 ± 0.014 | 0.809 ± 0.017 | 0.400 ± 0.047 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.298 ± 0.018 | 0.744 ± 0.029 | 0.191 ± 0.045 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.310 ± 0.043 | 0.749 ± 0.036 | 0.181 ± 0.076 |
| 0.1 | 128 | Spectral signature | 0.229 ± 0.036 | 0.626 ± 0.035 | 0.151 ± 0.074 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.397 ± 0.065 | 0.835 ± 0.055 | 0.331 ± 0.116 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.413 ± 0.058 | 0.837 ± 0.047 | 0.323 ± 0.081 |
| 0.1 | 1024 | Spectral signature | 0.406 ± 0.030 | 0.775 ± 0.020 | 0.376 ± 0.053 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.527 ± 0.054 | 0.923 ± 0.025 | 0.563 ± 0.094 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.427 ± 0.043 | 0.856 ± 0.025 | 0.361 ± 0.074 |
| 0.1 | 8192 | Spectral signature | 0.484 ± 0.014 | 0.825 ± 0.006 | 0.434 ± 0.031 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.492 ± 0.006 | 0.905 ± 0.003 | 0.477 ± 0.054 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.446 ± 0.006 | 0.869 ± 0.005 | 0.406 ± 0.030 |
| 0.1 | None | Spectral signature | 0.481 ± 0.008 | 0.829 ± 0.004 | 0.441 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0343, CA drop=-0.0002 -> NOT VALID: fix the reproduction first

