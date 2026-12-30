# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9863 | 0.9791 | 0.9849 | 0.0891 | 0.900 (0.882–0.918) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.537 | 0.711 | 0.156 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 128 | 0.489 | 0.691 | 0.174 |
| Spectral signature | 128 | 0.375 | 0.523 | 0.075 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.692 | 0.872 | 0.378 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.333 | 0.516 | 0.111 |
| Spectral signature | 1024 | 0.397 | 0.560 | 0.140 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.717 | 0.809 | 0.626 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.706 | 0.782 | 0.617 |
| Spectral signature | 8192 | 0.399 | 0.569 | 0.175 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.799 | 0.929 | 0.726 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.717 | 0.784 | 0.630 |
| Spectral signature | exact | 0.399 | 0.572 | 0.179 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.008 | 0.701 ± 0.069 | 0.150 ± 0.088 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.042 ± 0.014 | 0.716 ± 0.131 | 0.200 ± 0.000 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.482 ± 0.126 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.015 | 0.777 ± 0.066 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.049 ± 0.013 | 0.709 ± 0.095 | 0.040 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.048 ± 0.089 | 0.529 ± 0.102 | 0.140 ± 0.142 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.048 ± 0.014 | 0.737 ± 0.086 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.012 | 0.715 ± 0.104 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.064 ± 0.044 | 0.525 ± 0.122 | 0.180 ± 0.136 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.055 ± 0.016 | 0.768 ± 0.108 | 0.140 ± 0.142 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.048 ± 0.017 | 0.741 ± 0.124 | 0.080 ± 0.162 |
| 0.01 | None | Spectral signature | 0.048 ± 0.054 | 0.539 ± 0.120 | 0.160 ± 0.142 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.166 ± 0.040 | 0.683 ± 0.105 | 0.114 ± 0.081 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.157 ± 0.033 | 0.668 ± 0.083 | 0.098 ± 0.052 |
| 0.05 | 128 | Spectral signature | 0.117 ± 0.078 | 0.529 ± 0.066 | 0.098 ± 0.073 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.230 ± 0.020 | 0.804 ± 0.027 | 0.180 ± 0.081 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.173 ± 0.044 | 0.708 ± 0.056 | 0.090 ± 0.066 |
| 0.05 | 1024 | Spectral signature | 0.148 ± 0.070 | 0.569 ± 0.087 | 0.165 ± 0.089 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.225 ± 0.063 | 0.801 ± 0.103 | 0.125 ± 0.107 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.157 ± 0.033 | 0.691 ± 0.072 | 0.051 ± 0.056 |
| 0.05 | 8192 | Spectral signature | 0.154 ± 0.064 | 0.562 ± 0.047 | 0.145 ± 0.070 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.207 ± 0.062 | 0.749 ± 0.073 | 0.133 ± 0.083 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.177 ± 0.026 | 0.720 ± 0.036 | 0.110 ± 0.095 |
| 0.05 | None | Spectral signature | 0.167 ± 0.070 | 0.562 ± 0.041 | 0.169 ± 0.089 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.274 ± 0.023 | 0.688 ± 0.022 | 0.146 ± 0.054 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.264 ± 0.020 | 0.687 ± 0.043 | 0.118 ± 0.050 |
| 0.1 | 128 | Spectral signature | 0.177 ± 0.050 | 0.557 ± 0.070 | 0.090 ± 0.051 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.356 ± 0.075 | 0.793 ± 0.062 | 0.221 ± 0.092 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.266 ± 0.065 | 0.693 ± 0.085 | 0.121 ± 0.053 |
| 0.1 | 1024 | Spectral signature | 0.208 ± 0.039 | 0.577 ± 0.045 | 0.144 ± 0.055 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.443 ± 0.081 | 0.858 ± 0.046 | 0.323 ± 0.228 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.291 ± 0.082 | 0.721 ± 0.087 | 0.082 ± 0.083 |
| 0.1 | 8192 | Spectral signature | 0.241 ± 0.052 | 0.593 ± 0.033 | 0.172 ± 0.065 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.449 ± 0.052 | 0.868 ± 0.033 | 0.351 ± 0.202 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.297 ± 0.081 | 0.726 ± 0.096 | 0.071 ± 0.048 |
| 0.1 | None | Spectral signature | 0.237 ± 0.059 | 0.590 ± 0.035 | 0.172 ± 0.077 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9849, CA drop=+0.0072 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.537, 1024 shots: 0.692, 8192 shots: 0.717, None shots: 0.799 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

