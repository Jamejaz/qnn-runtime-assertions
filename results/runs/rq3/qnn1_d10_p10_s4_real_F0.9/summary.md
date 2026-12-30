# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9757 | 0.9871 | 0.0494 | 0.900 (0.888–0.912) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.576 | 0.748 | 0.158 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.580 | 0.761 | 0.216 |
| Spectral signature | 128 | 0.376 | 0.527 | 0.072 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.693 | 0.856 | 0.326 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.691 | 0.857 | 0.340 |
| Spectral signature | 1024 | 0.403 | 0.570 | 0.104 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.716 | 0.882 | 0.525 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.716 | 0.884 | 0.427 |
| Spectral signature | 8192 | 0.395 | 0.571 | 0.126 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.719 | 0.883 | 0.560 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.714 | 0.885 | 0.427 |
| Spectral signature | exact | 0.398 | 0.575 | 0.123 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.049 ± 0.010 | 0.781 ± 0.085 | 0.120 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.047 ± 0.012 | 0.767 ± 0.054 | 0.160 ± 0.142 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.595 ± 0.148 | 0.140 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.012 | 0.773 ± 0.098 | 0.160 ± 0.167 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.045 ± 0.013 | 0.803 ± 0.107 | 0.180 ± 0.269 |
| 0.01 | 1024 | Spectral signature | 0.064 ± 0.109 | 0.650 ± 0.173 | 0.160 ± 0.226 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.065 ± 0.010 | 0.834 ± 0.063 | 0.160 ± 0.142 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.045 ± 0.005 | 0.824 ± 0.066 | 0.140 ± 0.208 |
| 0.01 | 8192 | Spectral signature | 0.112 ± 0.166 | 0.649 ± 0.159 | 0.280 ± 0.239 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.067 ± 0.007 | 0.825 ± 0.096 | 0.120 ± 0.269 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.050 ± 0.004 | 0.818 ± 0.082 | 0.120 ± 0.136 |
| 0.01 | None | Spectral signature | 0.112 ± 0.151 | 0.644 ± 0.167 | 0.260 ± 0.257 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.174 ± 0.017 | 0.749 ± 0.036 | 0.180 ± 0.070 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.176 ± 0.019 | 0.761 ± 0.041 | 0.188 ± 0.125 |
| 0.05 | 128 | Spectral signature | 0.126 ± 0.060 | 0.595 ± 0.089 | 0.133 ± 0.078 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.234 ± 0.047 | 0.801 ± 0.084 | 0.239 ± 0.134 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.192 ± 0.016 | 0.825 ± 0.045 | 0.173 ± 0.137 |
| 0.05 | 1024 | Spectral signature | 0.173 ± 0.066 | 0.640 ± 0.078 | 0.180 ± 0.083 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.261 ± 0.029 | 0.851 ± 0.034 | 0.259 ± 0.123 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.210 ± 0.007 | 0.837 ± 0.027 | 0.149 ± 0.066 |
| 0.05 | 8192 | Spectral signature | 0.189 ± 0.041 | 0.645 ± 0.051 | 0.204 ± 0.061 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.269 ± 0.023 | 0.840 ± 0.033 | 0.220 ± 0.096 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.215 ± 0.011 | 0.835 ± 0.019 | 0.169 ± 0.101 |
| 0.05 | None | Spectral signature | 0.195 ± 0.041 | 0.650 ± 0.053 | 0.220 ± 0.058 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.300 ± 0.030 | 0.747 ± 0.033 | 0.213 ± 0.049 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.298 ± 0.025 | 0.747 ± 0.032 | 0.207 ± 0.033 |
| 0.1 | 128 | Spectral signature | 0.207 ± 0.028 | 0.591 ± 0.023 | 0.130 ± 0.049 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.422 ± 0.047 | 0.841 ± 0.033 | 0.330 ± 0.141 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.358 ± 0.020 | 0.836 ± 0.016 | 0.226 ± 0.117 |
| 0.1 | 1024 | Spectral signature | 0.231 ± 0.041 | 0.609 ± 0.018 | 0.163 ± 0.034 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.438 ± 0.030 | 0.848 ± 0.016 | 0.398 ± 0.128 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.383 ± 0.020 | 0.848 ± 0.008 | 0.213 ± 0.089 |
| 0.1 | 8192 | Spectral signature | 0.250 ± 0.033 | 0.626 ± 0.025 | 0.219 ± 0.032 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.433 ± 0.023 | 0.842 ± 0.026 | 0.343 ± 0.070 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.385 ± 0.011 | 0.846 ± 0.007 | 0.152 ± 0.068 |
| 0.1 | None | Spectral signature | 0.252 ± 0.050 | 0.626 ± 0.028 | 0.222 ± 0.049 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9871, CA drop=+0.0101 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.580, 1024 shots: 0.693, 8192 shots: 0.716, None shots: 0.719 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

