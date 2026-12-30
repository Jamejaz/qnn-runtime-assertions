# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9930 | 1.0000 | 1.0000 | 0.540 (0.522–0.544) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.469 | 0.776 | 0.352 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.395 | 0.704 | 0.188 |
| Spectral signature | 128 | 0.254 | 0.582 | 0.094 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.893 | 0.984 | 0.924 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.872 | 0.982 | 0.924 |
| Spectral signature | 1024 | 0.619 | 0.887 | 0.650 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 8192 | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.975 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.774 | 0.988 | 0.938 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | exact | 0.997 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.889 | 0.997 | 0.986 |
| Spectral signature | exact | 0.800 | 1.000 | 1.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.017 | 0.685 ± 0.146 | 0.080 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.018 | 0.620 ± 0.175 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.540 ± 0.241 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.049 ± 0.014 | 0.750 ± 0.130 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.008 | 0.662 ± 0.043 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.494 ± 0.095 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.066 ± 0.022 | 0.778 ± 0.067 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.034 ± 0.020 | 0.687 ± 0.086 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.287 ± 0.106 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.928 ± 0.137 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.078 ± 0.024 | 0.846 ± 0.036 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.270 ± 0.028 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.138 ± 0.034 | 0.639 ± 0.068 | 0.085 ± 0.052 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.132 ± 0.025 | 0.640 ± 0.068 | 0.108 ± 0.078 |
| 0.05 | 128 | Spectral signature | 0.080 ± 0.069 | 0.491 ± 0.105 | 0.069 ± 0.071 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.271 ± 0.048 | 0.870 ± 0.083 | 0.362 ± 0.416 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.279 ± 0.135 | 0.848 ± 0.145 | 0.392 ± 0.483 |
| 0.05 | 1024 | Spectral signature | 0.154 ± 0.153 | 0.615 ± 0.186 | 0.162 ± 0.215 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.972 ± 0.029 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.080 ± 0.092 | 0.680 ± 0.144 | 0.069 ± 0.104 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.979 ± 0.059 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.927 ± 0.075 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.092 ± 0.256 | 0.698 ± 0.179 | 0.115 ± 0.320 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.307 ± 0.054 | 0.733 ± 0.052 | 0.214 ± 0.107 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.187 ± 0.074 | 0.551 ± 0.134 | 0.079 ± 0.073 |
| 0.1 | 128 | Spectral signature | 0.106 ± 0.027 | 0.481 ± 0.051 | 0.043 ± 0.025 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.844 ± 0.090 | 0.983 ± 0.012 | 0.936 ± 0.043 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.823 ± 0.066 | 0.984 ± 0.011 | 0.936 ± 0.085 |
| 0.1 | 1024 | Spectral signature | 0.580 ± 0.121 | 0.895 ± 0.083 | 0.689 ± 0.183 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.985 ± 0.015 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.791 ± 0.010 | 0.996 ± 0.004 | 0.989 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.993 ± 0.021 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.943 ± 0.071 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.469, 1024 shots: 0.893, 8192 shots: 1.000, None shots: 0.997 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

