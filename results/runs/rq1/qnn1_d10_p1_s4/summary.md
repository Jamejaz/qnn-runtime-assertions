# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 1%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9836 | 0.9635 | 0.9987 | 0.101 (0.048–0.150) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 128 | 0.154 | 0.752 | 0.262 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.112 | 0.653 | 0.097 |
| Spectral signature | 128 | 0.052 | 0.513 | 0.048 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.224 | 0.873 | 0.335 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.221 | 0.866 | 0.339 |
| Spectral signature | 1024 | 0.026 | 0.443 | 0.024 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.252 | 0.902 | 0.347 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.260 | 0.900 | 0.371 |
| Spectral signature | 8192 | 0.016 | 0.433 | 0.016 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.262 | 0.910 | 0.379 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.269 | 0.906 | 0.371 |
| Spectral signature | exact | 0.010 | 0.424 | 0.012 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.008 | 0.700 ± 0.068 | 0.180 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.011 | 0.637 ± 0.075 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.423 ± 0.027 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.063 ± 0.011 | 0.838 ± 0.055 | 0.280 ± 0.184 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.055 ± 0.010 | 0.805 ± 0.049 | 0.240 ± 0.142 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.438 ± 0.123 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.075 ± 0.006 | 0.891 ± 0.030 | 0.240 ± 0.257 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.075 ± 0.011 | 0.880 ± 0.046 | 0.260 ± 0.257 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.483 ± 0.093 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.078 ± 0.007 | 0.904 ± 0.022 | 0.280 ± 0.239 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.074 ± 0.007 | 0.883 ± 0.035 | 0.360 ± 0.142 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.488 ± 0.075 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.152 ± 0.023 | 0.692 ± 0.028 | 0.110 ± 0.013 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.117 ± 0.017 | 0.568 ± 0.049 | 0.067 ± 0.047 |
| 0.05 | 128 | Spectral signature | 0.041 ± 0.041 | 0.474 ± 0.051 | 0.031 ± 0.028 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.258 ± 0.012 | 0.848 ± 0.033 | 0.282 ± 0.037 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.259 ± 0.019 | 0.835 ± 0.024 | 0.259 ± 0.096 |
| 0.05 | 1024 | Spectral signature | 0.038 ± 0.030 | 0.453 ± 0.027 | 0.039 ± 0.030 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.313 ± 0.041 | 0.905 ± 0.017 | 0.373 ± 0.077 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.311 ± 0.038 | 0.894 ± 0.025 | 0.384 ± 0.089 |
| 0.05 | 8192 | Spectral signature | 0.013 ± 0.025 | 0.460 ± 0.062 | 0.016 ± 0.032 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.325 ± 0.019 | 0.913 ± 0.012 | 0.384 ± 0.080 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.320 ± 0.021 | 0.902 ± 0.017 | 0.376 ± 0.090 |
| 0.05 | None | Spectral signature | 0.006 ± 0.017 | 0.460 ± 0.056 | 0.008 ± 0.022 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.252 ± 0.037 | 0.674 ± 0.070 | 0.152 ± 0.062 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.237 ± 0.047 | 0.639 ± 0.076 | 0.113 ± 0.050 |
| 0.1 | 128 | Spectral signature | 0.117 ± 0.028 | 0.479 ± 0.035 | 0.044 ± 0.024 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.469 ± 0.020 | 0.885 ± 0.013 | 0.413 ± 0.073 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.480 ± 0.033 | 0.884 ± 0.017 | 0.433 ± 0.054 |
| 0.1 | 1024 | Spectral signature | 0.067 ± 0.009 | 0.442 ± 0.015 | 0.019 ± 0.008 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.563 ± 0.041 | 0.930 ± 0.007 | 0.544 ± 0.092 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.568 ± 0.038 | 0.928 ± 0.009 | 0.531 ± 0.079 |
| 0.1 | 8192 | Spectral signature | 0.044 ± 0.016 | 0.448 ± 0.031 | 0.007 ± 0.013 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.560 ± 0.018 | 0.934 ± 0.005 | 0.550 ± 0.065 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.565 ± 0.021 | 0.930 ± 0.010 | 0.528 ± 0.060 |
| 0.1 | None | Spectral signature | 0.043 ± 0.012 | 0.453 ± 0.019 | 0.007 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9635, CA drop=+0.0022 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.154, 1024 shots: 0.224, 8192 shots: 0.260, None shots: 0.269 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

