# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9836 | 0.9987 | 0.9981 | 0.100 (0.045–0.154) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.660 | 0.839 | 0.437 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.673 | 0.850 | 0.461 |
| Spectral signature | 128 | 0.468 | 0.629 | 0.154 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.876 | 0.974 | 0.879 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.871 | 0.976 | 0.886 |
| Spectral signature | 1024 | 0.593 | 0.780 | 0.356 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.932 | 0.989 | 0.956 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.941 | 0.991 | 0.958 |
| Spectral signature | 8192 | 0.627 | 0.824 | 0.437 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.936 | 0.990 | 0.956 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.940 | 0.992 | 0.964 |
| Spectral signature | exact | 0.635 | 0.829 | 0.459 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.010 | 0.692 ± 0.081 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.008 | 0.655 ± 0.097 | 0.080 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.473 ± 0.136 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.039 ± 0.016 | 0.727 ± 0.131 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.030 ± 0.014 | 0.594 ± 0.149 | 0.100 ± 0.124 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.499 ± 0.066 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.046 ± 0.008 | 0.771 ± 0.036 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.029 ± 0.008 | 0.590 ± 0.094 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.438 ± 0.078 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.039 ± 0.011 | 0.691 ± 0.083 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.026 ± 0.011 | 0.551 ± 0.080 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.411 ± 0.084 | 0.060 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.186 ± 0.058 | 0.736 ± 0.091 | 0.204 ± 0.143 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.140 ± 0.057 | 0.648 ± 0.126 | 0.090 ± 0.111 |
| 0.05 | 128 | Spectral signature | 0.076 ± 0.029 | 0.502 ± 0.034 | 0.078 ± 0.049 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.239 ± 0.102 | 0.826 ± 0.119 | 0.306 ± 0.317 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.152 ± 0.028 | 0.678 ± 0.062 | 0.122 ± 0.090 |
| 0.05 | 1024 | Spectral signature | 0.123 ± 0.035 | 0.502 ± 0.039 | 0.125 ± 0.022 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.272 ± 0.070 | 0.859 ± 0.075 | 0.255 ± 0.176 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.148 ± 0.024 | 0.674 ± 0.052 | 0.086 ± 0.056 |
| 0.05 | 8192 | Spectral signature | 0.148 ± 0.045 | 0.530 ± 0.066 | 0.153 ± 0.047 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.235 ± 0.078 | 0.800 ± 0.127 | 0.169 ± 0.162 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.142 ± 0.031 | 0.656 ± 0.066 | 0.051 ± 0.078 |
| 0.05 | None | Spectral signature | 0.164 ± 0.063 | 0.520 ± 0.066 | 0.180 ± 0.056 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.359 ± 0.057 | 0.792 ± 0.050 | 0.278 ± 0.118 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.365 ± 0.084 | 0.794 ± 0.074 | 0.330 ± 0.128 |
| 0.1 | 128 | Spectral signature | 0.190 ± 0.085 | 0.564 ± 0.088 | 0.102 ± 0.018 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.759 ± 0.149 | 0.974 ± 0.019 | 0.861 ± 0.101 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.710 ± 0.247 | 0.945 ± 0.098 | 0.791 ± 0.283 |
| 0.1 | 1024 | Spectral signature | 0.299 ± 0.072 | 0.678 ± 0.089 | 0.226 ± 0.098 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.913 ± 0.008 | 0.992 ± 0.006 | 0.974 ± 0.017 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.903 ± 0.019 | 0.991 ± 0.006 | 0.965 ± 0.026 |
| 0.1 | 8192 | Spectral signature | 0.397 ± 0.081 | 0.787 ± 0.058 | 0.404 ± 0.120 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.925 ± 0.021 | 0.993 ± 0.004 | 0.972 ± 0.011 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.911 ± 0.025 | 0.991 ± 0.007 | 0.967 ± 0.022 |
| 0.1 | None | Spectral signature | 0.400 ± 0.052 | 0.782 ± 0.044 | 0.417 ± 0.094 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0022 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.673, 1024 shots: 0.876, 8192 shots: 0.941, None shots: 0.940 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

