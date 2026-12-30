# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 5%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9851 | 0.9969 | 0.9972 | 0.107 (0.030–0.178) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.514 | 0.823 | 0.345 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.515 | 0.826 | 0.359 |
| Spectral signature | 128 | 0.364 | 0.655 | 0.212 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.790 | 0.972 | 0.842 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.757 | 0.961 | 0.800 |
| Spectral signature | 1024 | 0.563 | 0.845 | 0.439 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.915 | 0.992 | 0.956 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.867 | 0.982 | 0.907 |
| Spectral signature | 8192 | 0.631 | 0.894 | 0.574 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.925 | 0.993 | 0.964 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.876 | 0.984 | 0.914 |
| Spectral signature | exact | 0.632 | 0.900 | 0.594 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.014 | 0.726 ± 0.126 | 0.200 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.021 | 0.658 ± 0.252 | 0.140 ± 0.142 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.571 ± 0.085 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.047 ± 0.016 | 0.769 ± 0.147 | 0.160 ± 0.379 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.057 ± 0.011 | 0.816 ± 0.072 | 0.220 ± 0.204 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.519 ± 0.230 | 0.160 ± 0.272 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.061 ± 0.005 | 0.821 ± 0.033 | 0.180 ± 0.136 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.057 ± 0.010 | 0.817 ± 0.026 | 0.100 ± 0.124 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.089 | 0.617 ± 0.159 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.068 ± 0.008 | 0.846 ± 0.027 | 0.260 ± 0.167 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.056 ± 0.012 | 0.815 ± 0.045 | 0.160 ± 0.208 |
| 0.01 | None | Spectral signature | 0.032 ± 0.089 | 0.619 ± 0.159 | 0.100 ± 0.124 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.190 ± 0.033 | 0.774 ± 0.064 | 0.208 ± 0.124 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.201 ± 0.034 | 0.808 ± 0.009 | 0.243 ± 0.068 |
| 0.05 | 128 | Spectral signature | 0.094 ± 0.076 | 0.547 ± 0.072 | 0.098 ± 0.084 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.278 ± 0.030 | 0.918 ± 0.021 | 0.588 ± 0.086 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.290 ± 0.023 | 0.925 ± 0.026 | 0.620 ± 0.115 |
| 0.05 | 1024 | Spectral signature | 0.157 ± 0.057 | 0.668 ± 0.088 | 0.145 ± 0.066 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.284 ± 0.019 | 0.920 ± 0.021 | 0.557 ± 0.120 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.286 ± 0.012 | 0.923 ± 0.018 | 0.533 ± 0.148 |
| 0.05 | 8192 | Spectral signature | 0.180 ± 0.047 | 0.736 ± 0.077 | 0.184 ± 0.050 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.283 ± 0.023 | 0.876 ± 0.058 | 0.353 ± 0.262 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.302 ± 0.006 | 0.914 ± 0.007 | 0.463 ± 0.050 |
| 0.05 | None | Spectral signature | 0.189 ± 0.041 | 0.751 ± 0.078 | 0.180 ± 0.061 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.322 ± 0.043 | 0.774 ± 0.047 | 0.222 ± 0.123 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.347 ± 0.026 | 0.812 ± 0.017 | 0.317 ± 0.047 |
| 0.1 | 128 | Spectral signature | 0.274 ± 0.094 | 0.640 ± 0.070 | 0.193 ± 0.077 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.594 ± 0.050 | 0.951 ± 0.015 | 0.796 ± 0.060 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.604 ± 0.063 | 0.959 ± 0.011 | 0.802 ± 0.094 |
| 0.1 | 1024 | Spectral signature | 0.425 ± 0.048 | 0.816 ± 0.027 | 0.409 ± 0.088 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.813 ± 0.095 | 0.986 ± 0.014 | 0.933 ± 0.076 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.824 ± 0.059 | 0.986 ± 0.003 | 0.922 ± 0.035 |
| 0.1 | 8192 | Spectral signature | 0.486 ± 0.039 | 0.867 ± 0.013 | 0.435 ± 0.073 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.857 ± 0.037 | 0.989 ± 0.012 | 0.954 ± 0.056 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.879 ± 0.022 | 0.990 ± 0.003 | 0.950 ± 0.025 |
| 0.1 | None | Spectral signature | 0.481 ± 0.036 | 0.874 ± 0.014 | 0.446 ± 0.076 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9969, CA drop=-0.0017 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.515, 1024 shots: 0.790, 8192 shots: 0.915, None shots: 0.925 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

