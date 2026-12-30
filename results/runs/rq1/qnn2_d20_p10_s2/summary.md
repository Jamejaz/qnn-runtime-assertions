# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-20, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9887 | 0.9892 | 0.9987 | 0.9987 | 0.145 (0.101–0.198) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.613 | 0.800 | 0.299 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.614 | 0.809 | 0.344 |
| Spectral signature | 128 | 0.438 | 0.603 | 0.135 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.833 | 0.955 | 0.794 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.819 | 0.947 | 0.761 |
| Spectral signature | 1024 | 0.542 | 0.730 | 0.305 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.895 | 0.980 | 0.906 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.875 | 0.973 | 0.870 |
| Spectral signature | 8192 | 0.575 | 0.770 | 0.388 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.901 | 0.982 | 0.918 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.883 | 0.976 | 0.888 |
| Spectral signature | exact | 0.584 | 0.778 | 0.417 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.035 ± 0.010 | 0.626 ± 0.027 | 0.100 ± 0.176 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.011 | 0.616 ± 0.141 | 0.120 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.462 ± 0.101 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.037 ± 0.005 | 0.696 ± 0.083 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.024 ± 0.007 | 0.559 ± 0.095 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.471 ± 0.073 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.046 ± 0.017 | 0.741 ± 0.125 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.027 ± 0.006 | 0.563 ± 0.114 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.487 ± 0.109 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.048 ± 0.012 | 0.740 ± 0.039 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.030 ± 0.010 | 0.583 ± 0.101 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.477 ± 0.048 | 0.060 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.155 ± 0.016 | 0.664 ± 0.041 | 0.110 ± 0.037 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.125 ± 0.059 | 0.581 ± 0.168 | 0.063 ± 0.076 |
| 0.05 | 128 | Spectral signature | 0.038 ± 0.030 | 0.465 ± 0.054 | 0.027 ± 0.033 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.240 ± 0.077 | 0.824 ± 0.111 | 0.333 ± 0.173 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.154 ± 0.111 | 0.676 ± 0.200 | 0.161 ± 0.229 |
| 0.05 | 1024 | Spectral signature | 0.038 ± 0.033 | 0.477 ± 0.033 | 0.039 ± 0.038 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.347 ± 0.040 | 0.920 ± 0.032 | 0.525 ± 0.102 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.225 ± 0.151 | 0.753 ± 0.208 | 0.243 ± 0.441 |
| 0.05 | 8192 | Spectral signature | 0.050 ± 0.021 | 0.512 ± 0.048 | 0.047 ± 0.037 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.398 ± 0.105 | 0.919 ± 0.063 | 0.580 ± 0.283 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.259 ± 0.189 | 0.769 ± 0.224 | 0.290 ± 0.495 |
| 0.05 | None | Spectral signature | 0.050 ± 0.009 | 0.507 ± 0.043 | 0.043 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.313 ± 0.035 | 0.730 ± 0.047 | 0.183 ± 0.065 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.260 ± 0.117 | 0.655 ± 0.172 | 0.141 ± 0.110 |
| 0.1 | 128 | Spectral signature | 0.153 ± 0.051 | 0.529 ± 0.057 | 0.061 ± 0.036 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.492 ± 0.083 | 0.901 ± 0.035 | 0.543 ± 0.117 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.512 ± 0.048 | 0.918 ± 0.014 | 0.644 ± 0.049 |
| 0.1 | 1024 | Spectral signature | 0.216 ± 0.092 | 0.602 ± 0.085 | 0.122 ± 0.088 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.692 ± 0.084 | 0.958 ± 0.017 | 0.817 ± 0.061 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.669 ± 0.044 | 0.956 ± 0.012 | 0.800 ± 0.021 |
| 0.1 | 8192 | Spectral signature | 0.252 ± 0.105 | 0.642 ± 0.102 | 0.178 ± 0.109 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.746 ± 0.025 | 0.971 ± 0.007 | 0.830 ± 0.052 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.669 ± 0.031 | 0.955 ± 0.011 | 0.791 ± 0.037 |
| 0.1 | None | Spectral signature | 0.264 ± 0.048 | 0.654 ± 0.072 | 0.180 ± 0.070 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=-0.0005 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.614, 1024 shots: 0.833, 8192 shots: 0.895, None shots: 0.901 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

