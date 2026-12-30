# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9656 | 0.8486 | 0.0066 | 0.990 (0.988–0.991) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.432 | 0.631 | 0.114 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.471 | 0.634 | 0.092 |
| Spectral signature | 128 | 0.385 | 0.533 | 0.078 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.587 | 0.758 | 0.107 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.538 | 0.698 | 0.080 |
| Spectral signature | 1024 | 0.454 | 0.625 | 0.143 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.591 | 0.758 | 0.087 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.550 | 0.706 | 0.051 |
| Spectral signature | 8192 | 0.481 | 0.652 | 0.168 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.593 | 0.761 | 0.129 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.557 | 0.709 | 0.048 |
| Spectral signature | exact | 0.481 | 0.658 | 0.181 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.008 | 0.675 ± 0.092 | 0.160 ± 0.226 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.009 | 0.672 ± 0.119 | 0.100 ± 0.124 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.570 ± 0.084 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.044 ± 0.007 | 0.711 ± 0.090 | 0.080 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.009 | 0.692 ± 0.073 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.511 ± 0.083 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.051 ± 0.009 | 0.735 ± 0.048 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.045 ± 0.010 | 0.741 ± 0.077 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.623 ± 0.095 | 0.060 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.049 ± 0.004 | 0.744 ± 0.052 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.048 ± 0.013 | 0.752 ± 0.072 | 0.100 ± 0.152 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.620 ± 0.120 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.140 ± 0.023 | 0.626 ± 0.075 | 0.125 ± 0.053 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.019 | 0.656 ± 0.078 | 0.110 ± 0.066 |
| 0.05 | 128 | Spectral signature | 0.079 ± 0.020 | 0.514 ± 0.053 | 0.067 ± 0.028 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.194 ± 0.026 | 0.752 ± 0.029 | 0.114 ± 0.058 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.158 ± 0.021 | 0.716 ± 0.036 | 0.098 ± 0.100 |
| 0.05 | 1024 | Spectral signature | 0.082 ± 0.042 | 0.577 ± 0.030 | 0.075 ± 0.040 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.216 ± 0.013 | 0.754 ± 0.029 | 0.071 ± 0.070 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.192 ± 0.022 | 0.750 ± 0.046 | 0.075 ± 0.083 |
| 0.05 | 8192 | Spectral signature | 0.101 ± 0.047 | 0.622 ± 0.029 | 0.106 ± 0.059 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.209 ± 0.022 | 0.762 ± 0.043 | 0.059 ± 0.075 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.190 ± 0.019 | 0.746 ± 0.029 | 0.039 ± 0.046 |
| 0.05 | None | Spectral signature | 0.094 ± 0.057 | 0.638 ± 0.030 | 0.102 ± 0.065 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.241 ± 0.025 | 0.640 ± 0.042 | 0.123 ± 0.058 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.243 ± 0.030 | 0.657 ± 0.048 | 0.110 ± 0.066 |
| 0.1 | 128 | Spectral signature | 0.148 ± 0.057 | 0.534 ± 0.070 | 0.077 ± 0.052 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.314 ± 0.032 | 0.746 ± 0.058 | 0.112 ± 0.028 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.295 ± 0.031 | 0.716 ± 0.037 | 0.090 ± 0.050 |
| 0.1 | 1024 | Spectral signature | 0.181 ± 0.055 | 0.583 ± 0.048 | 0.092 ± 0.040 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.358 ± 0.023 | 0.751 ± 0.025 | 0.054 ± 0.024 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.319 ± 0.014 | 0.736 ± 0.021 | 0.028 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.198 ± 0.024 | 0.629 ± 0.051 | 0.125 ± 0.060 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.351 ± 0.028 | 0.781 ± 0.043 | 0.036 ± 0.040 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.320 ± 0.015 | 0.740 ± 0.019 | 0.024 ± 0.013 |
| 0.1 | None | Spectral signature | 0.202 ± 0.027 | 0.632 ± 0.044 | 0.118 ± 0.048 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.8486, CA drop=+0.0209 -> NOT VALID: fix the reproduction first

