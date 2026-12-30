# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9930 | 1.0000 | 0.3680 | 0.990 (0.990–0.991) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.351 | 0.679 | 0.158 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 128 | 0.364 | 0.666 | 0.106 |
| Spectral signature | 128 | 0.205 | 0.509 | 0.070 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.709 | 0.940 | 0.720 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.698 | 0.946 | 0.770 |
| Spectral signature | 1024 | 0.574 | 0.845 | 0.446 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.969 | 0.999 | 1.000 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.951 | 0.999 | 0.996 |
| Spectral signature | 8192 | 0.738 | 0.972 | 0.900 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| Spectral signature | exact | 0.779 | 0.994 | 0.956 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.042 ± 0.011 | 0.717 ± 0.139 | 0.120 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.041 ± 0.015 | 0.637 ± 0.141 | 0.160 ± 0.208 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.562 ± 0.100 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.048 ± 0.015 | 0.811 ± 0.103 | 0.120 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.043 ± 0.036 | 0.678 ± 0.415 | 0.200 ± 0.351 |
| 0.01 | 1024 | Spectral signature | 0.246 ± 0.105 | 0.856 ± 0.069 | 0.520 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.086 ± 0.010 | 0.944 ± 0.023 | 0.600 ± 0.248 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.076 ± 0.013 | 0.954 ± 0.024 | 0.720 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.615 ± 0.191 | 0.995 ± 0.007 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.090 ± 0.014 | 0.850 ± 0.025 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.738 ± 0.085 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.147 ± 0.031 | 0.652 ± 0.080 | 0.115 ± 0.101 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.115 ± 0.031 | 0.546 ± 0.109 | 0.077 ± 0.068 |
| 0.05 | 128 | Spectral signature | 0.049 ± 0.034 | 0.532 ± 0.068 | 0.054 ± 0.026 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.269 ± 0.027 | 0.902 ± 0.027 | 0.515 ± 0.171 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.263 ± 0.036 | 0.901 ± 0.056 | 0.538 ± 0.194 |
| 0.05 | 1024 | Spectral signature | 0.418 ± 0.134 | 0.859 ± 0.037 | 0.523 ± 0.167 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.527 ± 0.250 | 0.986 ± 0.013 | 0.938 ± 0.072 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.636 ± 0.372 | 0.993 ± 0.010 | 0.985 ± 0.026 |
| 0.05 | 8192 | Spectral signature | 0.738 ± 0.060 | 0.993 ± 0.006 | 0.938 ± 0.054 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.281 ± 0.051 | 0.697 ± 0.058 | 0.154 ± 0.132 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.276 ± 0.059 | 0.679 ± 0.074 | 0.121 ± 0.156 |
| 0.1 | 128 | Spectral signature | 0.100 ± 0.089 | 0.491 ± 0.057 | 0.029 ± 0.034 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.507 ± 0.055 | 0.914 ± 0.049 | 0.604 ± 0.170 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.515 ± 0.038 | 0.931 ± 0.017 | 0.650 ± 0.073 |
| 0.1 | 1024 | Spectral signature | 0.483 ± 0.072 | 0.843 ± 0.041 | 0.507 ± 0.075 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.949 ± 0.065 | 0.999 ± 0.002 | 0.986 ± 0.029 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.932 ± 0.112 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.780 ± 0.020 | 0.993 ± 0.005 | 0.975 ± 0.025 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.364, 1024 shots: 0.709, 8192 shots: 0.969, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

