# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9810 | 0.9865 | 0.2033 | 0.900 (0.879–0.917) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.475 | 0.673 | 0.192 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.449 | 0.608 | 0.115 |
| Spectral signature | 128 | 0.379 | 0.541 | 0.089 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.627 | 0.785 | 0.467 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.447 | 0.623 | 0.160 |
| Spectral signature | 1024 | 0.393 | 0.561 | 0.139 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.678 | 0.816 | 0.567 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.594 | 0.773 | 0.477 |
| Spectral signature | 8192 | 0.406 | 0.570 | 0.143 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 0.683 | 0.814 | 0.583 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.595 | 0.782 | 0.506 |
| Spectral signature | exact | 0.409 | 0.573 | 0.148 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.009 | 0.666 ± 0.087 | 0.160 ± 0.142 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.029 ± 0.004 | 0.597 ± 0.096 | 0.020 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.467 ± 0.086 | 0.080 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.039 ± 0.010 | 0.683 ± 0.061 | 0.140 ± 0.242 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.031 ± 0.011 | 0.645 ± 0.093 | 0.120 ± 0.162 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.472 ± 0.112 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.047 ± 0.004 | 0.724 ± 0.040 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.032 ± 0.013 | 0.657 ± 0.085 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.472 ± 0.114 | 0.060 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.044 ± 0.008 | 0.711 ± 0.037 | 0.060 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.034 ± 0.012 | 0.654 ± 0.062 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.471 ± 0.090 | 0.060 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.128 ± 0.014 | 0.605 ± 0.038 | 0.137 ± 0.113 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.120 ± 0.021 | 0.562 ± 0.069 | 0.047 ± 0.050 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.017 | 0.500 ± 0.055 | 0.059 ± 0.017 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.153 ± 0.025 | 0.677 ± 0.059 | 0.102 ± 0.085 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.133 ± 0.037 | 0.586 ± 0.094 | 0.055 ± 0.061 |
| 0.05 | 1024 | Spectral signature | 0.098 ± 0.047 | 0.525 ± 0.050 | 0.075 ± 0.032 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.180 ± 0.031 | 0.723 ± 0.037 | 0.071 ± 0.041 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.153 ± 0.033 | 0.639 ± 0.069 | 0.051 ± 0.028 |
| 0.05 | 8192 | Spectral signature | 0.113 ± 0.051 | 0.522 ± 0.063 | 0.122 ± 0.063 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.195 ± 0.032 | 0.742 ± 0.047 | 0.090 ± 0.074 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.163 ± 0.026 | 0.660 ± 0.059 | 0.063 ± 0.040 |
| 0.05 | None | Spectral signature | 0.104 ± 0.047 | 0.518 ± 0.048 | 0.122 ± 0.065 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.237 ± 0.051 | 0.629 ± 0.086 | 0.111 ± 0.064 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.219 ± 0.056 | 0.584 ± 0.088 | 0.083 ± 0.024 |
| 0.1 | 128 | Spectral signature | 0.153 ± 0.041 | 0.531 ± 0.027 | 0.061 ± 0.029 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.304 ± 0.039 | 0.729 ± 0.044 | 0.183 ± 0.076 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.235 ± 0.073 | 0.630 ± 0.078 | 0.065 ± 0.069 |
| 0.1 | 1024 | Spectral signature | 0.166 ± 0.047 | 0.527 ± 0.052 | 0.107 ± 0.059 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.349 ± 0.068 | 0.778 ± 0.064 | 0.187 ± 0.130 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.287 ± 0.063 | 0.701 ± 0.062 | 0.089 ± 0.057 |
| 0.1 | 8192 | Spectral signature | 0.153 ± 0.050 | 0.505 ± 0.056 | 0.117 ± 0.052 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.339 ± 0.059 | 0.781 ± 0.048 | 0.119 ± 0.079 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.288 ± 0.063 | 0.702 ± 0.059 | 0.085 ± 0.062 |
| 0.1 | None | Spectral signature | 0.151 ± 0.037 | 0.508 ± 0.047 | 0.131 ± 0.038 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9865, CA drop=+0.0063 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.475, 1024 shots: 0.627, 8192 shots: 0.678, None shots: 0.683 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

