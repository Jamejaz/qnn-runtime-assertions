# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9572 | 0.6459 | 0.0050 | 0.990 (0.988–0.992) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.487 | 0.658 | 0.145 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.348 | 0.560 | 0.091 |
| Spectral signature | 128 | 0.373 | 0.521 | 0.070 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.535 | 0.714 | 0.187 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.340 | 0.541 | 0.184 |
| Spectral signature | 1024 | 0.414 | 0.567 | 0.077 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.583 | 0.749 | 0.208 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.361 | 0.566 | 0.232 |
| Spectral signature | 8192 | 0.430 | 0.583 | 0.082 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.595 | 0.761 | 0.226 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.367 | 0.555 | 0.231 |
| Spectral signature | exact | 0.431 | 0.585 | 0.086 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.045 ± 0.010 | 0.712 ± 0.054 | 0.200 ± 0.000 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.043 ± 0.010 | 0.703 ± 0.076 | 0.200 ± 0.088 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.579 ± 0.119 | 0.100 ± 0.088 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.052 ± 0.010 | 0.752 ± 0.074 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.033 ± 0.032 | 0.590 ± 0.271 | 0.080 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.080 ± 0.099 | 0.639 ± 0.132 | 0.160 ± 0.142 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.055 ± 0.007 | 0.748 ± 0.065 | 0.120 ± 0.136 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.025 ± 0.028 | 0.545 ± 0.229 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.096 ± 0.083 | 0.662 ± 0.103 | 0.160 ± 0.167 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.056 ± 0.007 | 0.743 ± 0.065 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.022 ± 0.020 | 0.530 ± 0.197 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.048 ± 0.054 | 0.665 ± 0.107 | 0.160 ± 0.188 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.153 ± 0.026 | 0.672 ± 0.056 | 0.192 ± 0.063 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.137 ± 0.029 | 0.655 ± 0.088 | 0.110 ± 0.063 |
| 0.05 | 128 | Spectral signature | 0.094 ± 0.065 | 0.542 ± 0.061 | 0.067 ± 0.041 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.196 ± 0.041 | 0.737 ± 0.048 | 0.129 ± 0.053 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.202 ± 0.057 | 0.736 ± 0.105 | 0.184 ± 0.107 |
| 0.05 | 1024 | Spectral signature | 0.148 ± 0.036 | 0.658 ± 0.037 | 0.153 ± 0.056 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.211 ± 0.014 | 0.748 ± 0.047 | 0.196 ± 0.064 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.227 ± 0.023 | 0.798 ± 0.050 | 0.353 ± 0.103 |
| 0.05 | 8192 | Spectral signature | 0.161 ± 0.051 | 0.684 ± 0.023 | 0.153 ± 0.076 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.214 ± 0.022 | 0.777 ± 0.041 | 0.220 ± 0.154 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.226 ± 0.025 | 0.792 ± 0.061 | 0.376 ± 0.099 |
| 0.05 | None | Spectral signature | 0.170 ± 0.059 | 0.695 ± 0.032 | 0.157 ± 0.083 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.283 ± 0.029 | 0.707 ± 0.043 | 0.172 ± 0.052 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.237 ± 0.072 | 0.650 ± 0.104 | 0.131 ± 0.105 |
| 0.1 | 128 | Spectral signature | 0.168 ± 0.034 | 0.575 ± 0.019 | 0.080 ± 0.051 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.372 ± 0.008 | 0.759 ± 0.032 | 0.243 ± 0.121 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.374 ± 0.016 | 0.788 ± 0.029 | 0.363 ± 0.164 |
| 0.1 | 1024 | Spectral signature | 0.243 ± 0.046 | 0.643 ± 0.049 | 0.166 ± 0.048 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.380 ± 0.015 | 0.768 ± 0.023 | 0.271 ± 0.122 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.403 ± 0.028 | 0.797 ± 0.031 | 0.449 ± 0.101 |
| 0.1 | 8192 | Spectral signature | 0.273 ± 0.031 | 0.670 ± 0.034 | 0.183 ± 0.019 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.383 ± 0.018 | 0.767 ± 0.025 | 0.292 ± 0.101 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.407 ± 0.027 | 0.779 ± 0.049 | 0.493 ± 0.071 |
| 0.1 | None | Spectral signature | 0.279 ± 0.029 | 0.673 ± 0.038 | 0.159 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.6459, CA drop=+0.0293 -> NOT VALID: fix the reproduction first

