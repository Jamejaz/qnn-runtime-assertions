# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9832 | 0.9692 | 0.0799 | 0.900 (0.879–0.916) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.502 | 0.692 | 0.211 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 128 | 0.489 | 0.669 | 0.179 |
| Spectral signature | 128 | 0.384 | 0.530 | 0.064 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.661 | 0.815 | 0.528 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.613 | 0.784 | 0.468 |
| Spectral signature | 1024 | 0.429 | 0.581 | 0.072 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.706 | 0.848 | 0.615 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.653 | 0.813 | 0.533 |
| Spectral signature | 8192 | 0.456 | 0.608 | 0.079 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | exact | 0.726 | 0.862 | 0.661 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.658 | 0.817 | 0.547 |
| Spectral signature | exact | 0.455 | 0.613 | 0.080 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.011 | 0.694 ± 0.147 | 0.180 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.042 ± 0.019 | 0.710 ± 0.160 | 0.100 ± 0.088 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.461 ± 0.088 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.035 ± 0.009 | 0.635 ± 0.088 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.031 ± 0.010 | 0.607 ± 0.124 | 0.100 ± 0.088 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.440 ± 0.124 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.041 ± 0.003 | 0.688 ± 0.040 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.039 ± 0.010 | 0.702 ± 0.132 | 0.160 ± 0.167 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.432 ± 0.128 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.041 ± 0.009 | 0.658 ± 0.087 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.029 ± 0.006 | 0.605 ± 0.089 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.431 ± 0.119 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.151 ± 0.034 | 0.657 ± 0.076 | 0.169 ± 0.106 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.140 ± 0.023 | 0.632 ± 0.054 | 0.114 ± 0.068 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.022 | 0.529 ± 0.067 | 0.039 ± 0.024 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.172 ± 0.027 | 0.709 ± 0.054 | 0.125 ± 0.169 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.196 ± 0.021 | 0.722 ± 0.059 | 0.275 ± 0.142 |
| 0.05 | 1024 | Spectral signature | 0.035 ± 0.016 | 0.510 ± 0.020 | 0.024 ± 0.020 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.183 ± 0.043 | 0.719 ± 0.086 | 0.125 ± 0.136 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.190 ± 0.021 | 0.742 ± 0.041 | 0.267 ± 0.098 |
| 0.05 | 8192 | Spectral signature | 0.006 ± 0.011 | 0.474 ± 0.051 | 0.008 ± 0.013 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.193 ± 0.041 | 0.734 ± 0.098 | 0.067 ± 0.076 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.198 ± 0.016 | 0.745 ± 0.036 | 0.322 ± 0.050 |
| 0.05 | None | Spectral signature | 0.003 ± 0.009 | 0.486 ± 0.058 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.238 ± 0.031 | 0.635 ± 0.038 | 0.144 ± 0.051 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.223 ± 0.040 | 0.609 ± 0.050 | 0.109 ± 0.077 |
| 0.1 | 128 | Spectral signature | 0.121 ± 0.019 | 0.510 ± 0.031 | 0.041 ± 0.017 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.352 ± 0.017 | 0.748 ± 0.019 | 0.422 ± 0.034 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.353 ± 0.034 | 0.742 ± 0.024 | 0.406 ± 0.039 |
| 0.1 | 1024 | Spectral signature | 0.116 ± 0.019 | 0.526 ± 0.035 | 0.037 ± 0.011 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.356 ± 0.043 | 0.750 ± 0.031 | 0.415 ± 0.209 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.363 ± 0.040 | 0.756 ± 0.011 | 0.456 ± 0.052 |
| 0.1 | 8192 | Spectral signature | 0.093 ± 0.026 | 0.498 ± 0.019 | 0.017 ± 0.015 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.441 ± 0.172 | 0.796 ± 0.071 | 0.541 ± 0.160 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.372 ± 0.054 | 0.770 ± 0.039 | 0.472 ± 0.041 |
| 0.1 | None | Spectral signature | 0.096 ± 0.038 | 0.502 ± 0.025 | 0.013 ± 0.013 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9692, CA drop=+0.0034 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.502, 1024 shots: 0.661, 8192 shots: 0.706, None shots: 0.726 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

