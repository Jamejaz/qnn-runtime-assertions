# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9815 | 0.9788 | 0.9997 | 0.9981 | 0.012 (0.000–0.041) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.788 | 0.931 | 0.702 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.750 | 0.937 | 0.647 |
| Spectral signature | 128 | 0.531 | 0.700 | 0.168 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.914 | 0.992 | 0.973 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.885 | 0.991 | 0.968 |
| Spectral signature | 1024 | 0.632 | 0.827 | 0.329 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.933 | 0.996 | 0.989 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.901 | 0.995 | 0.992 |
| Spectral signature | 8192 | 0.656 | 0.853 | 0.363 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.936 | 0.997 | 0.994 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.904 | 0.996 | 0.994 |
| Spectral signature | exact | 0.659 | 0.858 | 0.387 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.060 ± 0.006 | 0.888 ± 0.052 | 0.380 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.060 ± 0.008 | 0.852 ± 0.070 | 0.240 ± 0.226 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.499 ± 0.175 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.082 ± 0.004 | 0.912 ± 0.033 | 0.400 ± 0.176 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.081 ± 0.004 | 0.935 ± 0.012 | 0.440 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.208 ± 0.133 | 0.851 ± 0.083 | 0.460 ± 0.208 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.084 ± 0.007 | 0.902 ± 0.027 | 0.240 ± 0.286 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.082 ± 0.006 | 0.940 ± 0.019 | 0.480 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.288 ± 0.151 | 0.899 ± 0.029 | 0.500 ± 0.152 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.085 ± 0.006 | 0.881 ± 0.016 | 0.120 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.083 ± 0.001 | 0.950 ± 0.010 | 0.520 ± 0.162 |
| 0.01 | None | Spectral signature | 0.320 ± 0.140 | 0.897 ± 0.047 | 0.500 ± 0.215 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.248 ± 0.038 | 0.901 ± 0.018 | 0.392 ± 0.071 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.259 ± 0.012 | 0.904 ± 0.030 | 0.427 ± 0.134 |
| 0.05 | 128 | Spectral signature | 0.290 ± 0.119 | 0.772 ± 0.113 | 0.345 ± 0.157 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.363 ± 0.014 | 0.960 ± 0.011 | 0.722 ± 0.152 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.355 ± 0.009 | 0.963 ± 0.008 | 0.729 ± 0.090 |
| 0.05 | 1024 | Spectral signature | 0.545 ± 0.036 | 0.948 ± 0.006 | 0.710 ± 0.056 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.381 ± 0.015 | 0.976 ± 0.003 | 0.875 ± 0.037 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.381 ± 0.014 | 0.978 ± 0.002 | 0.882 ± 0.034 |
| 0.05 | 8192 | Spectral signature | 0.614 ± 0.028 | 0.968 ± 0.005 | 0.800 ± 0.036 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.393 ± 0.020 | 0.978 ± 0.003 | 0.894 ± 0.047 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.390 ± 0.016 | 0.979 ± 0.003 | 0.898 ± 0.040 |
| 0.05 | None | Spectral signature | 0.614 ± 0.037 | 0.970 ± 0.005 | 0.780 ± 0.040 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.470 ± 0.056 | 0.918 ± 0.030 | 0.531 ± 0.138 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.441 ± 0.048 | 0.918 ± 0.022 | 0.524 ± 0.159 |
| 0.1 | 128 | Spectral signature | 0.430 ± 0.065 | 0.826 ± 0.036 | 0.393 ± 0.113 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.706 ± 0.127 | 0.986 ± 0.010 | 0.931 ± 0.077 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.611 ± 0.026 | 0.980 ± 0.006 | 0.891 ± 0.057 |
| 0.1 | 1024 | Spectral signature | 0.640 ± 0.049 | 0.951 ± 0.017 | 0.748 ± 0.073 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.868 ± 0.118 | 0.996 ± 0.005 | 0.989 ± 0.025 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.642 ± 0.017 | 0.989 ± 0.004 | 0.961 ± 0.046 |
| 0.1 | 8192 | Spectral signature | 0.690 ± 0.049 | 0.970 ± 0.015 | 0.820 ± 0.073 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.918 ± 0.014 | 0.998 ± 0.001 | 0.994 ± 0.006 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.665 ± 0.013 | 0.991 ± 0.004 | 0.980 ± 0.025 |
| 0.1 | None | Spectral signature | 0.702 ± 0.053 | 0.975 ± 0.014 | 0.850 ± 0.076 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9997, CA drop=+0.0026 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.788, 1024 shots: 0.914, 8192 shots: 0.933, None shots: 0.936 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

