# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9889 | 0.0249 | 0.0799 | 0.900 (0.879–0.916) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.443 | 0.587 | 0.097 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.423 | 0.569 | 0.074 |
| Spectral signature | 128 | 0.503 | 0.503 | 0.039 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.493 | 0.545 | 0.080 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.389 | 0.414 | 0.028 |
| Spectral signature | 1024 | 0.515 | 0.521 | 0.059 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.528 | 0.606 | 0.114 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.528 | 0.603 | 0.129 |
| Spectral signature | 8192 | 0.512 | 0.520 | 0.070 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.542 | 0.623 | 0.119 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.529 | 0.609 | 0.125 |
| Spectral signature | exact | 0.511 | 0.520 | 0.074 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.008 | 0.681 ± 0.086 | 0.100 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.015 | 0.614 ± 0.182 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.064 ± 0.044 | 0.600 ± 0.068 | 0.240 ± 0.142 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.055 ± 0.014 | 0.849 ± 0.055 | 0.140 ± 0.142 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.035 ± 0.021 | 0.632 ± 0.241 | 0.200 ± 0.291 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.520 ± 0.113 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.067 ± 0.006 | 0.889 ± 0.044 | 0.380 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.037 ± 0.016 | 0.654 ± 0.114 | 0.100 ± 0.124 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.442 ± 0.104 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.063 ± 0.011 | 0.872 ± 0.056 | 0.360 ± 0.226 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.022 ± 0.006 | 0.547 ± 0.077 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.455 ± 0.067 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.150 ± 0.052 | 0.654 ± 0.128 | 0.102 ± 0.096 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.129 ± 0.030 | 0.620 ± 0.096 | 0.098 ± 0.060 |
| 0.05 | 128 | Spectral signature | 0.120 ± 0.049 | 0.572 ± 0.075 | 0.122 ± 0.063 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.236 ± 0.037 | 0.843 ± 0.051 | 0.329 ± 0.080 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.184 ± 0.060 | 0.732 ± 0.135 | 0.192 ± 0.155 |
| 0.05 | 1024 | Spectral signature | 0.145 ± 0.058 | 0.571 ± 0.053 | 0.161 ± 0.063 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.266 ± 0.014 | 0.878 ± 0.026 | 0.388 ± 0.074 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.172 ± 0.098 | 0.681 ± 0.246 | 0.114 ± 0.083 |
| 0.05 | 8192 | Spectral signature | 0.139 ± 0.025 | 0.554 ± 0.038 | 0.153 ± 0.020 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.271 ± 0.027 | 0.883 ± 0.033 | 0.404 ± 0.132 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.222 ± 0.019 | 0.819 ± 0.032 | 0.180 ± 0.098 |
| 0.05 | None | Spectral signature | 0.139 ± 0.029 | 0.558 ± 0.042 | 0.153 ± 0.020 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.221 ± 0.039 | 0.697 ± 0.049 | 0.149 ± 0.115 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.197 ± 0.054 | 0.647 ± 0.128 | 0.147 ± 0.095 |
| 0.1 | 128 | Spectral signature | 0.154 ± 0.052 | 0.574 ± 0.018 | 0.124 ± 0.059 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.351 ± 0.036 | 0.876 ± 0.040 | 0.413 ± 0.157 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.290 ± 0.073 | 0.800 ± 0.106 | 0.284 ± 0.150 |
| 0.1 | 1024 | Spectral signature | 0.181 ± 0.030 | 0.572 ± 0.023 | 0.177 ± 0.044 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.351 ± 0.030 | 0.859 ± 0.024 | 0.289 ± 0.124 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.288 ± 0.114 | 0.778 ± 0.169 | 0.197 ± 0.110 |
| 0.1 | 8192 | Spectral signature | 0.175 ± 0.019 | 0.559 ± 0.020 | 0.180 ± 0.013 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.373 ± 0.030 | 0.886 ± 0.029 | 0.413 ± 0.159 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.331 ± 0.004 | 0.837 ± 0.002 | 0.180 ± 0.017 |
| 0.1 | None | Spectral signature | 0.162 ± 0.000 | 0.558 ± 0.000 | 0.177 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0249, CA drop=-0.0024 -> NOT VALID: fix the reproduction first

