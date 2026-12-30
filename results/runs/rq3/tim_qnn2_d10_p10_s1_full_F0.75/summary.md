# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9930 | 1.0000 | 1.0000 | 0.765 (0.712–0.784) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.308 | 0.606 | 0.104 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.355 | 0.655 | 0.144 |
| Spectral signature | 128 | 0.178 | 0.469 | 0.040 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.632 | 0.904 | 0.570 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.632 | 0.911 | 0.554 |
| Spectral signature | 1024 | 0.347 | 0.644 | 0.170 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.958 | 0.998 | 0.990 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.971 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.502 | 0.798 | 0.516 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| Spectral signature | exact | 0.531 | 0.840 | 0.580 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.018 | 0.658 ± 0.218 | 0.120 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.018 | 0.644 ± 0.205 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.582 ± 0.133 | 0.160 ± 0.324 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.054 ± 0.014 | 0.778 ± 0.076 | 0.160 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.050 ± 0.014 | 0.765 ± 0.082 | 0.160 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.062 ± 0.105 | 0.552 ± 0.169 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.065 ± 0.024 | 0.801 ± 0.077 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.055 ± 0.021 | 0.733 ± 0.148 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.559 ± 0.129 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.878 ± 0.155 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.099 ± 0.034 | 0.874 ± 0.031 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.468 ± 0.033 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.144 ± 0.024 | 0.684 ± 0.079 | 0.146 ± 0.124 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.132 ± 0.051 | 0.588 ± 0.170 | 0.062 ± 0.093 |
| 0.05 | 128 | Spectral signature | 0.074 ± 0.044 | 0.510 ± 0.097 | 0.054 ± 0.043 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.199 ± 0.026 | 0.748 ± 0.066 | 0.215 ± 0.099 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.191 ± 0.040 | 0.757 ± 0.071 | 0.146 ± 0.128 |
| 0.05 | 1024 | Spectral signature | 0.055 ± 0.050 | 0.551 ± 0.046 | 0.069 ± 0.062 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.643 ± 0.421 | 0.951 ± 0.103 | 0.731 ± 0.524 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.918 ± 0.052 | 0.997 ± 0.003 | 0.977 ± 0.026 |
| 0.05 | 8192 | Spectral signature | 0.025 ± 0.032 | 0.566 ± 0.040 | 0.023 ± 0.043 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.006 ± 0.017 | 0.541 ± 0.043 | 0.008 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.229 ± 0.018 | 0.615 ± 0.030 | 0.093 ± 0.065 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.205 ± 0.058 | 0.570 ± 0.071 | 0.061 ± 0.040 |
| 0.1 | 128 | Spectral signature | 0.086 ± 0.040 | 0.471 ± 0.036 | 0.029 ± 0.034 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.387 ± 0.061 | 0.819 ± 0.074 | 0.268 ± 0.194 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.365 ± 0.050 | 0.790 ± 0.071 | 0.232 ± 0.143 |
| 0.1 | 1024 | Spectral signature | 0.197 ± 0.029 | 0.603 ± 0.044 | 0.093 ± 0.048 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.971 ± 0.024 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.958 ± 0.021 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.177 ± 0.074 | 0.677 ± 0.058 | 0.064 ± 0.064 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.211 ± 0.052 | 0.707 ± 0.016 | 0.007 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.355, 1024 shots: 0.632, 8192 shots: 0.971, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

