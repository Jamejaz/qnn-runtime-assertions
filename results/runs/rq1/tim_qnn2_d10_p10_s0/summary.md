# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9990 | 1.0000 | 1.0000 | 0.327 (0.251–0.427) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.288 | 0.564 | 0.088 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.252 | 0.546 | 0.036 |
| Spectral signature | 128 | 0.149 | 0.459 | 0.030 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.386 | 0.703 | 0.096 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.327 | 0.635 | 0.028 |
| Spectral signature | 1024 | 0.195 | 0.508 | 0.056 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.783 | 0.969 | 0.836 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.726 | 0.924 | 0.746 |
| Spectral signature | 8192 | 0.190 | 0.513 | 0.024 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | exact | 0.840 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.731 | 0.805 | 0.758 |
| Spectral signature | exact | 0.290 | 0.554 | 0.024 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.008 | 0.714 ± 0.087 | 0.120 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.029 ± 0.013 | 0.548 ± 0.193 | 0.000 ± 0.000 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.443 ± 0.150 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.041 ± 0.011 | 0.650 ± 0.157 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.030 ± 0.007 | 0.566 ± 0.137 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.520 ± 0.195 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.065 ± 0.021 | 0.784 ± 0.075 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.028 ± 0.016 | 0.755 ± 0.040 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.440 ± 0.142 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.833 ± 0.094 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.029 ± 0.038 | 0.773 ± 0.023 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.502 ± 0.172 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.128 ± 0.013 | 0.589 ± 0.060 | 0.069 ± 0.071 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.116 ± 0.017 | 0.535 ± 0.056 | 0.031 ± 0.040 |
| 0.05 | 128 | Spectral signature | 0.049 ± 0.058 | 0.503 ± 0.039 | 0.023 ± 0.043 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.158 ± 0.020 | 0.673 ± 0.040 | 0.108 ± 0.104 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.119 ± 0.041 | 0.604 ± 0.056 | 0.046 ± 0.040 |
| 0.05 | 1024 | Spectral signature | 0.031 ± 0.038 | 0.493 ± 0.097 | 0.015 ± 0.026 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.273 ± 0.011 | 0.824 ± 0.024 | 0.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.169 ± 0.057 | 0.734 ± 0.044 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.006 ± 0.017 | 0.466 ± 0.115 | 0.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.919 ± 0.064 | 0.998 ± 0.004 | 0.985 ± 0.026 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.332 ± 0.093 | 0.867 ± 0.019 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.000 ± 0.000 | 0.509 ± 0.094 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.200 ± 0.026 | 0.569 ± 0.046 | 0.069 ± 0.067 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.191 ± 0.037 | 0.535 ± 0.051 | 0.036 ± 0.045 |
| 0.1 | 128 | Spectral signature | 0.085 ± 0.020 | 0.461 ± 0.050 | 0.036 ± 0.023 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.287 ± 0.047 | 0.700 ± 0.061 | 0.178 ± 0.068 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.240 ± 0.042 | 0.626 ± 0.084 | 0.036 ± 0.053 |
| 0.1 | 1024 | Spectral signature | 0.055 ± 0.056 | 0.476 ± 0.048 | 0.022 ± 0.029 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.622 ± 0.208 | 0.876 ± 0.139 | 0.571 ± 0.405 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.570 ± 0.375 | 0.856 ± 0.161 | 0.502 ± 0.559 |
| 0.1 | 8192 | Spectral signature | 0.085 ± 0.035 | 0.512 ± 0.018 | 0.007 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.856 ± 0.034 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.832 ± 0.041 | 0.913 ± 0.108 | 0.833 ± 0.074 |
| 0.1 | None | Spectral signature | 0.161 ± 0.026 | 0.536 ± 0.040 | 0.007 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0020 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.288, 1024 shots: 0.386, 8192 shots: 0.783, None shots: 0.840 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

