# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9776 | 0.9915 | 0.0585 | 0.900 (0.887–0.912) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.525 | 0.719 | 0.235 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.557 | 0.736 | 0.223 |
| Spectral signature | 128 | 0.426 | 0.593 | 0.135 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.600 | 0.826 | 0.480 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.590 | 0.768 | 0.447 |
| Spectral signature | 1024 | 0.478 | 0.670 | 0.320 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.636 | 0.834 | 0.522 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.649 | 0.815 | 0.528 |
| Spectral signature | 8192 | 0.499 | 0.689 | 0.383 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.628 | 0.834 | 0.529 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | exact | 0.647 | 0.800 | 0.527 |
| Spectral signature | exact | 0.493 | 0.689 | 0.385 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.013 | 0.708 ± 0.092 | 0.100 ± 0.152 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.016 | 0.694 ± 0.102 | 0.100 ± 0.152 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.648 ± 0.112 | 0.100 ± 0.176 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.040 ± 0.011 | 0.661 ± 0.123 | 0.100 ± 0.152 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.034 ± 0.010 | 0.644 ± 0.100 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.526 ± 0.090 | 0.060 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.038 ± 0.007 | 0.647 ± 0.040 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.025 ± 0.009 | 0.547 ± 0.095 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.613 ± 0.052 | 0.100 ± 0.088 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.042 ± 0.007 | 0.690 ± 0.062 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.022 ± 0.010 | 0.499 ± 0.127 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.617 ± 0.082 | 0.160 ± 0.142 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.163 ± 0.021 | 0.687 ± 0.073 | 0.196 ± 0.083 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.163 ± 0.029 | 0.686 ± 0.061 | 0.176 ± 0.115 |
| 0.05 | 128 | Spectral signature | 0.139 ± 0.054 | 0.605 ± 0.096 | 0.137 ± 0.067 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.165 ± 0.056 | 0.663 ± 0.125 | 0.165 ± 0.206 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.183 ± 0.053 | 0.717 ± 0.104 | 0.212 ± 0.160 |
| 0.05 | 1024 | Spectral signature | 0.107 ± 0.056 | 0.573 ± 0.062 | 0.086 ± 0.047 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.177 ± 0.034 | 0.687 ± 0.072 | 0.078 ± 0.034 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.142 ± 0.044 | 0.630 ± 0.118 | 0.145 ± 0.217 |
| 0.05 | 8192 | Spectral signature | 0.117 ± 0.055 | 0.575 ± 0.089 | 0.110 ± 0.092 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.176 ± 0.018 | 0.668 ± 0.059 | 0.055 ± 0.032 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.121 ± 0.041 | 0.589 ± 0.090 | 0.082 ± 0.125 |
| 0.05 | None | Spectral signature | 0.126 ± 0.072 | 0.573 ± 0.075 | 0.122 ± 0.085 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.290 ± 0.042 | 0.718 ± 0.053 | 0.221 ± 0.112 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.230 ± 0.097 | 0.624 ± 0.161 | 0.129 ± 0.100 |
| 0.1 | 128 | Spectral signature | 0.216 ± 0.099 | 0.595 ± 0.102 | 0.157 ± 0.089 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.381 ± 0.034 | 0.810 ± 0.037 | 0.381 ± 0.064 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.387 ± 0.045 | 0.813 ± 0.049 | 0.436 ± 0.065 |
| 0.1 | 1024 | Spectral signature | 0.360 ± 0.045 | 0.718 ± 0.022 | 0.325 ± 0.061 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.388 ± 0.063 | 0.790 ± 0.079 | 0.449 ± 0.124 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.381 ± 0.024 | 0.805 ± 0.018 | 0.471 ± 0.038 |
| 0.1 | 8192 | Spectral signature | 0.388 ± 0.052 | 0.738 ± 0.029 | 0.340 ± 0.084 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.473 ± 0.123 | 0.857 ± 0.106 | 0.557 ± 0.130 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.368 ± 0.013 | 0.790 ± 0.023 | 0.475 ± 0.025 |
| 0.1 | None | Spectral signature | 0.381 ± 0.052 | 0.750 ± 0.018 | 0.351 ± 0.094 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9915, CA drop=+0.0082 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.557, 1024 shots: 0.600, 8192 shots: 0.649, None shots: 0.647 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

