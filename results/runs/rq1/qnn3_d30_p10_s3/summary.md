# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN3-30, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9678 | 0.9666 | 0.9962 | 1.0000 | 0.146 (0.022–0.351) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.843 | 0.970 | 0.847 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.830 | 0.958 | 0.792 |
| Spectral signature | 128 | 0.565 | 0.751 | 0.319 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.971 | 0.998 | 0.992 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.929 | 0.993 | 0.960 |
| Spectral signature | 1024 | 0.630 | 0.832 | 0.486 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.982 | 0.999 | 0.998 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.936 | 0.995 | 0.972 |
| Spectral signature | 8192 | 0.641 | 0.845 | 0.502 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.983 | 1.000 | 0.999 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.935 | 0.995 | 0.973 |
| Spectral signature | exact | 0.646 | 0.847 | 0.507 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.050 ± 0.011 | 0.784 ± 0.095 | 0.180 ± 0.239 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.042 ± 0.012 | 0.681 ± 0.109 | 0.020 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.080 ± 0.070 | 0.608 ± 0.207 | 0.200 ± 0.152 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.052 ± 0.008 | 0.778 ± 0.073 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.013 | 0.723 ± 0.091 | 0.080 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.208 ± 0.113 | 0.786 ± 0.110 | 0.460 ± 0.208 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.052 ± 0.010 | 0.756 ± 0.108 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.012 | 0.721 ± 0.074 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.240 ± 0.140 | 0.811 ± 0.089 | 0.480 ± 0.269 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.057 ± 0.003 | 0.784 ± 0.026 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.040 ± 0.012 | 0.720 ± 0.083 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.256 ± 0.130 | 0.833 ± 0.092 | 0.540 ± 0.257 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.266 ± 0.047 | 0.856 ± 0.055 | 0.380 ± 0.098 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.277 ± 0.019 | 0.875 ± 0.029 | 0.427 ± 0.083 |
| 0.05 | 128 | Spectral signature | 0.435 ± 0.051 | 0.854 ± 0.033 | 0.545 ± 0.068 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.339 ± 0.038 | 0.918 ± 0.037 | 0.663 ± 0.269 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.328 ± 0.055 | 0.914 ± 0.043 | 0.553 ± 0.296 |
| 0.05 | 1024 | Spectral signature | 0.592 ± 0.075 | 0.945 ± 0.018 | 0.780 ± 0.085 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.361 ± 0.081 | 0.919 ± 0.057 | 0.612 ± 0.385 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.377 ± 0.119 | 0.916 ± 0.078 | 0.635 ± 0.397 |
| 0.05 | 8192 | Spectral signature | 0.652 ± 0.036 | 0.957 ± 0.022 | 0.851 ± 0.072 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.483 ± 0.324 | 0.950 ± 0.036 | 0.718 ± 0.191 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.349 ± 0.105 | 0.903 ± 0.084 | 0.522 ± 0.390 |
| 0.05 | None | Spectral signature | 0.643 ± 0.047 | 0.956 ± 0.022 | 0.843 ± 0.060 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.548 ± 0.051 | 0.923 ± 0.021 | 0.659 ± 0.102 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.549 ± 0.034 | 0.933 ± 0.017 | 0.696 ± 0.051 |
| 0.1 | 128 | Spectral signature | 0.511 ± 0.061 | 0.864 ± 0.024 | 0.550 ± 0.062 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.926 ± 0.018 | 0.990 ± 0.017 | 0.963 ± 0.042 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.867 ± 0.056 | 0.986 ± 0.009 | 0.937 ± 0.015 |
| 0.1 | 1024 | Spectral signature | 0.668 ± 0.018 | 0.956 ± 0.012 | 0.809 ± 0.034 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.952 ± 0.023 | 0.998 ± 0.002 | 0.989 ± 0.013 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.904 ± 0.024 | 0.992 ± 0.004 | 0.965 ± 0.015 |
| 0.1 | 8192 | Spectral signature | 0.702 ± 0.030 | 0.966 ± 0.012 | 0.856 ± 0.030 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.963 ± 0.013 | 0.999 ± 0.002 | 0.994 ± 0.006 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.913 ± 0.010 | 0.992 ± 0.005 | 0.965 ± 0.015 |
| 0.1 | None | Spectral signature | 0.704 ± 0.022 | 0.968 ± 0.012 | 0.852 ± 0.036 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9962, CA drop=+0.0012 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.843, 1024 shots: 0.971, 8192 shots: 0.982, None shots: 0.983 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

