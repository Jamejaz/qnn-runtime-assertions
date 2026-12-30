# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9844 | 0.9984 | 0.9688 | 0.499 (0.419–0.576) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.443 | 0.633 | 0.147 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.401 | 0.592 | 0.098 |
| Spectral signature | 128 | 0.356 | 0.507 | 0.051 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.682 | 0.851 | 0.252 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.430 | 0.624 | 0.146 |
| Spectral signature | 1024 | 0.384 | 0.529 | 0.036 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.813 | 0.946 | 0.781 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.466 | 0.664 | 0.198 |
| Spectral signature | 8192 | 0.390 | 0.540 | 0.036 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 0.787 | 0.931 | 0.709 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.462 | 0.668 | 0.182 |
| Spectral signature | exact | 0.401 | 0.547 | 0.032 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.037 ± 0.007 | 0.691 ± 0.088 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.013 | 0.615 ± 0.184 | 0.080 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.516 ± 0.104 | 0.100 ± 0.088 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.013 | 0.764 ± 0.057 | 0.140 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.017 ± 0.011 | 0.460 ± 0.186 | 0.040 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.567 ± 0.110 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.045 ± 0.012 | 0.772 ± 0.113 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.004 ± 0.008 | 0.329 ± 0.095 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.563 ± 0.121 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.046 ± 0.003 | 0.778 ± 0.029 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.006 ± 0.008 | 0.339 ± 0.109 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.571 ± 0.134 | 0.060 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.144 ± 0.013 | 0.672 ± 0.080 | 0.133 ± 0.053 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.114 ± 0.037 | 0.566 ± 0.143 | 0.063 ± 0.068 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.056 | 0.482 ± 0.077 | 0.035 ± 0.050 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.198 ± 0.042 | 0.751 ± 0.060 | 0.188 ± 0.074 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.104 ± 0.048 | 0.543 ± 0.179 | 0.086 ± 0.087 |
| 0.05 | 1024 | Spectral signature | 0.079 ± 0.031 | 0.573 ± 0.039 | 0.075 ± 0.040 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.183 ± 0.034 | 0.748 ± 0.062 | 0.141 ± 0.163 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.028 ± 0.009 | 0.333 ± 0.042 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.107 ± 0.042 | 0.590 ± 0.032 | 0.086 ± 0.059 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.191 ± 0.014 | 0.767 ± 0.032 | 0.067 ± 0.070 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.030 ± 0.007 | 0.330 ± 0.038 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.117 ± 0.036 | 0.602 ± 0.031 | 0.082 ± 0.076 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.254 ± 0.053 | 0.663 ± 0.075 | 0.152 ± 0.058 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.190 ± 0.064 | 0.563 ± 0.097 | 0.096 ± 0.068 |
| 0.1 | 128 | Spectral signature | 0.159 ± 0.048 | 0.543 ± 0.028 | 0.059 ± 0.015 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.323 ± 0.094 | 0.749 ± 0.093 | 0.187 ± 0.069 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.243 ± 0.023 | 0.648 ± 0.025 | 0.144 ± 0.066 |
| 0.1 | 1024 | Spectral signature | 0.144 ± 0.047 | 0.571 ± 0.046 | 0.048 ± 0.030 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.430 ± 0.036 | 0.864 ± 0.039 | 0.311 ± 0.144 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.180 ± 0.116 | 0.548 ± 0.191 | 0.131 ± 0.109 |
| 0.1 | 8192 | Spectral signature | 0.181 ± 0.046 | 0.592 ± 0.034 | 0.067 ± 0.038 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.408 ± 0.075 | 0.847 ± 0.059 | 0.200 ± 0.122 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.140 ± 0.156 | 0.468 ± 0.282 | 0.056 ± 0.096 |
| 0.1 | None | Spectral signature | 0.176 ± 0.039 | 0.600 ± 0.031 | 0.074 ± 0.041 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9984, CA drop=+0.0029 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.443, 1024 shots: 0.682, 8192 shots: 0.813, None shots: 0.787 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

