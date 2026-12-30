# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9851 | 0.9786 | 0.9953 | 0.2452 | 0.901 (0.857–0.940) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 128 | 0.488 | 0.679 | 0.215 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 128 | 0.472 | 0.637 | 0.171 |
| Spectral signature | 128 | 0.445 | 0.612 | 0.160 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.572 | 0.748 | 0.211 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.576 | 0.729 | 0.427 |
| Spectral signature | 1024 | 0.536 | 0.728 | 0.398 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.667 | 0.804 | 0.566 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.633 | 0.771 | 0.525 |
| Spectral signature | 8192 | 0.567 | 0.767 | 0.470 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.668 | 0.808 | 0.575 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.638 | 0.778 | 0.538 |
| Spectral signature | exact | 0.567 | 0.769 | 0.473 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.032 ± 0.008 | 0.617 ± 0.050 | 0.120 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.026 ± 0.005 | 0.503 ± 0.097 | 0.100 ± 0.088 |
| 0.01 | 128 | Spectral signature | 0.048 ± 0.089 | 0.534 ± 0.089 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.036 ± 0.009 | 0.672 ± 0.056 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.030 ± 0.004 | 0.622 ± 0.037 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.535 ± 0.054 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.040 ± 0.012 | 0.660 ± 0.088 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.035 ± 0.002 | 0.597 ± 0.055 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.562 ± 0.079 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.038 ± 0.009 | 0.640 ± 0.098 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.036 ± 0.003 | 0.591 ± 0.064 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.566 ± 0.100 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.131 ± 0.019 | 0.622 ± 0.068 | 0.106 ± 0.092 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.101 ± 0.013 | 0.541 ± 0.064 | 0.063 ± 0.070 |
| 0.05 | 128 | Spectral signature | 0.050 ± 0.035 | 0.521 ± 0.047 | 0.039 ± 0.046 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.170 ± 0.046 | 0.690 ± 0.103 | 0.071 ± 0.047 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.128 ± 0.047 | 0.585 ± 0.084 | 0.090 ± 0.145 |
| 0.05 | 1024 | Spectral signature | 0.031 ± 0.014 | 0.504 ± 0.040 | 0.027 ± 0.033 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.172 ± 0.034 | 0.683 ± 0.054 | 0.055 ± 0.113 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.110 ± 0.019 | 0.578 ± 0.050 | 0.012 ± 0.022 |
| 0.05 | 8192 | Spectral signature | 0.013 ± 0.009 | 0.522 ± 0.035 | 0.004 ± 0.011 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.182 ± 0.037 | 0.698 ± 0.046 | 0.016 ± 0.027 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.108 ± 0.023 | 0.583 ± 0.054 | 0.020 ± 0.017 |
| 0.05 | None | Spectral signature | 0.016 ± 0.014 | 0.522 ± 0.023 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.219 ± 0.018 | 0.606 ± 0.044 | 0.077 ± 0.022 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.206 ± 0.036 | 0.569 ± 0.044 | 0.077 ± 0.045 |
| 0.1 | 128 | Spectral signature | 0.138 ± 0.043 | 0.522 ± 0.049 | 0.072 ± 0.062 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.291 ± 0.052 | 0.695 ± 0.043 | 0.092 ± 0.061 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.230 ± 0.075 | 0.600 ± 0.072 | 0.130 ± 0.140 |
| 0.1 | 1024 | Spectral signature | 0.117 ± 0.056 | 0.517 ± 0.050 | 0.022 ± 0.017 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.320 ± 0.034 | 0.722 ± 0.035 | 0.084 ± 0.047 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.238 ± 0.052 | 0.608 ± 0.053 | 0.125 ± 0.152 |
| 0.1 | 8192 | Spectral signature | 0.088 ± 0.030 | 0.533 ± 0.036 | 0.018 ± 0.018 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.440 ± 0.226 | 0.799 ± 0.125 | 0.325 ± 0.440 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.243 ± 0.040 | 0.614 ± 0.051 | 0.191 ± 0.088 |
| 0.1 | None | Spectral signature | 0.097 ± 0.030 | 0.538 ± 0.028 | 0.015 ± 0.013 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9953, CA drop=+0.0065 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.488, 1024 shots: 0.576, 8192 shots: 0.667, None shots: 0.668 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

