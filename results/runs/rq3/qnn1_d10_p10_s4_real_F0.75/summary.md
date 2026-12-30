# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9827 | 0.9943 | 0.7853 | 0.750 (0.711–0.794) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.563 | 0.762 | 0.227 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.578 | 0.763 | 0.236 |
| Spectral signature | 128 | 0.418 | 0.576 | 0.106 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.648 | 0.863 | 0.555 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.683 | 0.870 | 0.510 |
| Spectral signature | 1024 | 0.478 | 0.658 | 0.251 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.733 | 0.900 | 0.636 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.707 | 0.897 | 0.598 |
| Spectral signature | 8192 | 0.495 | 0.681 | 0.289 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.739 | 0.909 | 0.657 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.703 | 0.901 | 0.608 |
| Spectral signature | exact | 0.494 | 0.685 | 0.299 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.005 | 0.646 ± 0.084 | 0.080 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.003 | 0.630 ± 0.091 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.503 ± 0.017 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.048 ± 0.010 | 0.767 ± 0.091 | 0.120 ± 0.204 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.047 ± 0.007 | 0.718 ± 0.041 | 0.060 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.460 ± 0.142 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.049 ± 0.015 | 0.747 ± 0.100 | 0.080 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.031 ± 0.014 | 0.630 ± 0.131 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.498 ± 0.068 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.059 ± 0.007 | 0.776 ± 0.052 | 0.060 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.029 ± 0.016 | 0.636 ± 0.116 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.533 ± 0.062 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.152 ± 0.046 | 0.677 ± 0.107 | 0.161 ± 0.151 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.161 ± 0.044 | 0.678 ± 0.094 | 0.149 ± 0.068 |
| 0.05 | 128 | Spectral signature | 0.060 ± 0.061 | 0.511 ± 0.106 | 0.063 ± 0.076 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.207 ± 0.053 | 0.787 ± 0.096 | 0.184 ± 0.111 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.194 ± 0.015 | 0.753 ± 0.032 | 0.176 ± 0.049 |
| 0.05 | 1024 | Spectral signature | 0.135 ± 0.022 | 0.617 ± 0.039 | 0.114 ± 0.020 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.223 ± 0.036 | 0.779 ± 0.068 | 0.145 ± 0.103 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.150 ± 0.084 | 0.644 ± 0.155 | 0.094 ± 0.072 |
| 0.05 | 8192 | Spectral signature | 0.104 ± 0.033 | 0.613 ± 0.058 | 0.078 ± 0.064 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.226 ± 0.019 | 0.796 ± 0.017 | 0.169 ± 0.059 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.127 ± 0.075 | 0.604 ± 0.155 | 0.086 ± 0.053 |
| 0.05 | None | Spectral signature | 0.123 ± 0.051 | 0.628 ± 0.072 | 0.110 ± 0.074 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.270 ± 0.045 | 0.687 ± 0.073 | 0.139 ± 0.075 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.268 ± 0.027 | 0.686 ± 0.026 | 0.131 ± 0.088 |
| 0.1 | 128 | Spectral signature | 0.185 ± 0.079 | 0.566 ± 0.048 | 0.109 ± 0.080 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.375 ± 0.047 | 0.803 ± 0.052 | 0.381 ± 0.062 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.365 ± 0.079 | 0.791 ± 0.079 | 0.300 ± 0.124 |
| 0.1 | 1024 | Spectral signature | 0.264 ± 0.023 | 0.670 ± 0.046 | 0.198 ± 0.052 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.503 ± 0.149 | 0.883 ± 0.054 | 0.581 ± 0.192 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.380 ± 0.192 | 0.772 ± 0.113 | 0.313 ± 0.251 |
| 0.1 | 8192 | Spectral signature | 0.274 ± 0.040 | 0.659 ± 0.062 | 0.202 ± 0.038 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.565 ± 0.128 | 0.910 ± 0.054 | 0.630 ± 0.145 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.534 ± 0.219 | 0.858 ± 0.129 | 0.504 ± 0.285 |
| 0.1 | None | Spectral signature | 0.292 ± 0.043 | 0.669 ± 0.047 | 0.213 ± 0.035 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9943, CA drop=+0.0031 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.578, 1024 shots: 0.683, 8192 shots: 0.733, None shots: 0.739 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

