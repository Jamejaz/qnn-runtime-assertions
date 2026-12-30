# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9880 | 1.0000 | 0.2120 | 0.990 (0.990–0.990) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.318 | 0.622 | 0.112 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.311 | 0.627 | 0.150 |
| Spectral signature | 128 | 0.206 | 0.516 | 0.068 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.622 | 0.903 | 0.600 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.567 | 0.872 | 0.468 |
| Spectral signature | 1024 | 0.494 | 0.782 | 0.360 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.921 | 0.995 | 0.978 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.882 | 0.984 | 0.922 |
| Spectral signature | 8192 | 0.709 | 0.952 | 0.842 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | exact | 0.836 | 1.000 | 1.000 |
| Spectral signature | exact | 0.739 | 0.972 | 0.924 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.006 | 0.743 ± 0.102 | 0.280 ± 0.377 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.007 | 0.640 ± 0.057 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.477 ± 0.143 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.045 ± 0.012 | 0.804 ± 0.052 | 0.200 ± 0.304 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.045 ± 0.009 | 0.748 ± 0.123 | 0.120 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.510 ± 0.113 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.063 ± 0.009 | 0.860 ± 0.066 | 0.240 ± 0.324 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.054 ± 0.013 | 0.778 ± 0.051 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.400 ± 0.171 | 0.936 ± 0.099 | 0.840 ± 0.324 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.027 ± 0.037 | 0.531 ± 0.406 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.677 ± 0.171 | 0.995 ± 0.009 | 0.920 ± 0.136 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.142 ± 0.054 | 0.626 ± 0.089 | 0.123 ± 0.040 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.133 ± 0.046 | 0.614 ± 0.102 | 0.085 ± 0.062 |
| 0.05 | 128 | Spectral signature | 0.080 ± 0.058 | 0.526 ± 0.049 | 0.077 ± 0.058 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.200 ± 0.060 | 0.744 ± 0.104 | 0.246 ± 0.235 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.164 ± 0.048 | 0.685 ± 0.093 | 0.131 ± 0.196 |
| 0.05 | 1024 | Spectral signature | 0.258 ± 0.207 | 0.721 ± 0.179 | 0.292 ± 0.259 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.665 ± 0.344 | 0.976 ± 0.025 | 0.854 ± 0.124 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.278 ± 0.103 | 0.857 ± 0.132 | 0.354 ± 0.295 |
| 0.05 | 8192 | Spectral signature | 0.695 ± 0.058 | 0.977 ± 0.010 | 0.877 ± 0.052 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.963 ± 0.057 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.091 ± 0.062 | 0.738 ± 0.044 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.227 ± 0.023 | 0.610 ± 0.024 | 0.089 ± 0.052 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.219 ± 0.034 | 0.613 ± 0.042 | 0.093 ± 0.049 |
| 0.1 | 128 | Spectral signature | 0.127 ± 0.060 | 0.490 ± 0.054 | 0.063 ± 0.035 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.362 ± 0.079 | 0.800 ± 0.084 | 0.315 ± 0.165 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.300 ± 0.074 | 0.743 ± 0.104 | 0.200 ± 0.157 |
| 0.1 | 1024 | Spectral signature | 0.430 ± 0.107 | 0.797 ± 0.068 | 0.381 ± 0.131 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.896 ± 0.049 | 0.990 ± 0.005 | 0.952 ± 0.035 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.804 ± 0.145 | 0.974 ± 0.013 | 0.893 ± 0.064 |
| 0.1 | 8192 | Spectral signature | 0.705 ± 0.042 | 0.968 ± 0.015 | 0.867 ± 0.064 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.968 ± 0.045 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.690 ± 0.367 | 0.934 ± 0.149 | 0.767 ± 0.540 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.318, 1024 shots: 0.622, 8192 shots: 0.921, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

