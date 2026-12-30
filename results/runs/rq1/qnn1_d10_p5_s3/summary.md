# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 5%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9822 | 0.9956 | 0.9962 | 0.090 (0.014–0.187) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 128 | 0.463 | 0.767 | 0.267 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.447 | 0.755 | 0.261 |
| Spectral signature | 128 | 0.268 | 0.564 | 0.103 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.695 | 0.927 | 0.674 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.668 | 0.906 | 0.653 |
| Spectral signature | 1024 | 0.374 | 0.667 | 0.238 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.825 | 0.972 | 0.863 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.737 | 0.941 | 0.727 |
| Spectral signature | 8192 | 0.394 | 0.673 | 0.303 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | exact | 0.865 | 0.979 | 0.907 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.758 | 0.947 | 0.754 |
| Spectral signature | exact | 0.402 | 0.676 | 0.312 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.009 | 0.683 ± 0.067 | 0.060 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.028 ± 0.016 | 0.576 ± 0.168 | 0.120 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.089 | 0.518 ± 0.168 | 0.080 ± 0.162 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.043 ± 0.007 | 0.701 ± 0.057 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.035 ± 0.010 | 0.619 ± 0.091 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.032 ± 0.054 | 0.521 ± 0.147 | 0.120 ± 0.204 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.038 ± 0.009 | 0.669 ± 0.065 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.038 ± 0.014 | 0.651 ± 0.079 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.551 ± 0.069 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.040 ± 0.007 | 0.663 ± 0.077 | 0.080 ± 0.162 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.010 | 0.641 ± 0.081 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.564 ± 0.053 | 0.060 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.170 ± 0.032 | 0.723 ± 0.069 | 0.176 ± 0.052 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.132 ± 0.040 | 0.618 ± 0.099 | 0.063 ± 0.068 |
| 0.05 | 128 | Spectral signature | 0.072 ± 0.047 | 0.522 ± 0.038 | 0.059 ± 0.057 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.212 ± 0.062 | 0.771 ± 0.140 | 0.137 ± 0.141 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.128 ± 0.033 | 0.640 ± 0.071 | 0.039 ± 0.084 |
| 0.05 | 1024 | Spectral signature | 0.091 ± 0.038 | 0.548 ± 0.040 | 0.063 ± 0.027 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.217 ± 0.070 | 0.771 ± 0.100 | 0.051 ± 0.070 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.147 ± 0.013 | 0.674 ± 0.051 | 0.059 ± 0.073 |
| 0.05 | 8192 | Spectral signature | 0.148 ± 0.045 | 0.568 ± 0.046 | 0.165 ± 0.059 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.187 ± 0.057 | 0.722 ± 0.090 | 0.004 ± 0.011 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.147 ± 0.017 | 0.654 ± 0.017 | 0.016 ± 0.044 |
| 0.05 | None | Spectral signature | 0.154 ± 0.032 | 0.563 ± 0.048 | 0.145 ± 0.041 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.310 ± 0.006 | 0.748 ± 0.032 | 0.217 ± 0.082 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.273 ± 0.044 | 0.688 ± 0.064 | 0.137 ± 0.097 |
| 0.1 | 128 | Spectral signature | 0.185 ± 0.038 | 0.569 ± 0.028 | 0.102 ± 0.038 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.449 ± 0.109 | 0.861 ± 0.111 | 0.454 ± 0.282 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.297 ± 0.050 | 0.753 ± 0.053 | 0.170 ± 0.084 |
| 0.1 | 1024 | Spectral signature | 0.284 ± 0.047 | 0.627 ± 0.029 | 0.196 ± 0.066 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.348 ± 0.134 | 0.759 ± 0.118 | 0.174 ± 0.135 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.283 ± 0.016 | 0.730 ± 0.029 | 0.076 ± 0.081 |
| 0.1 | 8192 | Spectral signature | 0.323 ± 0.017 | 0.653 ± 0.027 | 0.302 ± 0.024 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.554 ± 0.356 | 0.847 ± 0.189 | 0.461 ± 0.534 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.284 ± 0.015 | 0.735 ± 0.020 | 0.100 ± 0.071 |
| 0.1 | None | Spectral signature | 0.321 ± 0.014 | 0.654 ± 0.022 | 0.313 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9956, CA drop=+0.0051 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.463, 1024 shots: 0.695, 8192 shots: 0.825, None shots: 0.865 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

