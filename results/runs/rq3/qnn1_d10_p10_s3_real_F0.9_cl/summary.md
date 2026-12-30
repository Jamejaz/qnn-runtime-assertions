# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9851 | 0.0472 | 0.1253 | 0.900 (0.882–0.914) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.461 | 0.512 | 0.059 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.434 | 0.470 | 0.038 |
| Spectral signature | 128 | 0.501 | 0.504 | 0.060 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.443 | 0.610 | 0.099 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.408 | 0.448 | 0.034 |
| Spectral signature | 1024 | 0.488 | 0.488 | 0.051 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.258 | 0.402 | 0.006 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.533 | 0.721 | 0.166 |
| Spectral signature | 8192 | 0.491 | 0.488 | 0.059 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.408 | 0.474 | 0.036 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.514 | 0.703 | 0.159 |
| Spectral signature | exact | 0.498 | 0.497 | 0.061 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.009 | 0.701 ± 0.116 | 0.160 ± 0.167 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.016 | 0.671 ± 0.191 | 0.180 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.048 ± 0.054 | 0.533 ± 0.089 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.041 ± 0.012 | 0.690 ± 0.127 | 0.120 ± 0.333 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.013 | 0.746 ± 0.098 | 0.180 ± 0.184 |
| 0.01 | 1024 | Spectral signature | 0.064 ± 0.083 | 0.568 ± 0.142 | 0.160 ± 0.208 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.044 ± 0.011 | 0.730 ± 0.091 | 0.160 ± 0.226 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.040 ± 0.004 | 0.704 ± 0.177 | 0.220 ± 0.162 |
| 0.01 | 8192 | Spectral signature | 0.080 ± 0.122 | 0.612 ± 0.121 | 0.200 ± 0.176 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.056 ± 0.020 | 0.803 ± 0.118 | 0.200 ± 0.263 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.040 ± 0.003 | 0.769 ± 0.084 | 0.200 ± 0.176 |
| 0.01 | None | Spectral signature | 0.080 ± 0.070 | 0.631 ± 0.106 | 0.200 ± 0.196 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.169 ± 0.024 | 0.691 ± 0.043 | 0.122 ± 0.068 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.141 ± 0.072 | 0.621 ± 0.227 | 0.122 ± 0.150 |
| 0.05 | 128 | Spectral signature | 0.098 ± 0.035 | 0.569 ± 0.047 | 0.110 ± 0.061 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.194 ± 0.044 | 0.768 ± 0.082 | 0.239 ± 0.168 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.176 ± 0.029 | 0.756 ± 0.047 | 0.161 ± 0.047 |
| 0.05 | 1024 | Spectral signature | 0.135 ± 0.041 | 0.615 ± 0.044 | 0.145 ± 0.037 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.191 ± 0.043 | 0.796 ± 0.052 | 0.231 ± 0.129 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.173 ± 0.014 | 0.809 ± 0.023 | 0.212 ± 0.090 |
| 0.05 | 8192 | Spectral signature | 0.192 ± 0.035 | 0.650 ± 0.034 | 0.196 ± 0.024 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.199 ± 0.044 | 0.795 ± 0.027 | 0.188 ± 0.070 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.176 ± 0.011 | 0.814 ± 0.018 | 0.243 ± 0.061 |
| 0.05 | None | Spectral signature | 0.198 ± 0.047 | 0.656 ± 0.035 | 0.212 ± 0.058 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.265 ± 0.013 | 0.702 ± 0.031 | 0.124 ± 0.042 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.261 ± 0.010 | 0.687 ± 0.039 | 0.122 ± 0.061 |
| 0.1 | 128 | Spectral signature | 0.176 ± 0.034 | 0.572 ± 0.044 | 0.083 ± 0.031 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.364 ± 0.052 | 0.797 ± 0.057 | 0.269 ± 0.114 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.316 ± 0.034 | 0.793 ± 0.019 | 0.256 ± 0.022 |
| 0.1 | 1024 | Spectral signature | 0.262 ± 0.034 | 0.632 ± 0.019 | 0.189 ± 0.061 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.419 ± 0.041 | 0.853 ± 0.035 | 0.313 ± 0.093 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.311 ± 0.010 | 0.818 ± 0.012 | 0.293 ± 0.046 |
| 0.1 | 8192 | Spectral signature | 0.310 ± 0.012 | 0.656 ± 0.009 | 0.252 ± 0.017 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.442 ± 0.071 | 0.861 ± 0.062 | 0.407 ± 0.242 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.321 ± 0.004 | 0.831 ± 0.013 | 0.317 ± 0.041 |
| 0.1 | None | Spectral signature | 0.316 ± 0.019 | 0.664 ± 0.010 | 0.280 ± 0.042 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0472, CA drop=+0.0022 -> NOT VALID: fix the reproduction first

