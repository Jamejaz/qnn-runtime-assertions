# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9815 | 0.9959 | 0.8524 | 0.752 (0.693–0.788) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.437 | 0.589 | 0.080 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.423 | 0.604 | 0.175 |
| Spectral signature | 128 | 0.349 | 0.492 | 0.049 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.496 | 0.626 | 0.369 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.509 | 0.688 | 0.363 |
| Spectral signature | 1024 | 0.288 | 0.423 | 0.020 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.519 | 0.611 | 0.391 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.519 | 0.602 | 0.392 |
| Spectral signature | 8192 | 0.287 | 0.426 | 0.019 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.523 | 0.606 | 0.396 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | exact | 0.525 | 0.694 | 0.398 |
| Spectral signature | exact | 0.289 | 0.425 | 0.018 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.004 | 0.617 ± 0.072 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.004 | 0.629 ± 0.070 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.519 ± 0.139 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.035 ± 0.008 | 0.704 ± 0.075 | 0.120 ± 0.269 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.031 ± 0.019 | 0.594 ± 0.225 | 0.140 ± 0.208 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.456 ± 0.105 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.042 ± 0.010 | 0.723 ± 0.110 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.026 ± 0.023 | 0.542 ± 0.218 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.440 ± 0.080 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.044 ± 0.011 | 0.708 ± 0.068 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.024 ± 0.011 | 0.531 ± 0.117 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.428 ± 0.093 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.130 ± 0.014 | 0.635 ± 0.060 | 0.055 ± 0.056 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.116 ± 0.017 | 0.574 ± 0.081 | 0.094 ± 0.088 |
| 0.05 | 128 | Spectral signature | 0.041 ± 0.030 | 0.443 ± 0.030 | 0.031 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.161 ± 0.026 | 0.702 ± 0.077 | 0.125 ± 0.085 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.122 ± 0.054 | 0.578 ± 0.148 | 0.078 ± 0.180 |
| 0.05 | 1024 | Spectral signature | 0.016 ± 0.014 | 0.422 ± 0.021 | 0.008 ± 0.013 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.204 ± 0.020 | 0.796 ± 0.029 | 0.122 ± 0.053 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.161 ± 0.062 | 0.696 ± 0.141 | 0.125 ± 0.131 |
| 0.05 | 8192 | Spectral signature | 0.016 ± 0.020 | 0.397 ± 0.031 | 0.008 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.211 ± 0.016 | 0.794 ± 0.040 | 0.157 ± 0.052 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.160 ± 0.078 | 0.639 ± 0.180 | 0.149 ± 0.194 |
| 0.05 | None | Spectral signature | 0.009 ± 0.017 | 0.388 ± 0.040 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.228 ± 0.032 | 0.591 ± 0.064 | 0.092 ± 0.035 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.204 ± 0.027 | 0.564 ± 0.062 | 0.055 ± 0.042 |
| 0.1 | 128 | Spectral signature | 0.091 ± 0.027 | 0.460 ± 0.031 | 0.022 ± 0.025 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.292 ± 0.031 | 0.696 ± 0.043 | 0.101 ± 0.078 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.283 ± 0.085 | 0.676 ± 0.137 | 0.187 ± 0.169 |
| 0.1 | 1024 | Spectral signature | 0.063 ± 0.027 | 0.406 ± 0.026 | 0.013 ± 0.017 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.354 ± 0.040 | 0.705 ± 0.062 | 0.240 ± 0.223 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.341 ± 0.066 | 0.681 ± 0.043 | 0.330 ± 0.106 |
| 0.1 | 8192 | Spectral signature | 0.044 ± 0.020 | 0.397 ± 0.012 | 0.006 ± 0.006 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.362 ± 0.019 | 0.745 ± 0.088 | 0.194 ± 0.153 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.338 ± 0.046 | 0.691 ± 0.058 | 0.327 ± 0.084 |
| 0.1 | None | Spectral signature | 0.038 ± 0.017 | 0.395 ± 0.010 | 0.002 ± 0.005 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9959, CA drop=+0.0019 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.437, 1024 shots: 0.509, 8192 shots: 0.519, None shots: 0.525 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

