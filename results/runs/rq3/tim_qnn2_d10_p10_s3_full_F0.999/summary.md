# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9910 | 1.0000 | 0.0140 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 128 | 0.512 | 0.829 | 0.318 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.535 | 0.843 | 0.384 |
| Spectral signature | 128 | 0.397 | 0.694 | 0.228 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.898 | 0.984 | 0.926 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.879 | 0.982 | 0.920 |
| Spectral signature | 1024 | 0.690 | 0.930 | 0.786 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.955 | 0.998 | 0.984 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.953 | 0.998 | 0.986 |
| Spectral signature | 8192 | 0.752 | 0.974 | 0.918 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.962 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.992 | 1.000 | 1.000 |
| Spectral signature | exact | 0.770 | 0.985 | 0.960 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.042 ± 0.010 | 0.744 ± 0.092 | 0.040 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.021 | 0.574 ± 0.137 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.444 ± 0.127 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.012 | 0.793 ± 0.095 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.056 ± 0.012 | 0.871 ± 0.101 | 0.280 ± 0.377 |
| 0.01 | 1024 | Spectral signature | 0.585 ± 0.160 | 0.986 ± 0.021 | 0.920 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.101 ± 0.008 | 0.971 ± 0.014 | 0.880 ± 0.222 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.272 ± 0.505 | 0.978 ± 0.019 | 0.880 ± 0.222 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.892 ± 0.230 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.201 ± 0.034 | 0.781 ± 0.058 | 0.185 ± 0.104 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.161 ± 0.034 | 0.714 ± 0.070 | 0.131 ± 0.054 |
| 0.05 | 128 | Spectral signature | 0.148 ± 0.119 | 0.589 ± 0.138 | 0.123 ± 0.156 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.485 ± 0.105 | 0.964 ± 0.029 | 0.931 ± 0.052 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.482 ± 0.130 | 0.970 ± 0.027 | 0.892 ± 0.124 |
| 0.05 | 1024 | Spectral signature | 0.695 ± 0.069 | 0.965 ± 0.030 | 0.885 ± 0.089 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.911 ± 0.055 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.924 ± 0.067 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.794 ± 0.017 | 0.999 ± 0.001 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.979 ± 0.059 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.283 ± 0.044 | 0.711 ± 0.057 | 0.167 ± 0.140 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.249 ± 0.077 | 0.656 ± 0.119 | 0.113 ± 0.122 |
| 0.1 | 128 | Spectral signature | 0.239 ± 0.047 | 0.625 ± 0.069 | 0.175 ± 0.094 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.830 ± 0.069 | 0.977 ± 0.015 | 0.916 ± 0.065 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.828 ± 0.080 | 0.980 ± 0.012 | 0.920 ± 0.059 |
| 0.1 | 1024 | Spectral signature | 0.704 ± 0.053 | 0.962 ± 0.023 | 0.876 ± 0.067 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.952 ± 0.046 | 0.998 ± 0.003 | 0.985 ± 0.029 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.952 ± 0.045 | 0.999 ± 0.002 | 0.993 ± 0.020 |
| 0.1 | 8192 | Spectral signature | 0.800 ± 0.008 | 0.999 ± 0.002 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.803 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0000 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.535, 1024 shots: 0.898, 8192 shots: 0.955, None shots: 0.992 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

