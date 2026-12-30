# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9670 | 1.0000 | 0.0000 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.626 | 0.895 | 0.552 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.609 | 0.905 | 0.566 |
| Spectral signature | 128 | 0.469 | 0.773 | 0.320 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.900 | 0.992 | 0.956 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.888 | 0.991 | 0.948 |
| Spectral signature | 1024 | 0.718 | 0.957 | 0.842 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.976 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.976 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.757 | 0.985 | 0.922 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.979 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.864 | 1.000 | 1.000 |
| Spectral signature | exact | 0.757 | 0.988 | 0.940 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.049 ± 0.013 | 0.775 ± 0.089 | 0.160 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.046 ± 0.017 | 0.758 ± 0.051 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.579 ± 0.162 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.070 ± 0.003 | 0.912 ± 0.079 | 0.520 ± 0.283 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.066 ± 0.004 | 0.962 ± 0.022 | 0.760 ± 0.272 |
| 0.01 | 1024 | Spectral signature | 0.738 ± 0.085 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.091 ± 0.011 | 0.968 ± 0.023 | 0.760 ± 0.324 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.437 ± 0.589 | 0.984 ± 0.025 | 0.880 ± 0.222 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.856 ± 0.132 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.734 ± 0.197 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.221 ± 0.068 | 0.817 ± 0.141 | 0.312 ± 0.277 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.214 ± 0.114 | 0.786 ± 0.238 | 0.336 ± 0.287 |
| 0.05 | 128 | Spectral signature | 0.343 ± 0.094 | 0.789 ± 0.138 | 0.416 ± 0.134 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.564 ± 0.201 | 0.983 ± 0.022 | 0.944 ± 0.057 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.680 ± 0.306 | 0.990 ± 0.015 | 0.960 ± 0.086 |
| 0.05 | 1024 | Spectral signature | 0.743 ± 0.060 | 0.986 ± 0.020 | 0.976 ± 0.027 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.975 ± 0.033 | 0.999 ± 0.001 | 0.992 ± 0.022 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.963 ± 0.040 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.794 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.891 ± 0.127 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.872 ± 0.123 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.425 ± 0.041 | 0.865 ± 0.040 | 0.465 ± 0.103 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.426 ± 0.056 | 0.883 ± 0.027 | 0.500 ± 0.135 |
| 0.1 | 128 | Spectral signature | 0.409 ± 0.076 | 0.780 ± 0.059 | 0.365 ± 0.081 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.848 ± 0.049 | 0.991 ± 0.005 | 0.958 ± 0.035 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.899 ± 0.042 | 0.994 ± 0.004 | 0.973 ± 0.040 |
| 0.1 | 1024 | Spectral signature | 0.738 ± 0.041 | 0.980 ± 0.011 | 0.919 ± 0.049 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.981 ± 0.015 | 0.999 ± 0.001 | 0.996 ± 0.011 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.973 ± 0.011 | 0.999 ± 0.001 | 0.996 ± 0.011 |
| 0.1 | 8192 | Spectral signature | 0.797 ± 0.009 | 0.999 ± 0.003 | 0.996 ± 0.011 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.912 ± 0.127 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.877 ± 0.142 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0200 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.626, 1024 shots: 0.900, 8192 shots: 0.976, None shots: 0.979 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

