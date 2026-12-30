# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9790 | 1.0000 | 0.9860 | 0.899 (0.890–0.905) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.357 | 0.670 | 0.146 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.312 | 0.607 | 0.070 |
| Spectral signature | 128 | 0.206 | 0.508 | 0.036 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.676 | 0.932 | 0.700 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.634 | 0.918 | 0.654 |
| Spectral signature | 1024 | 0.434 | 0.741 | 0.312 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.998 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.937 | 0.997 | 0.986 |
| Spectral signature | 8192 | 0.738 | 0.968 | 0.856 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.879 | 0.999 | 1.000 |
| Spectral signature | exact | 0.800 | 1.000 | 1.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.015 | 0.703 ± 0.144 | 0.200 ± 0.176 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.011 | 0.622 ± 0.165 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.488 ± 0.142 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.012 | 0.806 ± 0.104 | 0.200 ± 0.248 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.052 ± 0.014 | 0.768 ± 0.141 | 0.200 ± 0.304 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.562 ± 0.190 | 0.080 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.063 ± 0.013 | 0.794 ± 0.121 | 0.160 ± 0.444 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.009 ± 0.007 | 0.563 ± 0.053 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.589 ± 0.223 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.928 ± 0.137 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.035 ± 0.014 | 0.657 ± 0.089 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.725 ± 0.075 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.127 ± 0.034 | 0.590 ± 0.083 | 0.096 ± 0.075 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.123 ± 0.023 | 0.617 ± 0.058 | 0.096 ± 0.044 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.051 | 0.520 ± 0.094 | 0.048 ± 0.065 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.232 ± 0.062 | 0.822 ± 0.121 | 0.384 ± 0.278 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.222 ± 0.091 | 0.798 ± 0.156 | 0.320 ± 0.277 |
| 0.05 | 1024 | Spectral signature | 0.114 ± 0.082 | 0.578 ± 0.113 | 0.104 ± 0.097 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.984 ± 0.032 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.925 ± 0.083 | 0.991 ± 0.022 | 0.984 ± 0.044 |
| 0.05 | 8192 | Spectral signature | 0.210 ± 0.066 | 0.806 ± 0.049 | 0.200 ± 0.116 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.907 ± 0.051 | 0.980 ± 0.035 | 0.960 ± 0.070 |
| 0.05 | None | Spectral signature | 0.222 ± 0.079 | 0.910 ± 0.023 | 0.192 ± 0.138 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.250 ± 0.022 | 0.646 ± 0.031 | 0.113 ± 0.050 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.212 ± 0.049 | 0.588 ± 0.125 | 0.091 ± 0.105 |
| 0.1 | 128 | Spectral signature | 0.120 ± 0.061 | 0.480 ± 0.075 | 0.049 ± 0.027 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.420 ± 0.082 | 0.861 ± 0.098 | 0.442 ± 0.146 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.453 ± 0.048 | 0.894 ± 0.048 | 0.460 ± 0.169 |
| 0.1 | 1024 | Spectral signature | 0.325 ± 0.149 | 0.719 ± 0.140 | 0.253 ± 0.173 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.963 ± 0.022 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.710 ± 0.043 | 0.972 ± 0.019 | 0.826 ± 0.099 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.863 ± 0.073 | 0.999 ± 0.004 | 0.992 ± 0.021 |
| 0.1 | None | Spectral signature | 0.794 ± 0.008 | 0.999 ± 0.001 | 0.992 ± 0.013 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0150 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.357, 1024 shots: 0.676, 8192 shots: 0.998, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

