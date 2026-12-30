# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-20, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9904 | 0.9873 | 0.9987 | 0.9975 | 0.106 (0.068–0.155) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 128 | 0.501 | 0.673 | 0.137 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.477 | 0.643 | 0.103 |
| Spectral signature | 128 | 0.356 | 0.501 | 0.059 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.621 | 0.814 | 0.462 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.578 | 0.788 | 0.417 |
| Spectral signature | 1024 | 0.356 | 0.503 | 0.057 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.649 | 0.868 | 0.611 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.632 | 0.848 | 0.554 |
| Spectral signature | 8192 | 0.357 | 0.508 | 0.070 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.661 | 0.880 | 0.629 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | exact | 0.626 | 0.837 | 0.537 |
| Spectral signature | exact | 0.337 | 0.481 | 0.055 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.032 ± 0.009 | 0.650 ± 0.077 | 0.020 ± 0.056 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.006 | 0.567 ± 0.070 | 0.080 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.396 ± 0.134 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.043 ± 0.013 | 0.694 ± 0.138 | 0.140 ± 0.142 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.023 ± 0.004 | 0.526 ± 0.053 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.343 ± 0.115 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.039 ± 0.020 | 0.677 ± 0.134 | 0.160 ± 0.188 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.024 ± 0.008 | 0.580 ± 0.047 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.327 ± 0.074 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.042 ± 0.024 | 0.684 ± 0.184 | 0.120 ± 0.162 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.025 ± 0.006 | 0.559 ± 0.094 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.321 ± 0.067 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.126 ± 0.009 | 0.607 ± 0.045 | 0.090 ± 0.059 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.109 ± 0.022 | 0.539 ± 0.080 | 0.078 ± 0.062 |
| 0.05 | 128 | Spectral signature | 0.050 ± 0.035 | 0.479 ± 0.039 | 0.035 ± 0.040 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.175 ± 0.042 | 0.717 ± 0.112 | 0.196 ± 0.105 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.126 ± 0.074 | 0.602 ± 0.152 | 0.090 ± 0.149 |
| 0.05 | 1024 | Spectral signature | 0.022 ± 0.017 | 0.402 ± 0.069 | 0.020 ± 0.017 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.169 ± 0.044 | 0.722 ± 0.066 | 0.133 ± 0.090 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.110 ± 0.024 | 0.579 ± 0.051 | 0.027 ± 0.037 |
| 0.05 | 8192 | Spectral signature | 0.016 ± 0.020 | 0.338 ± 0.065 | 0.020 ± 0.024 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.186 ± 0.031 | 0.763 ± 0.036 | 0.180 ± 0.063 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.124 ± 0.019 | 0.588 ± 0.043 | 0.051 ± 0.047 |
| 0.05 | None | Spectral signature | 0.019 ± 0.021 | 0.327 ± 0.072 | 0.016 ± 0.020 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.225 ± 0.026 | 0.608 ± 0.040 | 0.094 ± 0.021 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.194 ± 0.045 | 0.557 ± 0.096 | 0.065 ± 0.058 |
| 0.1 | 128 | Spectral signature | 0.123 ± 0.045 | 0.495 ± 0.040 | 0.043 ± 0.030 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.358 ± 0.066 | 0.793 ± 0.071 | 0.313 ± 0.155 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.344 ± 0.120 | 0.748 ± 0.164 | 0.281 ± 0.225 |
| 0.1 | 1024 | Spectral signature | 0.044 ± 0.033 | 0.388 ± 0.035 | 0.007 ± 0.015 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.379 ± 0.076 | 0.815 ± 0.072 | 0.374 ± 0.205 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.415 ± 0.188 | 0.777 ± 0.158 | 0.372 ± 0.252 |
| 0.1 | 8192 | Spectral signature | 0.018 ± 0.010 | 0.338 ± 0.019 | 0.009 ± 0.011 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.430 ± 0.108 | 0.824 ± 0.064 | 0.422 ± 0.203 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.410 ± 0.188 | 0.782 ± 0.142 | 0.374 ± 0.249 |
| 0.1 | None | Spectral signature | 0.025 ± 0.010 | 0.327 ± 0.010 | 0.007 ± 0.005 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0031 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.501, 1024 shots: 0.621, 8192 shots: 0.649, None shots: 0.661 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

