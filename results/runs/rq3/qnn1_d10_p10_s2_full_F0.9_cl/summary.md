# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9858 | 0.0157 | 0.4913 | 0.900 (0.884–0.915) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.535 | 0.605 | 0.084 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 128 | 0.526 | 0.588 | 0.091 |
| Spectral signature | 128 | 0.505 | 0.500 | 0.048 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 1024 | 0.524 | 0.598 | 0.074 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.362 | 0.382 | 0.017 |
| Spectral signature | 1024 | 0.508 | 0.518 | 0.063 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.490 | 0.549 | 0.064 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.354 | 0.382 | 0.011 |
| Spectral signature | 8192 | 0.508 | 0.513 | 0.072 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.456 | 0.541 | 0.076 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.349 | 0.369 | 0.011 |
| Spectral signature | exact | 0.509 | 0.514 | 0.078 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.008 | 0.665 ± 0.120 | 0.080 ± 0.056 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.009 | 0.598 ± 0.122 | 0.020 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.463 ± 0.160 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.045 ± 0.014 | 0.710 ± 0.148 | 0.220 ± 0.204 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.031 ± 0.008 | 0.631 ± 0.086 | 0.140 ± 0.208 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.543 ± 0.075 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.037 ± 0.013 | 0.631 ± 0.131 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.042 ± 0.008 | 0.677 ± 0.114 | 0.080 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.432 ± 0.072 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.045 ± 0.008 | 0.733 ± 0.068 | 0.160 ± 0.257 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.007 | 0.712 ± 0.070 | 0.120 ± 0.136 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.453 ± 0.029 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.120 ± 0.011 | 0.626 ± 0.037 | 0.096 ± 0.054 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.112 ± 0.018 | 0.583 ± 0.057 | 0.064 ± 0.032 |
| 0.05 | 128 | Spectral signature | 0.032 ± 0.020 | 0.458 ± 0.069 | 0.028 ± 0.028 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.201 ± 0.067 | 0.776 ± 0.103 | 0.228 ± 0.198 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.135 ± 0.047 | 0.631 ± 0.085 | 0.080 ± 0.070 |
| 0.05 | 1024 | Spectral signature | 0.038 ± 0.039 | 0.478 ± 0.062 | 0.036 ± 0.041 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.326 ± 0.021 | 0.934 ± 0.010 | 0.624 ± 0.027 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.193 ± 0.054 | 0.737 ± 0.100 | 0.212 ± 0.152 |
| 0.05 | 8192 | Spectral signature | 0.067 ± 0.029 | 0.437 ± 0.029 | 0.048 ± 0.038 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.365 ± 0.015 | 0.949 ± 0.006 | 0.660 ± 0.050 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.209 ± 0.006 | 0.778 ± 0.020 | 0.292 ± 0.062 |
| 0.05 | None | Spectral signature | 0.064 ± 0.000 | 0.416 ± 0.000 | 0.060 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.120 ± 0.011 | 0.626 ± 0.037 | 0.096 ± 0.054 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.112 ± 0.018 | 0.583 ± 0.057 | 0.064 ± 0.032 |
| 0.1 | 128 | Spectral signature | 0.032 ± 0.020 | 0.458 ± 0.069 | 0.028 ± 0.028 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.201 ± 0.067 | 0.776 ± 0.103 | 0.228 ± 0.198 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.135 ± 0.047 | 0.631 ± 0.085 | 0.080 ± 0.070 |
| 0.1 | 1024 | Spectral signature | 0.038 ± 0.039 | 0.478 ± 0.062 | 0.036 ± 0.041 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.326 ± 0.021 | 0.934 ± 0.010 | 0.624 ± 0.027 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.193 ± 0.054 | 0.737 ± 0.100 | 0.212 ± 0.152 |
| 0.1 | 8192 | Spectral signature | 0.067 ± 0.029 | 0.437 ± 0.029 | 0.048 ± 0.038 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.365 ± 0.015 | 0.949 ± 0.006 | 0.660 ± 0.050 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.209 ± 0.006 | 0.778 ± 0.020 | 0.292 ± 0.062 |
| 0.1 | None | Spectral signature | 0.064 ± 0.000 | 0.416 ± 0.000 | 0.060 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0157, CA drop=+0.0007 -> NOT VALID: fix the reproduction first

