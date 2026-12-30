# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9930 | 0.9800 | 0.0480 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.644 | 0.915 | 0.606 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.620 | 0.909 | 0.614 |
| Spectral signature | 128 | 0.491 | 0.770 | 0.386 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.939 | 0.991 | 0.958 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.929 | 0.991 | 0.952 |
| Spectral signature | 1024 | 0.712 | 0.948 | 0.838 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.959 | 0.998 | 0.990 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.954 | 0.998 | 0.988 |
| Spectral signature | 8192 | 0.741 | 0.967 | 0.916 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.945 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| Spectral signature | exact | 0.749 | 0.970 | 0.936 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.048 ± 0.013 | 0.737 ± 0.130 | 0.120 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.047 ± 0.024 | 0.725 ± 0.260 | 0.160 ± 0.208 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.490 ± 0.126 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.072 ± 0.013 | 0.948 ± 0.028 | 0.560 ± 0.272 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.068 ± 0.009 | 0.961 ± 0.027 | 0.840 ± 0.208 |
| 0.01 | 1024 | Spectral signature | 0.646 ± 0.085 | 0.985 ± 0.020 | 0.880 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.435 ± 0.580 | 0.971 ± 0.036 | 0.760 ± 0.324 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.956 ± 0.076 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.956 ± 0.076 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.775 ± 0.475 | 0.978 ± 0.060 | 0.800 ± 0.555 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.215 ± 0.056 | 0.788 ± 0.122 | 0.346 ± 0.197 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.236 ± 0.047 | 0.829 ± 0.086 | 0.362 ± 0.199 |
| 0.05 | 128 | Spectral signature | 0.234 ± 0.174 | 0.700 ± 0.157 | 0.277 ± 0.249 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.607 ± 0.330 | 0.975 ± 0.022 | 0.877 ± 0.124 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.764 ± 0.280 | 0.986 ± 0.016 | 0.931 ± 0.092 |
| 0.05 | 1024 | Spectral signature | 0.683 ± 0.073 | 0.971 ± 0.020 | 0.869 ± 0.093 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.926 ± 0.050 | 0.998 ± 0.005 | 0.992 ± 0.021 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.928 ± 0.059 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.794 ± 0.017 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.887 ± 0.058 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.911 ± 0.112 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.426 ± 0.039 | 0.851 ± 0.041 | 0.433 ± 0.144 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.400 ± 0.081 | 0.841 ± 0.071 | 0.364 ± 0.208 |
| 0.1 | 128 | Spectral signature | 0.388 ± 0.092 | 0.739 ± 0.083 | 0.327 ± 0.170 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.917 ± 0.023 | 0.989 ± 0.010 | 0.945 ± 0.050 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.916 ± 0.026 | 0.993 ± 0.007 | 0.956 ± 0.047 |
| 0.1 | 1024 | Spectral signature | 0.727 ± 0.039 | 0.969 ± 0.018 | 0.898 ± 0.052 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.957 ± 0.014 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.961 ± 0.016 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.782 ± 0.010 | 0.995 ± 0.002 | 0.975 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.913 ± 0.029 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.803 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9800, CA drop=+0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.644, 1024 shots: 0.939, 8192 shots: 0.959, None shots: 1.000 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

