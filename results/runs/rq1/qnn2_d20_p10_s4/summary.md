# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-20, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9897 | 0.9882 | 0.9991 | 0.9962 | 0.078 (0.029–0.145) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.544 | 0.722 | 0.179 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.538 | 0.719 | 0.175 |
| Spectral signature | 128 | 0.389 | 0.548 | 0.084 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.696 | 0.872 | 0.489 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.654 | 0.844 | 0.362 |
| Spectral signature | 1024 | 0.465 | 0.636 | 0.193 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.729 | 0.885 | 0.590 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.706 | 0.880 | 0.439 |
| Spectral signature | 8192 | 0.488 | 0.665 | 0.234 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.741 | 0.894 | 0.617 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.714 | 0.872 | 0.541 |
| Spectral signature | exact | 0.492 | 0.670 | 0.239 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.005 | 0.641 ± 0.075 | 0.040 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.006 | 0.629 ± 0.056 | 0.100 ± 0.124 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.513 ± 0.101 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.008 | 0.730 ± 0.102 | 0.140 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.050 ± 0.008 | 0.776 ± 0.091 | 0.200 ± 0.176 |
| 0.01 | 1024 | Spectral signature | 0.048 ± 0.054 | 0.705 ± 0.100 | 0.180 ± 0.162 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.049 ± 0.017 | 0.753 ± 0.091 | 0.120 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.052 ± 0.013 | 0.770 ± 0.087 | 0.160 ± 0.142 |
| 0.01 | 8192 | Spectral signature | 0.064 ± 0.044 | 0.689 ± 0.098 | 0.200 ± 0.196 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.052 ± 0.009 | 0.758 ± 0.072 | 0.100 ± 0.088 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.054 ± 0.011 | 0.766 ± 0.064 | 0.080 ± 0.104 |
| 0.01 | None | Spectral signature | 0.064 ± 0.044 | 0.731 ± 0.082 | 0.220 ± 0.204 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.138 ± 0.017 | 0.631 ± 0.032 | 0.086 ± 0.033 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.134 ± 0.035 | 0.611 ± 0.069 | 0.071 ± 0.041 |
| 0.05 | 128 | Spectral signature | 0.085 ± 0.038 | 0.550 ± 0.052 | 0.078 ± 0.069 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.185 ± 0.034 | 0.768 ± 0.052 | 0.192 ± 0.096 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.187 ± 0.023 | 0.773 ± 0.042 | 0.122 ± 0.027 |
| 0.05 | 1024 | Spectral signature | 0.176 ± 0.097 | 0.667 ± 0.080 | 0.180 ± 0.122 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.210 ± 0.022 | 0.788 ± 0.056 | 0.235 ± 0.118 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.222 ± 0.027 | 0.802 ± 0.050 | 0.216 ± 0.057 |
| 0.05 | 8192 | Spectral signature | 0.202 ± 0.056 | 0.701 ± 0.064 | 0.196 ± 0.079 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.211 ± 0.055 | 0.782 ± 0.086 | 0.208 ± 0.085 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.215 ± 0.031 | 0.804 ± 0.042 | 0.208 ± 0.085 |
| 0.05 | None | Spectral signature | 0.202 ± 0.040 | 0.714 ± 0.056 | 0.200 ± 0.099 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.243 ± 0.024 | 0.637 ± 0.031 | 0.105 ± 0.056 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.252 ± 0.067 | 0.650 ± 0.089 | 0.117 ± 0.085 |
| 0.1 | 128 | Spectral signature | 0.171 ± 0.054 | 0.546 ± 0.048 | 0.075 ± 0.067 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.355 ± 0.038 | 0.791 ± 0.044 | 0.239 ± 0.045 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.352 ± 0.061 | 0.790 ± 0.047 | 0.215 ± 0.091 |
| 0.1 | 1024 | Spectral signature | 0.295 ± 0.084 | 0.688 ± 0.050 | 0.213 ± 0.093 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.405 ± 0.057 | 0.816 ± 0.056 | 0.433 ± 0.115 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.416 ± 0.058 | 0.845 ± 0.027 | 0.371 ± 0.154 |
| 0.1 | 8192 | Spectral signature | 0.355 ± 0.031 | 0.758 ± 0.062 | 0.281 ± 0.076 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.400 ± 0.062 | 0.813 ± 0.058 | 0.402 ± 0.092 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.424 ± 0.070 | 0.849 ± 0.041 | 0.372 ± 0.162 |
| 0.1 | None | Spectral signature | 0.344 ± 0.039 | 0.767 ± 0.054 | 0.290 ± 0.069 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=+0.0014 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.544, 1024 shots: 0.696, 8192 shots: 0.729, None shots: 0.741 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

