# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 1%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9863 | 0.9811 | 0.9972 | 0.107 (0.030–0.178) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.119 | 0.691 | 0.149 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.046 | 0.366 | 0.012 |
| Spectral signature | 128 | 0.032 | 0.494 | 0.036 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.140 | 0.775 | 0.113 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.020 | 0.314 | 0.000 |
| Spectral signature | 1024 | 0.026 | 0.513 | 0.024 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.146 | 0.793 | 0.121 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.016 | 0.334 | 0.000 |
| Spectral signature | 8192 | 0.026 | 0.535 | 0.016 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.147 | 0.791 | 0.141 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.015 | 0.337 | 0.000 |
| Spectral signature | exact | 0.013 | 0.539 | 0.008 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.007 | 0.695 ± 0.066 | 0.160 ± 0.167 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.028 ± 0.018 | 0.556 ± 0.261 | 0.080 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.558 ± 0.082 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.040 ± 0.006 | 0.700 ± 0.043 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.023 ± 0.016 | 0.534 ± 0.167 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.449 ± 0.142 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.049 ± 0.014 | 0.767 ± 0.109 | 0.100 ± 0.215 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.028 | 0.707 ± 0.210 | 0.140 ± 0.142 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.530 ± 0.193 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.044 ± 0.018 | 0.720 ± 0.189 | 0.100 ± 0.152 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.045 ± 0.010 | 0.743 ± 0.042 | 0.080 ± 0.162 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.540 ± 0.173 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.160 ± 0.033 | 0.710 ± 0.067 | 0.129 ± 0.070 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.134 ± 0.053 | 0.633 ± 0.172 | 0.118 ± 0.062 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.045 | 0.517 ± 0.036 | 0.051 ± 0.059 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.224 ± 0.031 | 0.811 ± 0.056 | 0.259 ± 0.113 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.188 ± 0.124 | 0.722 ± 0.287 | 0.239 ± 0.228 |
| 0.05 | 1024 | Spectral signature | 0.028 ± 0.025 | 0.504 ± 0.036 | 0.027 ± 0.028 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.272 ± 0.020 | 0.873 ± 0.022 | 0.341 ± 0.133 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.284 ± 0.015 | 0.889 ± 0.009 | 0.427 ± 0.098 |
| 0.05 | 8192 | Spectral signature | 0.028 ± 0.009 | 0.541 ± 0.036 | 0.024 ± 0.011 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.288 ± 0.019 | 0.897 ± 0.012 | 0.459 ± 0.191 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.306 ± 0.010 | 0.903 ± 0.013 | 0.514 ± 0.063 |
| 0.05 | None | Spectral signature | 0.022 ± 0.011 | 0.548 ± 0.032 | 0.012 ± 0.022 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.260 ± 0.013 | 0.696 ± 0.031 | 0.146 ± 0.062 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.159 ± 0.125 | 0.484 ± 0.230 | 0.033 ± 0.050 |
| 0.1 | 128 | Spectral signature | 0.121 ± 0.046 | 0.512 ± 0.044 | 0.044 ± 0.013 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.444 ± 0.034 | 0.868 ± 0.017 | 0.519 ± 0.153 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.452 ± 0.043 | 0.876 ± 0.021 | 0.517 ± 0.067 |
| 0.1 | 1024 | Spectral signature | 0.107 ± 0.032 | 0.556 ± 0.021 | 0.035 ± 0.026 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.544 ± 0.010 | 0.902 ± 0.007 | 0.644 ± 0.044 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.564 ± 0.033 | 0.907 ± 0.006 | 0.641 ± 0.038 |
| 0.1 | 8192 | Spectral signature | 0.117 ± 0.022 | 0.589 ± 0.024 | 0.035 ± 0.029 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.550 ± 0.061 | 0.904 ± 0.019 | 0.622 ± 0.150 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.574 ± 0.039 | 0.907 ± 0.017 | 0.652 ± 0.079 |
| 0.1 | None | Spectral signature | 0.123 ± 0.021 | 0.589 ± 0.023 | 0.030 ± 0.027 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9811, CA drop=-0.0029 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.119, 1024 shots: 0.140, 8192 shots: 0.146, None shots: 0.147 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

