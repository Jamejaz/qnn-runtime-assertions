# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9817 | 0.9991 | 0.9987 | 0.126 (0.067–0.178) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.527 | 0.724 | 0.235 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.527 | 0.729 | 0.185 |
| Spectral signature | 128 | 0.313 | 0.445 | 0.017 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.710 | 0.880 | 0.585 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.629 | 0.835 | 0.431 |
| Spectral signature | 1024 | 0.277 | 0.404 | 0.008 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.779 | 0.940 | 0.752 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.641 | 0.858 | 0.435 |
| Spectral signature | 8192 | 0.276 | 0.404 | 0.002 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | exact | 0.795 | 0.948 | 0.785 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.642 | 0.858 | 0.430 |
| Spectral signature | exact | 0.279 | 0.405 | 0.002 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.011 | 0.629 ± 0.139 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.013 | 0.620 ± 0.121 | 0.100 ± 0.124 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.417 ± 0.060 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.044 ± 0.008 | 0.754 ± 0.074 | 0.160 ± 0.167 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.049 ± 0.016 | 0.767 ± 0.073 | 0.080 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.408 ± 0.131 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.056 ± 0.007 | 0.781 ± 0.072 | 0.160 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.051 ± 0.020 | 0.762 ± 0.081 | 0.160 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.403 ± 0.157 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.054 ± 0.005 | 0.766 ± 0.059 | 0.180 ± 0.162 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.051 ± 0.016 | 0.750 ± 0.095 | 0.140 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.388 ± 0.151 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.141 ± 0.019 | 0.664 ± 0.027 | 0.114 ± 0.032 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.109 ± 0.036 | 0.546 ± 0.141 | 0.027 ± 0.028 |
| 0.05 | 128 | Spectral signature | 0.022 ± 0.022 | 0.451 ± 0.061 | 0.008 ± 0.013 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.236 ± 0.025 | 0.808 ± 0.038 | 0.243 ± 0.050 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.212 ± 0.022 | 0.778 ± 0.033 | 0.169 ± 0.098 |
| 0.05 | 1024 | Spectral signature | 0.022 ± 0.022 | 0.395 ± 0.041 | 0.016 ± 0.027 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.243 ± 0.027 | 0.831 ± 0.027 | 0.239 ± 0.166 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.235 ± 0.016 | 0.808 ± 0.025 | 0.169 ± 0.066 |
| 0.05 | 8192 | Spectral signature | 0.022 ± 0.017 | 0.395 ± 0.045 | 0.016 ± 0.020 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.247 ± 0.016 | 0.829 ± 0.026 | 0.204 ± 0.153 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.232 ± 0.011 | 0.805 ± 0.016 | 0.145 ± 0.124 |
| 0.05 | None | Spectral signature | 0.019 ± 0.032 | 0.400 ± 0.044 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.251 ± 0.026 | 0.670 ± 0.041 | 0.145 ± 0.071 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.198 ± 0.078 | 0.554 ± 0.115 | 0.068 ± 0.045 |
| 0.1 | 128 | Spectral signature | 0.075 ± 0.013 | 0.431 ± 0.032 | 0.020 ± 0.010 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.397 ± 0.046 | 0.827 ± 0.053 | 0.341 ± 0.117 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.366 ± 0.024 | 0.800 ± 0.029 | 0.226 ± 0.049 |
| 0.1 | 1024 | Spectral signature | 0.048 ± 0.027 | 0.405 ± 0.044 | 0.015 ± 0.017 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.453 ± 0.022 | 0.872 ± 0.022 | 0.389 ± 0.035 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.406 ± 0.023 | 0.833 ± 0.020 | 0.262 ± 0.051 |
| 0.1 | 8192 | Spectral signature | 0.050 ± 0.021 | 0.417 ± 0.031 | 0.011 ± 0.010 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.431 ± 0.011 | 0.855 ± 0.005 | 0.371 ± 0.044 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.409 ± 0.030 | 0.836 ± 0.022 | 0.257 ± 0.048 |
| 0.1 | None | Spectral signature | 0.051 ± 0.017 | 0.411 ± 0.029 | 0.006 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=+0.0024 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.527, 1024 shots: 0.710, 8192 shots: 0.779, None shots: 0.795 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

