# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9980 | 1.0000 | 0.0580 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.672 | 0.922 | 0.670 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.667 | 0.917 | 0.672 |
| Spectral signature | 128 | 0.502 | 0.805 | 0.428 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.934 | 0.988 | 0.956 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.936 | 0.989 | 0.962 |
| Spectral signature | 1024 | 0.707 | 0.947 | 0.842 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.917 | 0.998 | 0.990 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.918 | 0.998 | 0.992 |
| Spectral signature | 8192 | 0.738 | 0.965 | 0.904 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.997 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | exact | 0.881 | 0.999 | 1.000 |
| Spectral signature | exact | 0.747 | 0.965 | 0.932 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.054 ± 0.010 | 0.857 ± 0.063 | 0.240 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.057 ± 0.013 | 0.827 ± 0.104 | 0.160 ± 0.208 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.589 ± 0.239 | 0.200 ± 0.176 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.073 ± 0.008 | 0.944 ± 0.047 | 0.680 ± 0.377 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.065 ± 0.007 | 0.942 ± 0.030 | 0.360 ± 0.408 |
| 0.01 | 1024 | Spectral signature | 0.677 ± 0.171 | 0.997 ± 0.007 | 1.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.257 ± 0.439 | 0.964 ± 0.026 | 0.720 ± 0.222 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.804 ± 0.472 | 0.998 ± 0.004 | 1.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.738 ± 0.085 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.856 ± 0.132 | 0.997 ± 0.008 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.284 ± 0.420 | 0.964 ± 0.023 | 0.640 ± 0.478 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.227 ± 0.041 | 0.820 ± 0.078 | 0.323 ± 0.153 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.220 ± 0.055 | 0.800 ± 0.094 | 0.238 ± 0.114 |
| 0.05 | 128 | Spectral signature | 0.185 ± 0.076 | 0.643 ± 0.066 | 0.208 ± 0.110 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.836 ± 0.231 | 0.982 ± 0.015 | 0.892 ± 0.062 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.837 ± 0.215 | 0.986 ± 0.015 | 0.908 ± 0.080 |
| 0.05 | 1024 | Spectral signature | 0.683 ± 0.057 | 0.971 ± 0.015 | 0.877 ± 0.062 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.897 ± 0.055 | 0.999 ± 0.003 | 0.992 ± 0.021 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.896 ± 0.070 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.800 ± 0.000 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.953 ± 0.081 | 1.000 ± 0.001 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.870 ± 0.097 | 0.997 ± 0.003 | 0.977 ± 0.043 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.421 ± 0.035 | 0.865 ± 0.041 | 0.444 ± 0.084 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.430 ± 0.046 | 0.865 ± 0.040 | 0.444 ± 0.110 |
| 0.1 | 128 | Spectral signature | 0.365 ± 0.073 | 0.728 ± 0.062 | 0.320 ± 0.120 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.920 ± 0.027 | 0.991 ± 0.006 | 0.949 ± 0.025 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.916 ± 0.029 | 0.992 ± 0.006 | 0.956 ± 0.026 |
| 0.1 | 1024 | Spectral signature | 0.721 ± 0.027 | 0.971 ± 0.007 | 0.884 ± 0.038 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.903 ± 0.059 | 0.999 ± 0.001 | 0.993 ± 0.012 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.923 ± 0.042 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.797 ± 0.010 | 0.998 ± 0.001 | 0.989 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.972 ± 0.066 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.875 ± 0.038 | 0.997 ± 0.002 | 0.985 ± 0.010 |
| 0.1 | None | Spectral signature | 0.803 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0020 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.672, 1024 shots: 0.936, 8192 shots: 0.918, None shots: 0.997 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

