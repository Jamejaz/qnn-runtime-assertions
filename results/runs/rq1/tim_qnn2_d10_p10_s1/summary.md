# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9930 | 1.0000 | 1.0000 | 0.512 (0.449–0.573) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 128 | 0.562 | 0.864 | 0.462 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.532 | 0.841 | 0.406 |
| Spectral signature | 128 | 0.416 | 0.707 | 0.298 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.933 | 0.995 | 0.976 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.927 | 0.995 | 0.970 |
| Spectral signature | 1024 | 0.675 | 0.925 | 0.760 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 8192 | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 8192 | 1.000 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.781 | 0.992 | 0.950 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| Spectral signature | exact | 0.800 | 1.000 | 1.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.054 ± 0.023 | 0.803 ± 0.178 | 0.240 ± 0.324 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.040 ± 0.023 | 0.722 ± 0.161 | 0.160 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.510 ± 0.149 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.065 ± 0.010 | 0.847 ± 0.082 | 0.200 ± 0.176 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.055 ± 0.007 | 0.792 ± 0.059 | 0.080 ± 0.222 |
| 0.01 | 1024 | Spectral signature | 0.123 ± 0.160 | 0.722 ± 0.076 | 0.240 ± 0.272 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.604 ± 0.613 | 0.905 ± 0.164 | 0.600 ± 0.680 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.244 ± 0.448 | 0.893 ± 0.093 | 0.320 ± 0.515 |
| 0.01 | 8192 | Spectral signature | 0.154 ± 0.234 | 0.779 ± 0.173 | 0.360 ± 0.324 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.132 ± 0.001 | 0.922 ± 0.016 | 0.080 ± 0.136 |
| 0.01 | None | Spectral signature | 0.062 ± 0.171 | 0.834 ± 0.122 | 0.400 ± 0.176 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.198 ± 0.041 | 0.782 ± 0.064 | 0.223 ± 0.078 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.170 ± 0.049 | 0.696 ± 0.102 | 0.138 ± 0.129 |
| 0.05 | 128 | Spectral signature | 0.098 ± 0.068 | 0.559 ± 0.068 | 0.092 ± 0.064 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.704 ± 0.405 | 0.986 ± 0.030 | 0.892 ± 0.273 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.559 ± 0.430 | 0.945 ± 0.089 | 0.746 ± 0.412 |
| 0.05 | 1024 | Spectral signature | 0.535 ± 0.166 | 0.906 ± 0.054 | 0.685 ± 0.222 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.738 ± 0.090 | 0.989 ± 0.016 | 0.923 ± 0.112 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.763 ± 0.068 | 0.997 ± 0.005 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.351 ± 0.020 | 0.777 ± 0.013 | 0.243 ± 0.100 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.284 ± 0.045 | 0.719 ± 0.066 | 0.146 ± 0.102 |
| 0.1 | 128 | Spectral signature | 0.189 ± 0.108 | 0.589 ± 0.123 | 0.136 ± 0.109 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.934 ± 0.032 | 0.988 ± 0.009 | 0.946 ± 0.031 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.933 ± 0.047 | 0.988 ± 0.009 | 0.964 ± 0.031 |
| 0.1 | 1024 | Spectral signature | 0.663 ± 0.041 | 0.941 ± 0.023 | 0.782 ± 0.057 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.996 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.797 ± 0.008 | 0.999 ± 0.002 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.562, 1024 shots: 0.933, 8192 shots: 1.000, None shots: 1.000 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

