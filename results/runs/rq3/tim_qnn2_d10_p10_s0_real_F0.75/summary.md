# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9930 | 1.0000 | 1.0000 | 0.752 (0.724–0.783) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.288 | 0.584 | 0.096 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 128 | 0.278 | 0.577 | 0.078 |
| Spectral signature | 128 | 0.194 | 0.502 | 0.052 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.432 | 0.805 | 0.274 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.082 | 0.229 | 0.000 |
| Spectral signature | 1024 | 0.325 | 0.617 | 0.140 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.910 | 0.989 | 0.940 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.903 | 0.989 | 0.946 |
| Spectral signature | 8192 | 0.510 | 0.819 | 0.348 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.940 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.944 | 1.000 | 1.000 |
| Spectral signature | exact | 0.445 | 0.848 | 0.276 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.045 ± 0.009 | 0.708 ± 0.109 | 0.040 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.029 ± 0.011 | 0.595 ± 0.155 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.474 ± 0.121 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.045 ± 0.014 | 0.760 ± 0.144 | 0.120 ± 0.333 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.045 ± 0.014 | 0.673 ± 0.151 | 0.120 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.539 ± 0.154 | 0.120 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.058 ± 0.038 | 0.759 ± 0.093 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.026 ± 0.025 | 0.534 ± 0.185 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.499 ± 0.133 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.046 ± 0.051 | 0.702 ± 0.224 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.517 ± 0.217 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.143 ± 0.022 | 0.659 ± 0.043 | 0.131 ± 0.054 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.122 ± 0.025 | 0.601 ± 0.082 | 0.138 ± 0.105 |
| 0.05 | 128 | Spectral signature | 0.098 ± 0.091 | 0.528 ± 0.081 | 0.108 ± 0.092 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.185 ± 0.037 | 0.711 ± 0.059 | 0.177 ± 0.087 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.170 ± 0.069 | 0.708 ± 0.176 | 0.192 ± 0.162 |
| 0.05 | 1024 | Spectral signature | 0.129 ± 0.050 | 0.590 ± 0.064 | 0.123 ± 0.062 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.435 ± 0.323 | 0.907 ± 0.130 | 0.569 ± 0.604 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.476 ± 0.553 | 0.775 ± 0.371 | 0.562 ± 0.638 |
| 0.05 | 8192 | Spectral signature | 0.074 ± 0.142 | 0.519 ± 0.125 | 0.069 ± 0.114 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.934 ± 0.036 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.900 ± 0.082 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.055 ± 0.073 | 0.502 ± 0.127 | 0.015 ± 0.043 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.228 ± 0.028 | 0.594 ± 0.036 | 0.076 ± 0.043 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.229 ± 0.020 | 0.594 ± 0.052 | 0.087 ± 0.033 |
| 0.1 | 128 | Spectral signature | 0.102 ± 0.044 | 0.476 ± 0.062 | 0.058 ± 0.049 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.308 ± 0.075 | 0.733 ± 0.084 | 0.204 ± 0.175 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.310 ± 0.072 | 0.735 ± 0.081 | 0.171 ± 0.138 |
| 0.1 | 1024 | Spectral signature | 0.210 ± 0.084 | 0.594 ± 0.104 | 0.135 ± 0.114 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.899 ± 0.054 | 0.984 ± 0.010 | 0.927 ± 0.042 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.887 ± 0.048 | 0.980 ± 0.010 | 0.920 ± 0.057 |
| 0.1 | 8192 | Spectral signature | 0.193 ± 0.027 | 0.562 ± 0.040 | 0.080 ± 0.065 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.937 ± 0.040 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.936 ± 0.034 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.219 ± 0.046 | 0.509 ± 0.062 | 0.055 ± 0.042 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0040 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.288, 1024 shots: 0.432, 8192 shots: 0.910, None shots: 0.944 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

