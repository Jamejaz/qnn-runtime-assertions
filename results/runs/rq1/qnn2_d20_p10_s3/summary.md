# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-20, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9877 | 0.9904 | 1.0000 | 0.9950 | 0.063 (0.027–0.095) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.620 | 0.809 | 0.285 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.608 | 0.808 | 0.337 |
| Spectral signature | 128 | 0.455 | 0.619 | 0.121 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.813 | 0.958 | 0.773 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.740 | 0.922 | 0.627 |
| Spectral signature | 1024 | 0.552 | 0.732 | 0.214 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.888 | 0.981 | 0.900 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.776 | 0.947 | 0.704 |
| Spectral signature | 8192 | 0.585 | 0.770 | 0.268 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.898 | 0.983 | 0.912 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.779 | 0.950 | 0.733 |
| Spectral signature | exact | 0.591 | 0.775 | 0.274 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.006 | 0.694 ± 0.111 | 0.120 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.013 | 0.658 ± 0.130 | 0.220 ± 0.184 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.597 ± 0.085 | 0.140 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.037 ± 0.004 | 0.758 ± 0.048 | 0.160 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.012 ± 0.015 | 0.404 ± 0.288 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.128 ± 0.089 | 0.790 ± 0.114 | 0.340 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.036 ± 0.019 | 0.737 ± 0.184 | 0.160 ± 0.142 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.012 ± 0.012 | 0.418 ± 0.279 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.208 ± 0.089 | 0.862 ± 0.065 | 0.440 ± 0.167 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.025 ± 0.018 | 0.651 ± 0.201 | 0.120 ± 0.222 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.001 ± 0.003 | 0.167 ± 0.045 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.208 ± 0.089 | 0.865 ± 0.077 | 0.460 ± 0.142 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.167 ± 0.020 | 0.710 ± 0.041 | 0.136 ± 0.100 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.149 ± 0.019 | 0.691 ± 0.076 | 0.133 ± 0.108 |
| 0.05 | 128 | Spectral signature | 0.180 ± 0.082 | 0.678 ± 0.063 | 0.184 ± 0.085 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.206 ± 0.050 | 0.839 ± 0.050 | 0.247 ± 0.134 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.051 ± 0.030 | 0.418 ± 0.186 | 0.004 ± 0.011 |
| 0.05 | 1024 | Spectral signature | 0.384 ± 0.045 | 0.848 ± 0.033 | 0.463 ± 0.095 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.208 ± 0.060 | 0.833 ± 0.048 | 0.208 ± 0.115 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.038 ± 0.022 | 0.485 ± 0.020 | 0.004 ± 0.011 |
| 0.05 | 8192 | Spectral signature | 0.438 ± 0.051 | 0.883 ± 0.023 | 0.541 ± 0.072 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.153 ± 0.115 | 0.681 ± 0.242 | 0.090 ± 0.143 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.038 ± 0.023 | 0.447 ± 0.199 | 0.004 ± 0.011 |
| 0.05 | None | Spectral signature | 0.454 ± 0.056 | 0.886 ± 0.020 | 0.565 ± 0.085 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.295 ± 0.043 | 0.739 ± 0.050 | 0.170 ± 0.075 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.291 ± 0.041 | 0.731 ± 0.074 | 0.183 ± 0.087 |
| 0.1 | 128 | Spectral signature | 0.279 ± 0.036 | 0.666 ± 0.040 | 0.185 ± 0.063 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.437 ± 0.028 | 0.889 ± 0.026 | 0.415 ± 0.046 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.241 ± 0.193 | 0.688 ± 0.311 | 0.215 ± 0.251 |
| 0.1 | 1024 | Spectral signature | 0.470 ± 0.026 | 0.832 ± 0.021 | 0.452 ± 0.038 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.451 ± 0.058 | 0.899 ± 0.026 | 0.376 ± 0.146 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.101 ± 0.165 | 0.477 ± 0.310 | 0.115 ± 0.312 |
| 0.1 | 8192 | Spectral signature | 0.530 ± 0.047 | 0.888 ± 0.020 | 0.561 ± 0.070 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.439 ± 0.095 | 0.874 ± 0.085 | 0.322 ± 0.200 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.104 ± 0.166 | 0.500 ± 0.292 | 0.115 ± 0.312 |
| 0.1 | None | Spectral signature | 0.541 ± 0.038 | 0.890 ± 0.018 | 0.556 ± 0.058 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0026 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.620, 1024 shots: 0.813, 8192 shots: 0.888, None shots: 0.898 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

