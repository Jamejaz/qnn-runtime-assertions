# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9863 | 0.9832 | 0.9887 | 0.3126 | 0.900 (0.882–0.914) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.526 | 0.719 | 0.287 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.530 | 0.717 | 0.242 |
| Spectral signature | 128 | 0.412 | 0.584 | 0.140 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.580 | 0.753 | 0.156 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.585 | 0.799 | 0.377 |
| Spectral signature | 1024 | 0.427 | 0.610 | 0.293 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.650 | 0.828 | 0.388 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.582 | 0.824 | 0.448 |
| Spectral signature | 8192 | 0.426 | 0.609 | 0.315 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.611 | 0.781 | 0.214 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.577 | 0.831 | 0.449 |
| Spectral signature | exact | 0.424 | 0.607 | 0.324 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.034 ± 0.006 | 0.651 ± 0.114 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.013 | 0.615 ± 0.124 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.048 ± 0.089 | 0.603 ± 0.128 | 0.180 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.015 | 0.703 ± 0.121 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.034 ± 0.022 | 0.618 ± 0.242 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.547 ± 0.127 | 0.100 ± 0.088 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.049 ± 0.018 | 0.744 ± 0.063 | 0.080 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.015 | 0.656 ± 0.101 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.572 ± 0.156 | 0.120 ± 0.162 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.052 ± 0.017 | 0.700 ± 0.173 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.014 | 0.685 ± 0.110 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.609 ± 0.181 | 0.100 ± 0.176 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.151 ± 0.022 | 0.676 ± 0.050 | 0.133 ± 0.088 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.149 ± 0.034 | 0.659 ± 0.058 | 0.118 ± 0.069 |
| 0.05 | 128 | Spectral signature | 0.132 ± 0.022 | 0.591 ± 0.028 | 0.137 ± 0.046 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.171 ± 0.051 | 0.685 ± 0.101 | 0.086 ± 0.147 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.146 ± 0.062 | 0.642 ± 0.112 | 0.059 ± 0.062 |
| 0.05 | 1024 | Spectral signature | 0.164 ± 0.105 | 0.589 ± 0.048 | 0.141 ± 0.156 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.208 ± 0.035 | 0.758 ± 0.059 | 0.118 ± 0.121 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.160 ± 0.041 | 0.674 ± 0.049 | 0.031 ± 0.037 |
| 0.05 | 8192 | Spectral signature | 0.211 ± 0.118 | 0.616 ± 0.039 | 0.212 ± 0.193 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.213 ± 0.038 | 0.727 ± 0.067 | 0.039 ± 0.042 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.167 ± 0.033 | 0.700 ± 0.049 | 0.035 ± 0.032 |
| 0.05 | None | Spectral signature | 0.211 ± 0.118 | 0.626 ± 0.043 | 0.224 ± 0.171 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.255 ± 0.021 | 0.657 ± 0.036 | 0.111 ± 0.027 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.254 ± 0.037 | 0.662 ± 0.067 | 0.159 ± 0.122 |
| 0.1 | 128 | Spectral signature | 0.222 ± 0.050 | 0.598 ± 0.032 | 0.163 ± 0.047 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.332 ± 0.043 | 0.733 ± 0.051 | 0.183 ± 0.142 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.304 ± 0.025 | 0.721 ± 0.034 | 0.157 ± 0.035 |
| 0.1 | 1024 | Spectral signature | 0.295 ± 0.040 | 0.635 ± 0.039 | 0.293 ± 0.046 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.368 ± 0.055 | 0.776 ± 0.079 | 0.204 ± 0.187 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.322 ± 0.057 | 0.730 ± 0.062 | 0.181 ± 0.141 |
| 0.1 | 8192 | Spectral signature | 0.327 ± 0.045 | 0.635 ± 0.052 | 0.343 ± 0.049 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.395 ± 0.046 | 0.808 ± 0.040 | 0.311 ± 0.256 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.329 ± 0.045 | 0.733 ± 0.043 | 0.206 ± 0.146 |
| 0.1 | None | Spectral signature | 0.314 ± 0.046 | 0.647 ± 0.045 | 0.328 ± 0.048 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9887, CA drop=+0.0031 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.530, 1024 shots: 0.585, 8192 shots: 0.650, None shots: 0.611 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

