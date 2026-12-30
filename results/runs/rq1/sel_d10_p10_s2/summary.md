# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9851 | 0.9832 | 0.9987 | 0.9987 | 0.048 (0.006–0.097) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 128 | 0.572 | 0.769 | 0.301 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.570 | 0.760 | 0.220 |
| Spectral signature | 128 | 0.391 | 0.545 | 0.079 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.778 | 0.908 | 0.710 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.789 | 0.927 | 0.709 |
| Spectral signature | 1024 | 0.501 | 0.669 | 0.191 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.850 | 0.956 | 0.828 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.836 | 0.948 | 0.798 |
| Spectral signature | 8192 | 0.531 | 0.708 | 0.231 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.854 | 0.957 | 0.834 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.850 | 0.955 | 0.824 |
| Spectral signature | exact | 0.540 | 0.716 | 0.234 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.017 | 0.700 ± 0.147 | 0.140 ± 0.188 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.009 | 0.566 ± 0.128 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.475 ± 0.099 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.048 ± 0.009 | 0.782 ± 0.049 | 0.140 ± 0.142 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.031 ± 0.007 | 0.651 ± 0.062 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.518 ± 0.071 | 0.140 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.056 ± 0.006 | 0.774 ± 0.031 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.031 ± 0.006 | 0.634 ± 0.048 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.048 ± 0.054 | 0.581 ± 0.050 | 0.160 ± 0.142 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.065 ± 0.007 | 0.799 ± 0.032 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.032 ± 0.004 | 0.630 ± 0.037 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.572 ± 0.046 | 0.160 ± 0.142 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.158 ± 0.026 | 0.691 ± 0.074 | 0.157 ± 0.157 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.126 ± 0.036 | 0.601 ± 0.086 | 0.078 ± 0.069 |
| 0.05 | 128 | Spectral signature | 0.047 ± 0.046 | 0.499 ± 0.038 | 0.024 ± 0.032 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.218 ± 0.033 | 0.802 ± 0.056 | 0.173 ± 0.129 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.137 ± 0.064 | 0.650 ± 0.132 | 0.027 ± 0.033 |
| 0.05 | 1024 | Spectral signature | 0.088 ± 0.045 | 0.584 ± 0.037 | 0.078 ± 0.024 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.242 ± 0.026 | 0.809 ± 0.025 | 0.067 ± 0.044 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.156 ± 0.024 | 0.654 ± 0.042 | 0.008 ± 0.013 |
| 0.05 | 8192 | Spectral signature | 0.079 ± 0.020 | 0.575 ± 0.072 | 0.075 ± 0.036 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.234 ± 0.038 | 0.801 ± 0.075 | 0.051 ± 0.044 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.152 ± 0.023 | 0.647 ± 0.038 | 0.008 ± 0.013 |
| 0.05 | None | Spectral signature | 0.094 ± 0.048 | 0.582 ± 0.064 | 0.082 ± 0.040 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.315 ± 0.060 | 0.746 ± 0.064 | 0.200 ± 0.144 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.249 ± 0.043 | 0.661 ± 0.060 | 0.087 ± 0.025 |
| 0.1 | 128 | Spectral signature | 0.127 ± 0.018 | 0.523 ± 0.029 | 0.061 ± 0.022 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.414 ± 0.120 | 0.834 ± 0.089 | 0.363 ± 0.275 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.308 ± 0.009 | 0.757 ± 0.019 | 0.076 ± 0.027 |
| 0.1 | 1024 | Spectral signature | 0.215 ± 0.029 | 0.623 ± 0.031 | 0.130 ± 0.037 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.621 ± 0.186 | 0.908 ± 0.047 | 0.548 ± 0.414 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.343 ± 0.055 | 0.762 ± 0.068 | 0.081 ± 0.086 |
| 0.1 | 8192 | Spectral signature | 0.230 ± 0.056 | 0.665 ± 0.055 | 0.161 ± 0.071 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.730 ± 0.043 | 0.928 ± 0.018 | 0.787 ± 0.041 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.326 ± 0.023 | 0.738 ± 0.035 | 0.022 ± 0.024 |
| 0.1 | None | Spectral signature | 0.240 ± 0.056 | 0.675 ± 0.047 | 0.170 ± 0.082 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0019 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.572, 1024 shots: 0.789, 8192 shots: 0.850, None shots: 0.854 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

