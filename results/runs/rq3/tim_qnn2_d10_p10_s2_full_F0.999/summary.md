# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9930 | 1.0000 | 0.0260 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 128 | 0.389 | 0.716 | 0.140 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.369 | 0.711 | 0.192 |
| Spectral signature | 128 | 0.253 | 0.570 | 0.098 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.800 | 0.957 | 0.824 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.765 | 0.968 | 0.844 |
| Spectral signature | 1024 | 0.611 | 0.880 | 0.600 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.935 | 0.996 | 0.984 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.946 | 0.996 | 0.988 |
| Spectral signature | 8192 | 0.738 | 0.973 | 0.892 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.995 | 1.000 | 1.000 |
| Spectral signature | exact | 0.771 | 0.988 | 0.958 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.046 ± 0.017 | 0.732 ± 0.172 | 0.120 ± 0.333 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.023 | 0.674 ± 0.161 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.464 ± 0.238 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.061 ± 0.009 | 0.859 ± 0.064 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.063 ± 0.006 | 0.855 ± 0.057 | 0.200 ± 0.248 |
| 0.01 | 1024 | Spectral signature | 0.123 ± 0.085 | 0.863 ± 0.111 | 0.480 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.075 ± 0.009 | 0.911 ± 0.038 | 0.400 ± 0.304 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.231 ± 0.457 | 0.936 ± 0.053 | 0.520 ± 0.451 |
| 0.01 | 8192 | Spectral signature | 0.708 ± 0.105 | 0.998 ± 0.002 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.870 ± 0.218 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.113 ± 0.017 | 0.909 ± 0.025 | 0.160 ± 0.111 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.168 ± 0.047 | 0.710 ± 0.054 | 0.154 ± 0.058 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.144 ± 0.030 | 0.634 ± 0.055 | 0.085 ± 0.062 |
| 0.05 | 128 | Spectral signature | 0.055 ± 0.073 | 0.472 ± 0.096 | 0.038 ± 0.058 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.327 ± 0.066 | 0.914 ± 0.058 | 0.538 ± 0.264 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.297 ± 0.075 | 0.931 ± 0.032 | 0.600 ± 0.226 |
| 0.05 | 1024 | Spectral signature | 0.498 ± 0.141 | 0.908 ± 0.056 | 0.646 ± 0.212 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.887 ± 0.093 | 0.995 ± 0.006 | 0.962 ± 0.048 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.928 ± 0.040 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.794 ± 0.017 | 0.998 ± 0.004 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.265 ± 0.035 | 0.673 ± 0.083 | 0.146 ± 0.062 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.240 ± 0.052 | 0.621 ± 0.080 | 0.114 ± 0.068 |
| 0.1 | 128 | Spectral signature | 0.129 ± 0.066 | 0.528 ± 0.077 | 0.036 ± 0.031 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.643 ± 0.062 | 0.953 ± 0.022 | 0.789 ± 0.101 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.594 ± 0.036 | 0.957 ± 0.018 | 0.768 ± 0.050 |
| 0.1 | 1024 | Spectral signature | 0.600 ± 0.052 | 0.910 ± 0.043 | 0.689 ± 0.075 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.930 ± 0.020 | 0.997 ± 0.002 | 0.982 ± 0.027 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.946 ± 0.011 | 0.998 ± 0.002 | 0.986 ± 0.019 |
| 0.1 | 8192 | Spectral signature | 0.774 ± 0.015 | 0.993 ± 0.004 | 0.957 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.948 ± 0.103 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.389, 1024 shots: 0.800, 8192 shots: 0.946, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

