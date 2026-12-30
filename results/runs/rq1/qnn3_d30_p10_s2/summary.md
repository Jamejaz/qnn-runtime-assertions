# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN3-30, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9668 | 0.9625 | 0.9972 | 1.0000 | 0.362 (0.249–0.512) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.860 | 0.973 | 0.855 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.832 | 0.957 | 0.788 |
| Spectral signature | 128 | 0.560 | 0.752 | 0.357 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.980 | 0.999 | 0.997 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.939 | 0.995 | 0.973 |
| Spectral signature | 1024 | 0.625 | 0.829 | 0.531 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.988 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.955 | 0.998 | 0.990 |
| Spectral signature | 8192 | 0.634 | 0.842 | 0.560 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.989 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.953 | 0.998 | 0.991 |
| Spectral signature | exact | 0.634 | 0.844 | 0.567 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.048 ± 0.014 | 0.815 ± 0.113 | 0.260 ± 0.286 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.030 | 0.534 ± 0.383 | 0.160 ± 0.286 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.498 ± 0.123 | 0.080 ± 0.162 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.038 ± 0.015 | 0.661 ± 0.184 | 0.060 ± 0.167 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.014 ± 0.034 | 0.371 ± 0.399 | 0.100 ± 0.278 |
| 0.01 | 1024 | Spectral signature | 0.032 ± 0.089 | 0.498 ± 0.110 | 0.100 ± 0.124 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.048 ± 0.015 | 0.747 ± 0.078 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.001 ± 0.004 | 0.186 ± 0.059 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.089 | 0.485 ± 0.105 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.047 ± 0.017 | 0.755 ± 0.110 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.001 ± 0.003 | 0.187 ± 0.029 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.032 ± 0.089 | 0.492 ± 0.096 | 0.100 ± 0.124 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.297 ± 0.033 | 0.912 ± 0.018 | 0.600 ± 0.095 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.295 ± 0.027 | 0.930 ± 0.014 | 0.616 ± 0.087 |
| 0.05 | 128 | Spectral signature | 0.139 ± 0.086 | 0.591 ± 0.099 | 0.141 ± 0.093 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.766 ± 0.174 | 0.971 ± 0.023 | 0.894 ± 0.044 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.881 ± 0.058 | 0.985 ± 0.018 | 0.945 ± 0.053 |
| 0.05 | 1024 | Spectral signature | 0.126 ± 0.107 | 0.571 ± 0.055 | 0.141 ± 0.145 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.885 ± 0.064 | 0.983 ± 0.019 | 0.941 ± 0.038 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.907 ± 0.052 | 0.995 ± 0.003 | 0.961 ± 0.017 |
| 0.05 | 8192 | Spectral signature | 0.135 ± 0.109 | 0.550 ± 0.093 | 0.149 ± 0.153 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.886 ± 0.031 | 0.992 ± 0.015 | 0.976 ± 0.040 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.911 ± 0.051 | 0.993 ± 0.011 | 0.976 ± 0.032 |
| 0.05 | None | Spectral signature | 0.139 ± 0.106 | 0.557 ± 0.092 | 0.153 ± 0.152 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.555 ± 0.029 | 0.929 ± 0.023 | 0.665 ± 0.100 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.560 ± 0.030 | 0.941 ± 0.015 | 0.694 ± 0.045 |
| 0.1 | 128 | Spectral signature | 0.341 ± 0.200 | 0.686 ± 0.173 | 0.335 ± 0.246 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.948 ± 0.010 | 0.998 ± 0.001 | 0.996 ± 0.006 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.918 ± 0.012 | 0.996 ± 0.001 | 0.980 ± 0.010 |
| 0.1 | 1024 | Spectral signature | 0.533 ± 0.272 | 0.856 ± 0.180 | 0.607 ± 0.352 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.971 ± 0.014 | 0.998 ± 0.002 | 0.993 ± 0.010 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.956 ± 0.020 | 0.998 ± 0.002 | 0.989 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.486 ± 0.263 | 0.820 ± 0.213 | 0.504 ± 0.410 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.957 ± 0.026 | 0.997 ± 0.006 | 0.987 ± 0.025 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.957 ± 0.020 | 0.998 ± 0.001 | 0.993 ± 0.010 |
| 0.1 | None | Spectral signature | 0.492 ± 0.239 | 0.835 ± 0.171 | 0.513 ± 0.372 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9972, CA drop=+0.0043 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.860, 1024 shots: 0.980, 8192 shots: 0.988, None shots: 0.989 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

