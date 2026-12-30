# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9836 | 0.9991 | 0.9984 | 0.083 (0.037–0.130) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.513 | 0.689 | 0.134 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.230 | 0.332 | 0.008 |
| Spectral signature | 128 | 0.349 | 0.498 | 0.046 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.594 | 0.775 | 0.200 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.131 | 0.265 | 0.003 |
| Spectral signature | 1024 | 0.349 | 0.494 | 0.048 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.648 | 0.830 | 0.249 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.092 | 0.262 | 0.004 |
| Spectral signature | 8192 | 0.346 | 0.497 | 0.042 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.652 | 0.834 | 0.281 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.085 | 0.257 | 0.003 |
| Spectral signature | exact | 0.347 | 0.498 | 0.037 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.008 | 0.657 ± 0.126 | 0.060 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.009 | 0.687 ± 0.053 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.501 ± 0.059 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.052 ± 0.009 | 0.780 ± 0.088 | 0.160 ± 0.312 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.047 ± 0.012 | 0.735 ± 0.128 | 0.100 ± 0.088 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.514 ± 0.114 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.053 ± 0.020 | 0.756 ± 0.149 | 0.100 ± 0.215 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.049 ± 0.014 | 0.769 ± 0.074 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.545 ± 0.099 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.057 ± 0.009 | 0.761 ± 0.150 | 0.120 ± 0.162 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.026 ± 0.025 | 0.565 ± 0.231 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.537 ± 0.095 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.154 ± 0.013 | 0.677 ± 0.014 | 0.106 ± 0.063 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.142 ± 0.036 | 0.646 ± 0.091 | 0.110 ± 0.080 |
| 0.05 | 128 | Spectral signature | 0.076 ± 0.032 | 0.522 ± 0.072 | 0.071 ± 0.044 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.190 ± 0.026 | 0.767 ± 0.047 | 0.149 ± 0.061 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.152 ± 0.051 | 0.682 ± 0.121 | 0.055 ± 0.058 |
| 0.05 | 1024 | Spectral signature | 0.054 ± 0.036 | 0.487 ± 0.061 | 0.055 ± 0.058 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.251 ± 0.028 | 0.831 ± 0.036 | 0.165 ± 0.047 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.184 ± 0.033 | 0.743 ± 0.030 | 0.075 ± 0.053 |
| 0.05 | 8192 | Spectral signature | 0.082 ± 0.025 | 0.507 ± 0.045 | 0.078 ± 0.034 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.248 ± 0.029 | 0.821 ± 0.051 | 0.137 ± 0.073 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.072 ± 0.017 | 0.544 ± 0.023 | 0.012 ± 0.022 |
| 0.05 | None | Spectral signature | 0.094 ± 0.046 | 0.504 ± 0.061 | 0.090 ± 0.044 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.247 ± 0.035 | 0.639 ± 0.052 | 0.098 ± 0.017 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.252 ± 0.037 | 0.667 ± 0.040 | 0.102 ± 0.037 |
| 0.1 | 128 | Spectral signature | 0.129 ± 0.021 | 0.511 ± 0.024 | 0.067 ± 0.019 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.344 ± 0.060 | 0.795 ± 0.067 | 0.180 ± 0.112 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.197 ± 0.136 | 0.607 ± 0.171 | 0.033 ± 0.051 |
| 0.1 | 1024 | Spectral signature | 0.126 ± 0.047 | 0.516 ± 0.040 | 0.061 ± 0.024 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.444 ± 0.019 | 0.869 ± 0.022 | 0.269 ± 0.081 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.156 ± 0.125 | 0.567 ± 0.148 | 0.017 ± 0.029 |
| 0.1 | 8192 | Spectral signature | 0.133 ± 0.051 | 0.542 ± 0.030 | 0.069 ± 0.035 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.453 ± 0.024 | 0.872 ± 0.014 | 0.267 ± 0.079 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.123 ± 0.014 | 0.521 ± 0.012 | 0.007 ± 0.015 |
| 0.1 | None | Spectral signature | 0.139 ± 0.054 | 0.540 ± 0.020 | 0.081 ± 0.022 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=+0.0005 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.513, 1024 shots: 0.594, 8192 shots: 0.648, None shots: 0.652 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

