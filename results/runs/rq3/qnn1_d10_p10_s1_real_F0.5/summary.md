# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9827 | 0.9987 | 0.9742 | 0.501 (0.447–0.545) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.474 | 0.663 | 0.166 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.508 | 0.677 | 0.160 |
| Spectral signature | 128 | 0.367 | 0.513 | 0.066 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.661 | 0.817 | 0.504 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.656 | 0.820 | 0.481 |
| Spectral signature | 1024 | 0.380 | 0.528 | 0.054 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.686 | 0.840 | 0.616 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.713 | 0.858 | 0.632 |
| Spectral signature | 8192 | 0.390 | 0.538 | 0.083 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 0.707 | 0.849 | 0.643 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.723 | 0.864 | 0.652 |
| Spectral signature | exact | 0.404 | 0.553 | 0.069 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.034 ± 0.003 | 0.666 ± 0.064 | 0.120 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.035 ± 0.008 | 0.625 ± 0.038 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.479 ± 0.121 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.042 ± 0.008 | 0.746 ± 0.079 | 0.120 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.034 ± 0.012 | 0.651 ± 0.112 | 0.080 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.457 ± 0.066 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.039 ± 0.010 | 0.717 ± 0.116 | 0.120 ± 0.136 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.046 ± 0.017 | 0.693 ± 0.124 | 0.140 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.500 ± 0.065 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.037 ± 0.019 | 0.665 ± 0.109 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.046 ± 0.020 | 0.702 ± 0.098 | 0.140 ± 0.111 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.492 ± 0.058 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.132 ± 0.014 | 0.620 ± 0.050 | 0.119 ± 0.054 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.121 ± 0.024 | 0.565 ± 0.096 | 0.081 ± 0.074 |
| 0.05 | 128 | Spectral signature | 0.062 ± 0.023 | 0.464 ± 0.037 | 0.054 ± 0.020 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.136 ± 0.018 | 0.643 ± 0.062 | 0.104 ± 0.073 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.131 ± 0.032 | 0.643 ± 0.072 | 0.096 ± 0.056 |
| 0.05 | 1024 | Spectral signature | 0.052 ± 0.035 | 0.482 ± 0.044 | 0.042 ± 0.043 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.147 ± 0.046 | 0.630 ± 0.117 | 0.092 ± 0.125 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.152 ± 0.049 | 0.645 ± 0.120 | 0.100 ± 0.130 |
| 0.05 | 8192 | Spectral signature | 0.034 ± 0.025 | 0.493 ± 0.042 | 0.019 ± 0.017 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.122 ± 0.011 | 0.585 ± 0.048 | 0.038 ± 0.045 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.158 ± 0.030 | 0.668 ± 0.059 | 0.150 ± 0.039 |
| 0.05 | None | Spectral signature | 0.040 ± 0.017 | 0.501 ± 0.058 | 0.027 ± 0.027 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.220 ± 0.025 | 0.598 ± 0.047 | 0.073 ± 0.067 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.205 ± 0.013 | 0.579 ± 0.035 | 0.070 ± 0.049 |
| 0.1 | 128 | Spectral signature | 0.119 ± 0.026 | 0.491 ± 0.022 | 0.048 ± 0.032 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.302 ± 0.050 | 0.719 ± 0.042 | 0.217 ± 0.107 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.273 ± 0.040 | 0.684 ± 0.063 | 0.182 ± 0.128 |
| 0.1 | 1024 | Spectral signature | 0.073 ± 0.017 | 0.465 ± 0.013 | 0.022 ± 0.017 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.273 ± 0.056 | 0.655 ± 0.085 | 0.097 ± 0.151 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.250 ± 0.094 | 0.640 ± 0.115 | 0.094 ± 0.105 |
| 0.1 | 8192 | Spectral signature | 0.056 ± 0.039 | 0.479 ± 0.039 | 0.015 ± 0.013 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.276 ± 0.036 | 0.669 ± 0.060 | 0.112 ± 0.150 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.285 ± 0.079 | 0.686 ± 0.109 | 0.160 ± 0.129 |
| 0.1 | None | Spectral signature | 0.050 ± 0.020 | 0.483 ± 0.031 | 0.013 ± 0.006 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0007 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.508, 1024 shots: 0.661, 8192 shots: 0.713, None shots: 0.723 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

