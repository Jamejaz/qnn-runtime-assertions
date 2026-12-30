# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9870 | 1.0000 | 0.5360 | 0.900 (0.895–0.910) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.725 | 0.936 | 0.764 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.695 | 0.931 | 0.738 |
| Spectral signature | 128 | 0.555 | 0.831 | 0.474 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.959 | 0.990 | 0.974 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.945 | 0.990 | 0.968 |
| Spectral signature | 1024 | 0.722 | 0.954 | 0.870 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.979 | 0.997 | 0.982 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.975 | 1.000 | 0.998 |
| Spectral signature | 8192 | 0.755 | 0.968 | 0.938 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.979 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.937 | 1.000 | 1.000 |
| Spectral signature | exact | 0.757 | 0.972 | 0.946 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.056 ± 0.010 | 0.846 ± 0.062 | 0.360 ± 0.272 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.054 ± 0.019 | 0.763 ± 0.159 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.154 ± 0.191 | 0.839 ± 0.112 | 0.400 ± 0.176 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.081 ± 0.009 | 0.953 ± 0.022 | 0.640 ± 0.509 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.075 ± 0.011 | 0.956 ± 0.027 | 0.640 ± 0.324 |
| 0.01 | 1024 | Spectral signature | 0.646 ± 0.160 | 0.993 ± 0.013 | 0.920 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.095 ± 0.012 | 0.891 ± 0.018 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.456 ± 0.617 | 0.926 ± 0.086 | 0.400 ± 0.680 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.095 ± 0.048 | 0.882 ± 0.051 | 0.080 ± 0.136 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.265 ± 0.013 | 0.884 ± 0.039 | 0.415 ± 0.207 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.279 ± 0.036 | 0.891 ± 0.035 | 0.485 ± 0.193 |
| 0.05 | 128 | Spectral signature | 0.455 ± 0.106 | 0.845 ± 0.042 | 0.562 ± 0.146 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.923 ± 0.115 | 0.998 ± 0.006 | 0.992 ± 0.021 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.917 ± 0.146 | 0.997 ± 0.006 | 0.992 ± 0.021 |
| 0.05 | 1024 | Spectral signature | 0.757 ± 0.079 | 0.988 ± 0.025 | 0.954 ± 0.104 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.992 ± 0.013 | 0.997 ± 0.009 | 0.992 ± 0.021 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.988 ± 0.022 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.794 ± 0.017 | 0.994 ± 0.016 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.955 ± 0.051 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 0.994 ± 0.018 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.466 ± 0.055 | 0.888 ± 0.029 | 0.511 ± 0.155 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.472 ± 0.081 | 0.895 ± 0.044 | 0.519 ± 0.190 |
| 0.1 | 128 | Spectral signature | 0.495 ± 0.056 | 0.831 ± 0.059 | 0.489 ± 0.087 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.951 ± 0.020 | 0.994 ± 0.006 | 0.970 ± 0.035 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.951 ± 0.026 | 0.997 ± 0.002 | 0.985 ± 0.019 |
| 0.1 | 1024 | Spectral signature | 0.753 ± 0.024 | 0.982 ± 0.010 | 0.926 ± 0.036 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.989 ± 0.013 | 1.000 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.987 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.794 ± 0.010 | 0.993 ± 0.011 | 0.993 ± 0.013 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.991 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.983 ± 0.025 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.993 ± 0.012 | 0.993 ± 0.013 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0000 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.725, 1024 shots: 0.959, 8192 shots: 0.979, None shots: 0.979 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

