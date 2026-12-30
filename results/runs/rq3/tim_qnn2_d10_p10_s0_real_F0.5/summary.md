# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9820 | 1.0000 | 1.0000 | 0.648 (0.608–0.698) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 128 | 0.313 | 0.595 | 0.104 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.261 | 0.551 | 0.046 |
| Spectral signature | 128 | 0.171 | 0.450 | 0.038 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.579 | 0.859 | 0.498 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.415 | 0.736 | 0.122 |
| Spectral signature | 1024 | 0.214 | 0.513 | 0.034 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.982 | 1.000 | 0.998 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.979 | 0.999 | 0.996 |
| Spectral signature | 8192 | 0.310 | 0.620 | 0.044 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.996 | 0.994 | 0.992 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.996 | 0.995 | 0.992 |
| Spectral signature | exact | 0.384 | 0.670 | 0.002 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.046 ± 0.006 | 0.711 ± 0.043 | 0.200 ± 0.248 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.008 | 0.689 ± 0.048 | 0.160 ± 0.208 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.491 ± 0.146 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.061 ± 0.017 | 0.827 ± 0.140 | 0.200 ± 0.430 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.021 | 0.695 ± 0.180 | 0.080 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.518 ± 0.233 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.080 ± 0.024 | 0.820 ± 0.083 | 0.080 ± 0.222 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.063 ± 0.035 | 0.799 ± 0.091 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.573 ± 0.227 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.097 ± 0.041 | 0.874 ± 0.030 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.557 ± 0.206 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.137 ± 0.035 | 0.628 ± 0.076 | 0.096 ± 0.075 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.131 ± 0.030 | 0.589 ± 0.068 | 0.080 ± 0.079 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.058 | 0.479 ± 0.085 | 0.048 ± 0.065 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.228 ± 0.051 | 0.831 ± 0.086 | 0.280 ± 0.196 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.232 ± 0.049 | 0.826 ± 0.068 | 0.312 ± 0.177 |
| 0.05 | 1024 | Spectral signature | 0.063 ± 0.039 | 0.521 ± 0.076 | 0.064 ± 0.044 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.976 ± 0.028 | 0.999 ± 0.003 | 0.992 ± 0.022 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.848 ± 0.354 | 0.982 ± 0.048 | 0.872 ± 0.355 |
| 0.05 | 8192 | Spectral signature | 0.070 ± 0.058 | 0.624 ± 0.054 | 0.056 ± 0.057 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.992 ± 0.014 | 0.988 ± 0.020 | 0.984 ± 0.027 |
| 0.05 | None | Spectral signature | 0.013 ± 0.022 | 0.673 ± 0.088 | 0.016 ± 0.027 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.233 ± 0.037 | 0.600 ± 0.058 | 0.104 ± 0.021 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.220 ± 0.039 | 0.582 ± 0.062 | 0.081 ± 0.053 |
| 0.1 | 128 | Spectral signature | 0.083 ± 0.021 | 0.468 ± 0.061 | 0.022 ± 0.019 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.435 ± 0.071 | 0.873 ± 0.050 | 0.419 ± 0.176 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.426 ± 0.093 | 0.860 ± 0.073 | 0.419 ± 0.268 |
| 0.1 | 1024 | Spectral signature | 0.145 ± 0.077 | 0.540 ± 0.081 | 0.052 ± 0.050 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.993 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.989 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.302 ± 0.053 | 0.706 ± 0.028 | 0.122 ± 0.053 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 0.995 ± 0.009 | 0.993 ± 0.013 |
| 0.1 | None | Spectral signature | 0.424 ± 0.028 | 0.743 ± 0.032 | 0.007 ± 0.013 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0150 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.313, 1024 shots: 0.579, 8192 shots: 0.982, None shots: 0.996 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

