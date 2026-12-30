# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9980 | 1.0000 | 1.0000 | 0.543 (0.500–0.592) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.308 | 0.591 | 0.086 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.274 | 0.542 | 0.058 |
| Spectral signature | 128 | 0.173 | 0.465 | 0.044 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.522 | 0.839 | 0.404 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.300 | 0.591 | 0.036 |
| Spectral signature | 1024 | 0.165 | 0.453 | 0.044 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.973 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.837 | 0.982 | 0.894 |
| Spectral signature | 8192 | 0.066 | 0.378 | 0.024 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.940 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.832 | 0.987 | 0.968 |
| Spectral signature | exact | 0.026 | 0.363 | 0.024 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.011 | 0.686 ± 0.199 | 0.080 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.029 ± 0.008 | 0.576 ± 0.149 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.486 ± 0.157 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.047 ± 0.012 | 0.731 ± 0.134 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.045 ± 0.021 | 0.715 ± 0.088 | 0.040 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.426 ± 0.088 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.067 ± 0.015 | 0.782 ± 0.058 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.053 ± 0.015 | 0.706 ± 0.039 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.390 ± 0.130 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.906 ± 0.128 | 0.997 ± 0.007 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.020 ± 0.038 | 0.640 ± 0.116 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.335 ± 0.099 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.132 ± 0.010 | 0.610 ± 0.018 | 0.062 ± 0.054 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.122 ± 0.013 | 0.572 ± 0.031 | 0.046 ± 0.052 |
| 0.05 | 128 | Spectral signature | 0.074 ± 0.034 | 0.479 ± 0.053 | 0.046 ± 0.062 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.190 ± 0.030 | 0.731 ± 0.063 | 0.154 ± 0.162 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.151 ± 0.047 | 0.641 ± 0.087 | 0.046 ± 0.062 |
| 0.05 | 1024 | Spectral signature | 0.012 ± 0.021 | 0.431 ± 0.044 | 0.008 ± 0.021 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.289 ± 0.046 | 0.818 ± 0.040 | 0.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.207 ± 0.064 | 0.777 ± 0.053 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.358 ± 0.055 | 0.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.921 ± 0.031 | 0.992 ± 0.021 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.327 ± 0.057 | 0.855 ± 0.045 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.000 ± 0.000 | 0.358 ± 0.048 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.222 ± 0.016 | 0.601 ± 0.029 | 0.102 ± 0.059 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.196 ± 0.031 | 0.546 ± 0.059 | 0.047 ± 0.047 |
| 0.1 | 128 | Spectral signature | 0.102 ± 0.038 | 0.481 ± 0.041 | 0.062 ± 0.038 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.296 ± 0.092 | 0.708 ± 0.115 | 0.138 ± 0.212 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.233 ± 0.059 | 0.614 ± 0.083 | 0.029 ± 0.034 |
| 0.1 | 1024 | Spectral signature | 0.058 ± 0.053 | 0.410 ± 0.060 | 0.018 ± 0.023 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.893 ± 0.093 | 0.996 ± 0.005 | 0.975 ± 0.044 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.640 ± 0.364 | 0.881 ± 0.166 | 0.524 ± 0.594 |
| 0.1 | 8192 | Spectral signature | 0.009 ± 0.010 | 0.385 ± 0.056 | 0.007 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.943 ± 0.056 | 0.999 ± 0.002 | 0.993 ± 0.020 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.886 ± 0.033 | 0.990 ± 0.015 | 0.967 ± 0.067 |
| 0.1 | None | Spectral signature | 0.006 ± 0.010 | 0.360 ± 0.030 | 0.007 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.308, 1024 shots: 0.522, 8192 shots: 0.973, None shots: 0.940 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

