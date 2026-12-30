# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9860 | 0.9981 | 0.9972 | 0.130 (0.057–0.201) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.495 | 0.692 | 0.195 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.414 | 0.617 | 0.119 |
| Spectral signature | 128 | 0.309 | 0.451 | 0.031 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.702 | 0.879 | 0.471 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.669 | 0.860 | 0.435 |
| Spectral signature | 1024 | 0.227 | 0.357 | 0.008 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.755 | 0.912 | 0.571 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.725 | 0.902 | 0.554 |
| Spectral signature | 8192 | 0.194 | 0.323 | 0.005 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.774 | 0.926 | 0.632 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.730 | 0.906 | 0.557 |
| Spectral signature | exact | 0.186 | 0.314 | 0.005 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.008 | 0.727 ± 0.094 | 0.180 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.040 ± 0.011 | 0.691 ± 0.121 | 0.140 ± 0.188 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.456 ± 0.138 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.007 | 0.761 ± 0.056 | 0.160 ± 0.167 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.014 | 0.644 ± 0.116 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.395 ± 0.126 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.057 ± 0.003 | 0.791 ± 0.065 | 0.200 ± 0.088 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.018 | 0.645 ± 0.150 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.337 ± 0.086 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.058 ± 0.012 | 0.813 ± 0.051 | 0.240 ± 0.142 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.039 ± 0.016 | 0.658 ± 0.116 | 0.100 ± 0.088 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.336 ± 0.092 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.163 ± 0.026 | 0.712 ± 0.024 | 0.196 ± 0.073 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.134 ± 0.044 | 0.617 ± 0.103 | 0.102 ± 0.078 |
| 0.05 | 128 | Spectral signature | 0.022 ± 0.026 | 0.458 ± 0.078 | 0.016 ± 0.032 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.191 ± 0.048 | 0.736 ± 0.103 | 0.161 ± 0.152 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.168 ± 0.069 | 0.682 ± 0.164 | 0.149 ± 0.201 |
| 0.05 | 1024 | Spectral signature | 0.013 ± 0.016 | 0.375 ± 0.023 | 0.004 ± 0.011 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.252 ± 0.030 | 0.843 ± 0.032 | 0.380 ± 0.108 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.253 ± 0.017 | 0.838 ± 0.031 | 0.380 ± 0.070 |
| 0.05 | 8192 | Spectral signature | 0.013 ± 0.025 | 0.361 ± 0.061 | 0.004 ± 0.011 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.279 ± 0.049 | 0.872 ± 0.047 | 0.412 ± 0.185 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.266 ± 0.030 | 0.842 ± 0.019 | 0.424 ± 0.098 |
| 0.05 | None | Spectral signature | 0.013 ± 0.025 | 0.347 ± 0.056 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.265 ± 0.024 | 0.665 ± 0.035 | 0.117 ± 0.075 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.247 ± 0.045 | 0.650 ± 0.063 | 0.139 ± 0.086 |
| 0.1 | 128 | Spectral signature | 0.083 ± 0.020 | 0.460 ± 0.030 | 0.017 ± 0.017 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.405 ± 0.030 | 0.840 ± 0.036 | 0.333 ± 0.132 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.425 ± 0.034 | 0.834 ± 0.022 | 0.409 ± 0.132 |
| 0.1 | 1024 | Spectral signature | 0.044 ± 0.015 | 0.369 ± 0.023 | 0.015 ± 0.010 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.493 ± 0.032 | 0.896 ± 0.024 | 0.526 ± 0.063 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.473 ± 0.058 | 0.877 ± 0.029 | 0.524 ± 0.099 |
| 0.1 | 8192 | Spectral signature | 0.034 ± 0.015 | 0.350 ± 0.019 | 0.006 ± 0.006 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.515 ± 0.021 | 0.910 ± 0.012 | 0.524 ± 0.039 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.502 ± 0.039 | 0.876 ± 0.034 | 0.572 ± 0.061 |
| 0.1 | None | Spectral signature | 0.036 ± 0.020 | 0.342 ± 0.023 | 0.006 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9981, CA drop=+0.0005 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.495, 1024 shots: 0.702, 8192 shots: 0.755, None shots: 0.774 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

