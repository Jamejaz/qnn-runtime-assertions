# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9836 | 0.9987 | 0.9987 | 0.101 (0.048–0.150) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.416 | 0.562 | 0.075 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.277 | 0.392 | 0.025 |
| Spectral signature | 128 | 0.385 | 0.531 | 0.071 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.375 | 0.517 | 0.027 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.237 | 0.329 | 0.014 |
| Spectral signature | 1024 | 0.410 | 0.559 | 0.048 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.522 | 0.684 | 0.099 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.238 | 0.363 | 0.011 |
| Spectral signature | 8192 | 0.413 | 0.556 | 0.017 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | exact | 0.551 | 0.701 | 0.340 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.226 | 0.339 | 0.014 |
| Spectral signature | exact | 0.420 | 0.565 | 0.019 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.009 | 0.666 ± 0.116 | 0.100 ± 0.152 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.025 ± 0.008 | 0.550 ± 0.120 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.495 ± 0.063 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.029 ± 0.009 | 0.562 ± 0.125 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.016 ± 0.008 | 0.439 ± 0.043 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.463 ± 0.129 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.030 ± 0.008 | 0.603 ± 0.097 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.016 ± 0.007 | 0.425 ± 0.087 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.512 ± 0.131 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.034 ± 0.009 | 0.605 ± 0.072 | 0.100 ± 0.088 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.016 ± 0.008 | 0.444 ± 0.075 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.531 ± 0.112 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.124 ± 0.014 | 0.581 ± 0.043 | 0.063 ± 0.032 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.110 ± 0.048 | 0.561 ± 0.153 | 0.075 ± 0.063 |
| 0.05 | 128 | Spectral signature | 0.076 ± 0.038 | 0.526 ± 0.035 | 0.078 ± 0.034 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.100 ± 0.027 | 0.536 ± 0.101 | 0.016 ± 0.032 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.070 ± 0.017 | 0.423 ± 0.077 | 0.012 ± 0.013 |
| 0.05 | 1024 | Spectral signature | 0.044 ± 0.038 | 0.499 ± 0.064 | 0.031 ± 0.037 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.117 ± 0.038 | 0.593 ± 0.118 | 0.035 ± 0.032 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.062 ± 0.014 | 0.394 ± 0.079 | 0.004 ± 0.011 |
| 0.05 | 8192 | Spectral signature | 0.035 ± 0.021 | 0.494 ± 0.051 | 0.027 ± 0.013 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.135 ± 0.034 | 0.621 ± 0.070 | 0.090 ± 0.076 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.062 ± 0.017 | 0.406 ± 0.062 | 0.012 ± 0.022 |
| 0.05 | None | Spectral signature | 0.047 ± 0.041 | 0.493 ± 0.049 | 0.027 ± 0.033 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.220 ± 0.030 | 0.600 ± 0.061 | 0.093 ± 0.052 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.192 ± 0.034 | 0.578 ± 0.042 | 0.070 ± 0.029 |
| 0.1 | 128 | Spectral signature | 0.123 ± 0.035 | 0.518 ± 0.038 | 0.057 ± 0.027 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.239 ± 0.044 | 0.655 ± 0.097 | 0.096 ± 0.077 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.104 ± 0.011 | 0.391 ± 0.032 | 0.009 ± 0.008 |
| 0.1 | 1024 | Spectral signature | 0.133 ± 0.038 | 0.493 ± 0.034 | 0.043 ± 0.043 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.254 ± 0.064 | 0.655 ± 0.061 | 0.085 ± 0.111 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.097 ± 0.016 | 0.379 ± 0.051 | 0.013 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.130 ± 0.033 | 0.471 ± 0.027 | 0.033 ± 0.022 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.229 ± 0.075 | 0.645 ± 0.075 | 0.117 ± 0.173 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.097 ± 0.009 | 0.363 ± 0.053 | 0.007 ± 0.015 |
| 0.1 | None | Spectral signature | 0.153 ± 0.029 | 0.487 ± 0.027 | 0.031 ± 0.024 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0022 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.416, 1024 shots: 0.375, 8192 shots: 0.522, None shots: 0.551 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

