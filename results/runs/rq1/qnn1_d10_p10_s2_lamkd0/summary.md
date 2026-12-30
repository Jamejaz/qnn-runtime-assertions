# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9865 | 0.9984 | 0.9978 | 0.114 (0.050–0.175) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.544 | 0.721 | 0.177 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.547 | 0.725 | 0.162 |
| Spectral signature | 128 | 0.388 | 0.537 | 0.066 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.698 | 0.873 | 0.447 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.683 | 0.870 | 0.487 |
| Spectral signature | 1024 | 0.513 | 0.684 | 0.196 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.729 | 0.891 | 0.524 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.738 | 0.905 | 0.575 |
| Spectral signature | 8192 | 0.548 | 0.723 | 0.242 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.739 | 0.896 | 0.519 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.740 | 0.910 | 0.589 |
| Spectral signature | exact | 0.555 | 0.727 | 0.250 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.015 | 0.678 ± 0.158 | 0.100 ± 0.152 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.007 | 0.594 ± 0.076 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.089 | 0.522 ± 0.070 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.011 | 0.807 ± 0.115 | 0.240 ± 0.358 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.041 ± 0.007 | 0.738 ± 0.129 | 0.160 ± 0.312 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.429 ± 0.056 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.050 ± 0.008 | 0.741 ± 0.040 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.043 ± 0.004 | 0.777 ± 0.112 | 0.120 ± 0.204 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.393 ± 0.069 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.050 ± 0.016 | 0.793 ± 0.128 | 0.120 ± 0.269 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.046 ± 0.014 | 0.764 ± 0.124 | 0.100 ± 0.215 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.391 ± 0.092 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.141 ± 0.016 | 0.662 ± 0.072 | 0.137 ± 0.042 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.128 ± 0.016 | 0.615 ± 0.059 | 0.098 ± 0.075 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.026 | 0.525 ± 0.052 | 0.047 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.177 ± 0.030 | 0.718 ± 0.042 | 0.161 ± 0.068 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.166 ± 0.010 | 0.712 ± 0.072 | 0.149 ± 0.098 |
| 0.05 | 1024 | Spectral signature | 0.022 ± 0.022 | 0.462 ± 0.027 | 0.020 ± 0.017 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.218 ± 0.054 | 0.760 ± 0.059 | 0.098 ± 0.062 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.189 ± 0.031 | 0.762 ± 0.047 | 0.149 ± 0.082 |
| 0.05 | 8192 | Spectral signature | 0.035 ± 0.009 | 0.428 ± 0.051 | 0.024 ± 0.027 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.199 ± 0.035 | 0.752 ± 0.067 | 0.098 ± 0.017 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.189 ± 0.018 | 0.750 ± 0.064 | 0.098 ± 0.071 |
| 0.05 | None | Spectral signature | 0.022 ± 0.017 | 0.426 ± 0.054 | 0.016 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.239 ± 0.025 | 0.641 ± 0.042 | 0.109 ± 0.052 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.226 ± 0.022 | 0.624 ± 0.053 | 0.098 ± 0.064 |
| 0.1 | 128 | Spectral signature | 0.132 ± 0.027 | 0.516 ± 0.054 | 0.054 ± 0.036 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.343 ± 0.058 | 0.764 ± 0.053 | 0.241 ± 0.112 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.351 ± 0.038 | 0.778 ± 0.062 | 0.278 ± 0.126 |
| 0.1 | 1024 | Spectral signature | 0.197 ± 0.124 | 0.579 ± 0.111 | 0.124 ± 0.124 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.382 ± 0.058 | 0.800 ± 0.041 | 0.215 ± 0.081 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.389 ± 0.035 | 0.805 ± 0.048 | 0.302 ± 0.102 |
| 0.1 | 8192 | Spectral signature | 0.207 ± 0.079 | 0.573 ± 0.102 | 0.124 ± 0.081 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.369 ± 0.024 | 0.789 ± 0.031 | 0.243 ± 0.081 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.381 ± 0.019 | 0.804 ± 0.020 | 0.280 ± 0.073 |
| 0.1 | None | Spectral signature | 0.197 ± 0.131 | 0.563 ± 0.148 | 0.117 ± 0.114 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9984, CA drop=+0.0000 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.547, 1024 shots: 0.698, 8192 shots: 0.738, None shots: 0.740 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

