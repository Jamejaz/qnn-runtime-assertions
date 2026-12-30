# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9870 | 0.0173 | 0.4825 | 0.901 (0.886–0.915) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 128 | 0.502 | 0.563 | 0.085 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 128 | 0.481 | 0.529 | 0.044 |
| Spectral signature | 128 | 0.489 | 0.488 | 0.044 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.452 | 0.518 | 0.055 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.343 | 0.479 | 0.051 |
| Spectral signature | 1024 | 0.505 | 0.499 | 0.044 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.487 | 0.567 | 0.086 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.337 | 0.479 | 0.049 |
| Spectral signature | 8192 | 0.505 | 0.503 | 0.053 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.476 | 0.555 | 0.077 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.351 | 0.486 | 0.052 |
| Spectral signature | exact | 0.506 | 0.500 | 0.048 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.010 | 0.677 ± 0.118 | 0.100 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.008 | 0.627 ± 0.057 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.479 ± 0.045 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.040 ± 0.005 | 0.699 ± 0.054 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.028 ± 0.021 | 0.568 ± 0.217 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.514 ± 0.130 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.051 ± 0.009 | 0.839 ± 0.080 | 0.300 ± 0.152 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.022 ± 0.019 | 0.558 ± 0.190 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.497 ± 0.070 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.056 ± 0.009 | 0.804 ± 0.126 | 0.320 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.013 | 0.756 ± 0.065 | 0.160 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.479 ± 0.065 | 0.060 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.158 ± 0.012 | 0.674 ± 0.049 | 0.153 ± 0.076 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.156 ± 0.015 | 0.666 ± 0.024 | 0.129 ± 0.089 |
| 0.05 | 128 | Spectral signature | 0.044 ± 0.040 | 0.508 ± 0.083 | 0.047 ± 0.041 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.197 ± 0.051 | 0.764 ± 0.070 | 0.247 ± 0.142 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.147 ± 0.103 | 0.635 ± 0.270 | 0.141 ± 0.165 |
| 0.05 | 1024 | Spectral signature | 0.079 ± 0.020 | 0.495 ± 0.031 | 0.055 ± 0.053 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.254 ± 0.037 | 0.844 ± 0.041 | 0.298 ± 0.135 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.185 ± 0.097 | 0.729 ± 0.215 | 0.169 ± 0.177 |
| 0.05 | 8192 | Spectral signature | 0.076 ± 0.029 | 0.475 ± 0.035 | 0.071 ± 0.033 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.254 ± 0.002 | 0.841 ± 0.006 | 0.286 ± 0.028 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.227 ± 0.004 | 0.820 ± 0.004 | 0.196 ± 0.024 |
| 0.05 | None | Spectral signature | 0.072 ± 0.011 | 0.479 ± 0.019 | 0.071 ± 0.013 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.148 ± 0.015 | 0.641 ± 0.044 | 0.091 ± 0.073 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.046 | 0.620 ± 0.103 | 0.080 ± 0.078 |
| 0.1 | 128 | Spectral signature | 0.082 ± 0.027 | 0.509 ± 0.053 | 0.058 ± 0.037 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.222 ± 0.046 | 0.778 ± 0.091 | 0.218 ± 0.188 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.160 ± 0.102 | 0.647 ± 0.256 | 0.138 ± 0.169 |
| 0.1 | 1024 | Spectral signature | 0.047 ± 0.020 | 0.492 ± 0.032 | 0.040 ± 0.010 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.253 ± 0.022 | 0.834 ± 0.022 | 0.309 ± 0.080 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.194 ± 0.096 | 0.733 ± 0.209 | 0.149 ± 0.167 |
| 0.1 | 8192 | Spectral signature | 0.070 ± 0.015 | 0.469 ± 0.013 | 0.051 ± 0.025 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.266 ± 0.002 | 0.840 ± 0.006 | 0.309 ± 0.028 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.236 ± 0.005 | 0.814 ± 0.004 | 0.178 ± 0.010 |
| 0.1 | None | Spectral signature | 0.073 ± 0.000 | 0.475 ± 0.000 | 0.073 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0173, CA drop=-0.0029 -> NOT VALID: fix the reproduction first

