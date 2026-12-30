# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9856 | 0.0261 | 0.2033 | 0.900 (0.879–0.917) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.548 | 0.622 | 0.118 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.441 | 0.483 | 0.042 |
| Spectral signature | 128 | 0.494 | 0.496 | 0.055 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.475 | 0.540 | 0.064 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.421 | 0.471 | 0.024 |
| Spectral signature | 1024 | 0.507 | 0.505 | 0.040 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.557 | 0.622 | 0.116 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.416 | 0.462 | 0.018 |
| Spectral signature | 8192 | 0.506 | 0.500 | 0.032 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.560 | 0.629 | 0.128 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | exact | 0.431 | 0.480 | 0.026 |
| Spectral signature | exact | 0.509 | 0.501 | 0.034 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.007 | 0.692 ± 0.044 | 0.060 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.013 | 0.606 ± 0.122 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.546 ± 0.047 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.037 ± 0.011 | 0.635 ± 0.133 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.024 ± 0.023 | 0.496 ± 0.275 | 0.080 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.454 ± 0.125 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.040 ± 0.021 | 0.667 ± 0.184 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.022 ± 0.025 | 0.471 ± 0.318 | 0.060 ± 0.167 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.486 ± 0.051 | 0.060 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.031 ± 0.026 | 0.592 ± 0.210 | 0.060 ± 0.167 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.009 ± 0.009 | 0.334 ± 0.078 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.477 ± 0.058 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.148 ± 0.018 | 0.700 ± 0.066 | 0.176 ± 0.097 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.120 ± 0.018 | 0.591 ± 0.062 | 0.090 ± 0.059 |
| 0.05 | 128 | Spectral signature | 0.047 ± 0.024 | 0.491 ± 0.041 | 0.047 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.177 ± 0.037 | 0.733 ± 0.074 | 0.212 ± 0.172 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.112 ± 0.102 | 0.511 ± 0.282 | 0.125 ± 0.213 |
| 0.05 | 1024 | Spectral signature | 0.022 ± 0.022 | 0.431 ± 0.026 | 0.016 ± 0.011 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.159 ± 0.015 | 0.707 ± 0.043 | 0.043 ± 0.020 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.050 ± 0.025 | 0.411 ± 0.075 | 0.004 ± 0.011 |
| 0.05 | 8192 | Spectral signature | 0.013 ± 0.016 | 0.438 ± 0.033 | 0.004 ± 0.011 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.165 ± 0.095 | 0.669 ± 0.172 | 0.090 ± 0.211 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.039 ± 0.013 | 0.391 ± 0.032 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.016 ± 0.014 | 0.431 ± 0.028 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.203 ± 0.035 | 0.644 ± 0.058 | 0.106 ± 0.067 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.161 ± 0.026 | 0.563 ± 0.062 | 0.055 ± 0.039 |
| 0.1 | 128 | Spectral signature | 0.091 ± 0.022 | 0.489 ± 0.057 | 0.046 ± 0.022 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.235 ± 0.081 | 0.675 ± 0.129 | 0.140 ± 0.152 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.193 ± 0.140 | 0.583 ± 0.284 | 0.152 ± 0.168 |
| 0.1 | 1024 | Spectral signature | 0.054 ± 0.011 | 0.458 ± 0.017 | 0.022 ± 0.016 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.342 ± 0.144 | 0.819 ± 0.142 | 0.320 ± 0.316 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.151 ± 0.147 | 0.545 ± 0.268 | 0.128 ± 0.211 |
| 0.1 | 8192 | Spectral signature | 0.054 ± 0.025 | 0.460 ± 0.017 | 0.022 ± 0.020 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.329 ± 0.092 | 0.821 ± 0.098 | 0.280 ± 0.224 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.047 ± 0.000 | 0.379 ± 0.001 | 0.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.048 ± 0.000 | 0.458 ± 0.000 | 0.012 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0261, CA drop=+0.0017 -> NOT VALID: fix the reproduction first

