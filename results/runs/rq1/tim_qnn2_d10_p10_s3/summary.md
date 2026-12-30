# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 1.0000 | 1.0000 | 1.0000 | 0.350 (0.260–0.484) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 128 | 0.278 | 0.545 | 0.076 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.256 | 0.517 | 0.072 |
| Spectral signature | 128 | 0.181 | 0.488 | 0.032 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.265 | 0.518 | 0.036 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.325 | 0.612 | 0.048 |
| Spectral signature | 1024 | 0.146 | 0.465 | 0.020 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.464 | 0.741 | 0.038 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.415 | 0.683 | 0.388 |
| Spectral signature | 8192 | 0.042 | 0.331 | 0.002 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.928 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.229 | 0.611 | 0.000 |
| Spectral signature | exact | 0.008 | 0.262 | 0.004 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.006 | 0.656 ± 0.098 | 0.120 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.023 ± 0.006 | 0.511 ± 0.103 | 0.080 ± 0.222 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.457 ± 0.136 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.037 ± 0.014 | 0.683 ± 0.085 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.029 ± 0.013 | 0.567 ± 0.164 | 0.080 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.492 ± 0.131 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.034 ± 0.033 | 0.642 ± 0.201 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.023 ± 0.020 | 0.598 ± 0.136 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.307 ± 0.062 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.778 ± 0.077 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.376 ± 0.112 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.233 ± 0.102 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.129 ± 0.009 | 0.574 ± 0.046 | 0.115 ± 0.068 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.107 ± 0.017 | 0.540 ± 0.046 | 0.038 ± 0.068 |
| 0.05 | 128 | Spectral signature | 0.031 ± 0.047 | 0.474 ± 0.109 | 0.038 ± 0.058 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.128 ± 0.021 | 0.613 ± 0.035 | 0.085 ± 0.040 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.106 ± 0.029 | 0.518 ± 0.090 | 0.038 ± 0.068 |
| 0.05 | 1024 | Spectral signature | 0.018 ± 0.034 | 0.404 ± 0.079 | 0.015 ± 0.026 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.165 ± 0.036 | 0.699 ± 0.067 | 0.023 ± 0.064 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.071 ± 0.047 | 0.593 ± 0.086 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.344 ± 0.060 | 0.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.820 ± 0.096 | 0.999 ± 0.002 | 0.985 ± 0.026 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.003 ± 0.010 | 0.491 ± 0.174 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.006 ± 0.017 | 0.296 ± 0.053 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.198 ± 0.014 | 0.545 ± 0.029 | 0.086 ± 0.067 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.191 ± 0.024 | 0.547 ± 0.032 | 0.046 ± 0.025 |
| 0.1 | 128 | Spectral signature | 0.086 ± 0.033 | 0.473 ± 0.009 | 0.025 ± 0.025 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.232 ± 0.045 | 0.602 ± 0.069 | 0.114 ± 0.064 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.191 ± 0.027 | 0.556 ± 0.048 | 0.068 ± 0.067 |
| 0.1 | 1024 | Spectral signature | 0.083 ± 0.042 | 0.470 ± 0.074 | 0.039 ± 0.043 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.305 ± 0.075 | 0.707 ± 0.065 | 0.021 ± 0.029 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.158 ± 0.048 | 0.607 ± 0.027 | 0.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.031 ± 0.029 | 0.329 ± 0.059 | 0.000 ± 0.000 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.854 ± 0.041 | 0.992 ± 0.002 | 0.932 ± 0.019 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.034 ± 0.074 | 0.583 ± 0.186 | 0.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.006 ± 0.010 | 0.268 ± 0.025 | 0.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0090 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.278, 1024 shots: 0.325, 8192 shots: 0.464, None shots: 0.928 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

