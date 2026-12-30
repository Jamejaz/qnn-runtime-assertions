# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9858 | 0.0343 | 0.2518 | 0.901 (0.875–0.917) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.502 | 0.560 | 0.076 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.477 | 0.535 | 0.058 |
| Spectral signature | 128 | 0.494 | 0.491 | 0.053 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.464 | 0.521 | 0.071 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.387 | 0.420 | 0.022 |
| Spectral signature | 1024 | 0.482 | 0.452 | 0.026 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.485 | 0.647 | 0.159 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.477 | 0.638 | 0.158 |
| Spectral signature | 8192 | 0.479 | 0.446 | 0.016 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.464 | 0.532 | 0.089 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.379 | 0.430 | 0.016 |
| Spectral signature | exact | 0.468 | 0.435 | 0.015 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.008 | 0.677 ± 0.094 | 0.120 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.028 ± 0.018 | 0.563 ± 0.193 | 0.140 ± 0.167 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.514 ± 0.131 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.039 ± 0.014 | 0.685 ± 0.121 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.013 | 0.665 ± 0.147 | 0.120 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.467 ± 0.099 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.046 ± 0.020 | 0.713 ± 0.144 | 0.140 ± 0.142 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.048 ± 0.020 | 0.724 ± 0.128 | 0.200 ± 0.088 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.506 ± 0.102 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.042 ± 0.010 | 0.712 ± 0.091 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.043 ± 0.013 | 0.690 ± 0.118 | 0.100 ± 0.124 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.519 ± 0.100 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.132 ± 0.017 | 0.619 ± 0.044 | 0.110 ± 0.056 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.124 ± 0.029 | 0.597 ± 0.083 | 0.094 ± 0.076 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.049 | 0.508 ± 0.027 | 0.051 ± 0.050 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.172 ± 0.017 | 0.696 ± 0.044 | 0.157 ± 0.115 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.156 ± 0.052 | 0.647 ± 0.117 | 0.169 ± 0.131 |
| 0.05 | 1024 | Spectral signature | 0.019 ± 0.025 | 0.408 ± 0.054 | 0.020 ± 0.024 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.193 ± 0.013 | 0.723 ± 0.020 | 0.180 ± 0.027 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.194 ± 0.014 | 0.722 ± 0.025 | 0.208 ± 0.047 |
| 0.05 | 8192 | Spectral signature | 0.025 ± 0.026 | 0.408 ± 0.050 | 0.016 ± 0.020 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.175 ± 0.011 | 0.704 ± 0.020 | 0.165 ± 0.044 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.186 ± 0.024 | 0.724 ± 0.029 | 0.157 ± 0.038 |
| 0.05 | None | Spectral signature | 0.013 ± 0.016 | 0.406 ± 0.053 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.235 ± 0.041 | 0.632 ± 0.082 | 0.139 ± 0.057 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.220 ± 0.029 | 0.623 ± 0.053 | 0.104 ± 0.047 |
| 0.1 | 128 | Spectral signature | 0.117 ± 0.030 | 0.482 ± 0.006 | 0.039 ± 0.031 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.304 ± 0.018 | 0.729 ± 0.050 | 0.146 ± 0.029 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.269 ± 0.094 | 0.657 ± 0.148 | 0.150 ± 0.090 |
| 0.1 | 1024 | Spectral signature | 0.070 ± 0.018 | 0.457 ± 0.026 | 0.022 ± 0.010 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.306 ± 0.023 | 0.725 ± 0.024 | 0.148 ± 0.038 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.306 ± 0.017 | 0.722 ± 0.010 | 0.170 ± 0.038 |
| 0.1 | 8192 | Spectral signature | 0.079 ± 0.008 | 0.445 ± 0.035 | 0.022 ± 0.013 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.301 ± 0.003 | 0.709 ± 0.003 | 0.174 ± 0.005 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.304 ± 0.004 | 0.736 ± 0.017 | 0.156 ± 0.005 |
| 0.1 | None | Spectral signature | 0.068 ± 0.004 | 0.441 ± 0.003 | 0.009 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0343, CA drop=+0.0000 -> NOT VALID: fix the reproduction first

