# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 1.0000 | 1.0000 | 0.9860 | 0.751 (0.739–0.779) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.482 | 0.801 | 0.332 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.419 | 0.776 | 0.248 |
| Spectral signature | 128 | 0.381 | 0.685 | 0.228 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.951 | 0.997 | 0.980 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.933 | 0.994 | 0.972 |
| Spectral signature | 1024 | 0.707 | 0.951 | 0.792 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.986 | 0.994 | 0.978 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.983 | 0.996 | 0.980 |
| Spectral signature | 8192 | 0.778 | 0.991 | 0.960 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | exact | 0.987 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.957 | 0.992 | 0.974 |
| Spectral signature | exact | 0.800 | 1.000 | 1.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.051 ± 0.009 | 0.779 ± 0.062 | 0.160 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.011 | 0.668 ± 0.190 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.555 ± 0.213 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.074 ± 0.007 | 0.897 ± 0.036 | 0.320 ± 0.283 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.065 ± 0.017 | 0.882 ± 0.060 | 0.240 ± 0.324 |
| 0.01 | 1024 | Spectral signature | 0.369 ± 0.218 | 0.948 ± 0.068 | 0.720 ± 0.377 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.098 ± 0.008 | 0.878 ± 0.033 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.089 ± 0.015 | 0.876 ± 0.042 | 0.080 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.615 ± 0.234 | 0.993 ± 0.014 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.098 ± 0.040 | 0.850 ± 0.040 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.708 ± 0.105 | 0.997 ± 0.005 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.176 ± 0.024 | 0.726 ± 0.021 | 0.169 ± 0.087 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.136 ± 0.051 | 0.647 ± 0.161 | 0.123 ± 0.104 |
| 0.05 | 128 | Spectral signature | 0.105 ± 0.079 | 0.613 ± 0.057 | 0.092 ± 0.072 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.397 ± 0.034 | 0.958 ± 0.021 | 0.700 ± 0.215 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.427 ± 0.273 | 0.940 ± 0.056 | 0.546 ± 0.416 |
| 0.05 | 1024 | Spectral signature | 0.665 ± 0.088 | 0.974 ± 0.021 | 0.885 ± 0.112 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.952 ± 0.095 | 0.998 ± 0.003 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.794 ± 0.017 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.975 ± 0.057 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.958 ± 0.069 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.336 ± 0.060 | 0.771 ± 0.065 | 0.243 ± 0.116 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.281 ± 0.167 | 0.683 ± 0.251 | 0.200 ± 0.154 |
| 0.1 | 128 | Spectral signature | 0.251 ± 0.110 | 0.677 ± 0.096 | 0.179 ± 0.094 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.908 ± 0.015 | 0.997 ± 0.001 | 0.986 ± 0.010 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.883 ± 0.051 | 0.995 ± 0.004 | 0.975 ± 0.025 |
| 0.1 | 1024 | Spectral signature | 0.711 ± 0.023 | 0.971 ± 0.010 | 0.861 ± 0.040 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 0.998 ± 0.003 | 0.993 ± 0.012 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 0.997 ± 0.006 | 0.993 ± 0.012 |
| 0.1 | 8192 | Spectral signature | 0.794 ± 0.010 | 0.999 ± 0.001 | 0.993 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 0.994 ± 0.010 | 0.993 ± 0.012 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.983 ± 0.019 | 0.999 ± 0.002 | 0.993 ± 0.012 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0130 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.482, 1024 shots: 0.951, 8192 shots: 0.986, None shots: 0.987 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

