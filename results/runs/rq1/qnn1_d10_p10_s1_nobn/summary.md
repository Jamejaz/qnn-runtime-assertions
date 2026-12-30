# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9822 | 1.0000 | 0.9981 | 0.020 (0.001–0.057) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.769 | 0.919 | 0.638 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 128 | 0.698 | 0.891 | 0.476 |
| Spectral signature | 128 | 0.476 | 0.642 | 0.122 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.942 | 0.993 | 0.971 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.853 | 0.983 | 0.888 |
| Spectral signature | 1024 | 0.601 | 0.795 | 0.298 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.970 | 0.998 | 0.994 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.870 | 0.990 | 0.946 |
| Spectral signature | 8192 | 0.627 | 0.832 | 0.406 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.975 | 0.999 | 0.996 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.872 | 0.991 | 0.953 |
| Spectral signature | exact | 0.634 | 0.838 | 0.412 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.049 ± 0.017 | 0.832 ± 0.103 | 0.180 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.004 | 0.709 ± 0.048 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.501 ± 0.053 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.062 ± 0.015 | 0.869 ± 0.072 | 0.220 ± 0.283 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.075 ± 0.004 | 0.915 ± 0.021 | 0.260 ± 0.142 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.517 ± 0.123 | 0.100 ± 0.088 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.073 ± 0.004 | 0.936 ± 0.011 | 0.520 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.069 ± 0.018 | 0.890 ± 0.080 | 0.260 ± 0.257 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.630 ± 0.095 | 0.120 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.076 ± 0.004 | 0.947 ± 0.005 | 0.560 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.075 ± 0.001 | 0.907 ± 0.030 | 0.220 ± 0.239 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.608 ± 0.089 | 0.140 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.227 ± 0.043 | 0.863 ± 0.040 | 0.361 ± 0.155 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.194 ± 0.036 | 0.807 ± 0.064 | 0.251 ± 0.177 |
| 0.05 | 128 | Spectral signature | 0.110 ± 0.076 | 0.592 ± 0.120 | 0.118 ± 0.084 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.373 ± 0.032 | 0.970 ± 0.017 | 0.827 ± 0.132 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.336 ± 0.035 | 0.954 ± 0.012 | 0.682 ± 0.139 |
| 0.05 | 1024 | Spectral signature | 0.302 ± 0.160 | 0.785 ± 0.102 | 0.345 ± 0.238 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.357 ± 0.019 | 0.964 ± 0.008 | 0.776 ± 0.136 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.352 ± 0.022 | 0.962 ± 0.008 | 0.757 ± 0.095 |
| 0.05 | 8192 | Spectral signature | 0.422 ± 0.152 | 0.855 ± 0.068 | 0.514 ± 0.245 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.377 ± 0.036 | 0.974 ± 0.014 | 0.859 ± 0.088 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.366 ± 0.021 | 0.965 ± 0.006 | 0.780 ± 0.092 |
| 0.05 | None | Spectral signature | 0.422 ± 0.117 | 0.869 ± 0.045 | 0.529 ± 0.160 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.427 ± 0.087 | 0.885 ± 0.044 | 0.448 ± 0.186 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.365 ± 0.112 | 0.835 ± 0.081 | 0.320 ± 0.235 |
| 0.1 | 128 | Spectral signature | 0.221 ± 0.040 | 0.612 ± 0.054 | 0.111 ± 0.053 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.740 ± 0.060 | 0.991 ± 0.004 | 0.956 ± 0.027 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.622 ± 0.049 | 0.980 ± 0.007 | 0.881 ± 0.061 |
| 0.1 | 1024 | Spectral signature | 0.628 ± 0.036 | 0.935 ± 0.011 | 0.704 ± 0.092 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.906 ± 0.028 | 0.998 ± 0.001 | 0.994 ± 0.006 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.638 ± 0.030 | 0.987 ± 0.004 | 0.928 ± 0.015 |
| 0.1 | 8192 | Spectral signature | 0.695 ± 0.030 | 0.964 ± 0.009 | 0.841 ± 0.052 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.920 ± 0.017 | 0.998 ± 0.001 | 0.998 ± 0.005 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.638 ± 0.005 | 0.989 ± 0.002 | 0.943 ± 0.015 |
| 0.1 | None | Spectral signature | 0.704 ± 0.025 | 0.968 ± 0.008 | 0.833 ± 0.057 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0012 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.769, 1024 shots: 0.942, 8192 shots: 0.970, None shots: 0.975 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

