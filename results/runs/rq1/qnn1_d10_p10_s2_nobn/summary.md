# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9817 | 0.9839 | 1.0000 | 0.9959 | 0.010 (0.000–0.030) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.731 | 0.896 | 0.587 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.721 | 0.890 | 0.569 |
| Spectral signature | 128 | 0.469 | 0.637 | 0.162 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.915 | 0.987 | 0.940 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.906 | 0.984 | 0.920 |
| Spectral signature | 1024 | 0.598 | 0.795 | 0.425 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.943 | 0.994 | 0.968 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.930 | 0.993 | 0.960 |
| Spectral signature | 8192 | 0.619 | 0.823 | 0.524 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.948 | 0.995 | 0.975 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.931 | 0.994 | 0.969 |
| Spectral signature | exact | 0.624 | 0.831 | 0.539 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.052 ± 0.010 | 0.807 ± 0.061 | 0.240 ± 0.142 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.050 ± 0.018 | 0.774 ± 0.116 | 0.120 ± 0.204 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.482 ± 0.088 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.062 ± 0.016 | 0.884 ± 0.100 | 0.380 ± 0.345 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.067 ± 0.019 | 0.864 ± 0.109 | 0.340 ± 0.257 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.490 ± 0.127 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.075 ± 0.013 | 0.897 ± 0.058 | 0.320 ± 0.356 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.078 ± 0.014 | 0.900 ± 0.075 | 0.420 ± 0.321 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.471 ± 0.087 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.074 ± 0.006 | 0.907 ± 0.041 | 0.280 ± 0.239 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.072 ± 0.018 | 0.881 ± 0.057 | 0.300 ± 0.291 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.473 ± 0.092 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.231 ± 0.040 | 0.834 ± 0.080 | 0.333 ± 0.185 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.221 ± 0.067 | 0.824 ± 0.109 | 0.314 ± 0.183 |
| 0.05 | 128 | Spectral signature | 0.066 ± 0.056 | 0.485 ± 0.103 | 0.067 ± 0.078 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.359 ± 0.046 | 0.960 ± 0.027 | 0.804 ± 0.183 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.370 ± 0.051 | 0.957 ± 0.028 | 0.769 ± 0.165 |
| 0.05 | 1024 | Spectral signature | 0.072 ± 0.049 | 0.508 ± 0.062 | 0.071 ± 0.066 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.497 ± 0.199 | 0.973 ± 0.018 | 0.839 ± 0.105 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.472 ± 0.077 | 0.972 ± 0.019 | 0.855 ± 0.111 |
| 0.05 | 8192 | Spectral signature | 0.082 ± 0.051 | 0.562 ± 0.070 | 0.071 ± 0.050 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.510 ± 0.213 | 0.975 ± 0.018 | 0.867 ± 0.111 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.463 ± 0.017 | 0.977 ± 0.012 | 0.871 ± 0.090 |
| 0.05 | None | Spectral signature | 0.088 ± 0.056 | 0.567 ± 0.075 | 0.075 ± 0.036 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.440 ± 0.052 | 0.880 ± 0.041 | 0.474 ± 0.147 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.450 ± 0.072 | 0.877 ± 0.045 | 0.498 ± 0.179 |
| 0.1 | 128 | Spectral signature | 0.160 ± 0.106 | 0.533 ± 0.101 | 0.096 ± 0.088 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.829 ± 0.037 | 0.989 ± 0.003 | 0.948 ± 0.024 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.810 ± 0.064 | 0.988 ± 0.007 | 0.943 ± 0.045 |
| 0.1 | 1024 | Spectral signature | 0.360 ± 0.065 | 0.762 ± 0.040 | 0.306 ± 0.072 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.932 ± 0.029 | 0.993 ± 0.006 | 0.978 ± 0.021 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.910 ± 0.018 | 0.994 ± 0.005 | 0.976 ± 0.022 |
| 0.1 | 8192 | Spectral signature | 0.539 ± 0.083 | 0.867 ± 0.058 | 0.572 ± 0.116 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.937 ± 0.008 | 0.995 ± 0.004 | 0.981 ± 0.014 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.940 ± 0.007 | 0.996 ± 0.003 | 0.983 ± 0.015 |
| 0.1 | None | Spectral signature | 0.538 ± 0.057 | 0.875 ± 0.038 | 0.570 ± 0.077 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0022 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.731, 1024 shots: 0.915, 8192 shots: 0.943, None shots: 0.948 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

