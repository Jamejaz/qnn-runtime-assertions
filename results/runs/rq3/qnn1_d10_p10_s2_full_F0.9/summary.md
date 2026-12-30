# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9820 | 0.9890 | 0.4913 | 0.900 (0.884–0.915) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.510 | 0.677 | 0.126 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.446 | 0.619 | 0.130 |
| Spectral signature | 128 | 0.385 | 0.547 | 0.102 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.542 | 0.694 | 0.237 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.488 | 0.676 | 0.198 |
| Spectral signature | 1024 | 0.437 | 0.606 | 0.171 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.564 | 0.706 | 0.234 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.504 | 0.685 | 0.210 |
| Spectral signature | 8192 | 0.458 | 0.645 | 0.206 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | exact | 0.570 | 0.710 | 0.239 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | exact | 0.509 | 0.693 | 0.212 |
| Spectral signature | exact | 0.462 | 0.650 | 0.224 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.006 | 0.666 ± 0.029 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.008 | 0.606 ± 0.061 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.621 ± 0.096 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.044 ± 0.009 | 0.723 ± 0.063 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.039 ± 0.009 | 0.675 ± 0.067 | 0.060 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.064 ± 0.083 | 0.580 ± 0.230 | 0.180 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.042 ± 0.007 | 0.728 ± 0.058 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.042 ± 0.008 | 0.693 ± 0.061 | 0.080 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.112 ± 0.113 | 0.663 ± 0.052 | 0.260 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.047 ± 0.009 | 0.733 ± 0.096 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.045 ± 0.007 | 0.693 ± 0.075 | 0.060 ± 0.068 |
| 0.01 | None | Spectral signature | 0.096 ± 0.083 | 0.613 ± 0.057 | 0.180 ± 0.104 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.149 ± 0.031 | 0.648 ± 0.047 | 0.118 ± 0.071 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.033 | 0.636 ± 0.068 | 0.114 ± 0.032 |
| 0.05 | 128 | Spectral signature | 0.085 ± 0.061 | 0.550 ± 0.064 | 0.075 ± 0.065 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.153 ± 0.015 | 0.676 ± 0.010 | 0.078 ± 0.038 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.149 ± 0.013 | 0.676 ± 0.029 | 0.035 ± 0.032 |
| 0.05 | 1024 | Spectral signature | 0.173 ± 0.039 | 0.633 ± 0.081 | 0.200 ± 0.053 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.157 ± 0.015 | 0.667 ± 0.059 | 0.027 ± 0.037 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.165 ± 0.002 | 0.699 ± 0.024 | 0.059 ± 0.034 |
| 0.05 | 8192 | Spectral signature | 0.208 ± 0.042 | 0.634 ± 0.023 | 0.235 ± 0.071 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.165 ± 0.010 | 0.713 ± 0.029 | 0.094 ± 0.090 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.171 ± 0.013 | 0.703 ± 0.014 | 0.024 ± 0.027 |
| 0.05 | None | Spectral signature | 0.198 ± 0.067 | 0.640 ± 0.043 | 0.212 ± 0.093 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.234 ± 0.017 | 0.640 ± 0.011 | 0.098 ± 0.017 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.223 ± 0.020 | 0.602 ± 0.037 | 0.104 ± 0.068 |
| 0.1 | 128 | Spectral signature | 0.164 ± 0.026 | 0.544 ± 0.047 | 0.078 ± 0.031 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.286 ± 0.012 | 0.707 ± 0.038 | 0.091 ± 0.078 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.266 ± 0.021 | 0.681 ± 0.031 | 0.056 ± 0.035 |
| 0.1 | 1024 | Spectral signature | 0.267 ± 0.038 | 0.652 ± 0.036 | 0.213 ± 0.052 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.289 ± 0.041 | 0.713 ± 0.083 | 0.104 ± 0.128 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.286 ± 0.026 | 0.705 ± 0.013 | 0.054 ± 0.025 |
| 0.1 | 8192 | Spectral signature | 0.295 ± 0.043 | 0.668 ± 0.027 | 0.270 ± 0.036 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.293 ± 0.018 | 0.695 ± 0.052 | 0.059 ± 0.042 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.289 ± 0.019 | 0.694 ± 0.042 | 0.046 ± 0.053 |
| 0.1 | None | Spectral signature | 0.307 ± 0.023 | 0.683 ± 0.025 | 0.265 ± 0.045 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9890, CA drop=+0.0046 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.510, 1024 shots: 0.542, 8192 shots: 0.564, None shots: 0.570 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

