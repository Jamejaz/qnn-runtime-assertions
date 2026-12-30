# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9812 | 0.9909 | 0.2518 | 0.901 (0.875–0.917) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.502 | 0.667 | 0.096 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.501 | 0.663 | 0.095 |
| Spectral signature | 128 | 0.396 | 0.557 | 0.114 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.641 | 0.789 | 0.449 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.566 | 0.722 | 0.066 |
| Spectral signature | 1024 | 0.460 | 0.628 | 0.143 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.682 | 0.809 | 0.533 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.589 | 0.730 | 0.053 |
| Spectral signature | 8192 | 0.495 | 0.664 | 0.175 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 0.699 | 0.820 | 0.584 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.592 | 0.731 | 0.048 |
| Spectral signature | exact | 0.511 | 0.676 | 0.193 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.010 | 0.627 ± 0.130 | 0.120 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.015 | 0.632 ± 0.163 | 0.100 ± 0.152 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.089 | 0.574 ± 0.144 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.012 | 0.745 ± 0.071 | 0.120 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.045 ± 0.009 | 0.721 ± 0.052 | 0.100 ± 0.124 |
| 0.01 | 1024 | Spectral signature | 0.048 ± 0.089 | 0.492 ± 0.049 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.054 ± 0.015 | 0.790 ± 0.077 | 0.100 ± 0.088 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.049 ± 0.012 | 0.751 ± 0.102 | 0.140 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.048 ± 0.054 | 0.537 ± 0.152 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.049 ± 0.014 | 0.746 ± 0.111 | 0.120 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.048 ± 0.013 | 0.743 ± 0.087 | 0.120 ± 0.104 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.535 ± 0.128 | 0.100 ± 0.124 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.148 ± 0.005 | 0.663 ± 0.023 | 0.125 ± 0.047 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.155 ± 0.020 | 0.676 ± 0.035 | 0.118 ± 0.054 |
| 0.05 | 128 | Spectral signature | 0.129 ± 0.071 | 0.561 ± 0.063 | 0.114 ± 0.074 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.194 ± 0.035 | 0.742 ± 0.070 | 0.122 ± 0.096 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.186 ± 0.035 | 0.744 ± 0.060 | 0.106 ± 0.080 |
| 0.05 | 1024 | Spectral signature | 0.139 ± 0.049 | 0.608 ± 0.051 | 0.141 ± 0.068 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.237 ± 0.027 | 0.808 ± 0.041 | 0.176 ± 0.057 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.218 ± 0.022 | 0.800 ± 0.057 | 0.220 ± 0.087 |
| 0.05 | 8192 | Spectral signature | 0.126 ± 0.031 | 0.605 ± 0.041 | 0.133 ± 0.032 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.217 ± 0.023 | 0.789 ± 0.036 | 0.110 ± 0.136 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.221 ± 0.026 | 0.808 ± 0.051 | 0.263 ± 0.156 |
| 0.05 | None | Spectral signature | 0.148 ± 0.041 | 0.618 ± 0.045 | 0.157 ± 0.038 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.248 ± 0.035 | 0.652 ± 0.045 | 0.107 ± 0.059 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.251 ± 0.046 | 0.655 ± 0.035 | 0.106 ± 0.039 |
| 0.1 | 128 | Spectral signature | 0.156 ± 0.041 | 0.551 ± 0.075 | 0.091 ± 0.036 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.334 ± 0.027 | 0.750 ± 0.009 | 0.163 ± 0.052 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.320 ± 0.025 | 0.740 ± 0.032 | 0.128 ± 0.053 |
| 0.1 | 1024 | Spectral signature | 0.240 ± 0.040 | 0.638 ± 0.058 | 0.159 ± 0.030 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.362 ± 0.025 | 0.783 ± 0.018 | 0.143 ± 0.048 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.358 ± 0.026 | 0.783 ± 0.033 | 0.183 ± 0.081 |
| 0.1 | 8192 | Spectral signature | 0.243 ± 0.021 | 0.668 ± 0.042 | 0.161 ± 0.033 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.363 ± 0.025 | 0.778 ± 0.025 | 0.193 ± 0.147 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.350 ± 0.032 | 0.784 ± 0.020 | 0.270 ± 0.038 |
| 0.1 | None | Spectral signature | 0.268 ± 0.021 | 0.678 ± 0.046 | 0.180 ± 0.031 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9909, CA drop=+0.0046 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.502, 1024 shots: 0.641, 8192 shots: 0.682, None shots: 0.699 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

