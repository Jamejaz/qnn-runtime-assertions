# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9930 | 1.0000 | 0.0920 | 0.990 (0.987–0.992) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 128 | 0.390 | 0.705 | 0.164 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 128 | 0.387 | 0.701 | 0.162 |
| Spectral signature | 128 | 0.194 | 0.490 | 0.060 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.657 | 0.917 | 0.606 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.647 | 0.929 | 0.632 |
| Spectral signature | 1024 | 0.528 | 0.808 | 0.444 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.941 | 0.996 | 0.982 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.938 | 0.993 | 0.980 |
| Spectral signature | 8192 | 0.706 | 0.942 | 0.812 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.996 | 0.998 | 0.992 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.984 | 0.997 | 0.992 |
| Spectral signature | exact | 0.741 | 0.964 | 0.914 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.011 | 0.704 ± 0.076 | 0.160 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.005 | 0.622 ± 0.149 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.511 ± 0.165 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.062 ± 0.014 | 0.881 ± 0.103 | 0.400 ± 0.351 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.064 ± 0.010 | 0.889 ± 0.102 | 0.360 ± 0.324 |
| 0.01 | 1024 | Spectral signature | 0.308 ± 0.234 | 0.927 ± 0.071 | 0.680 ± 0.377 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.084 ± 0.007 | 0.907 ± 0.044 | 0.280 ± 0.283 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.071 ± 0.007 | 0.870 ± 0.038 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.554 ± 0.218 | 0.984 ± 0.014 | 0.880 ± 0.222 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.878 ± 0.155 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.074 ± 0.016 | 0.809 ± 0.033 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.708 ± 0.105 | 0.997 ± 0.005 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.152 ± 0.026 | 0.686 ± 0.052 | 0.169 ± 0.133 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.043 | 0.661 ± 0.086 | 0.138 ± 0.129 |
| 0.05 | 128 | Spectral signature | 0.062 ± 0.060 | 0.501 ± 0.038 | 0.054 ± 0.054 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.286 ± 0.046 | 0.910 ± 0.071 | 0.477 ± 0.231 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.278 ± 0.009 | 0.916 ± 0.030 | 0.531 ± 0.212 |
| 0.05 | 1024 | Spectral signature | 0.468 ± 0.136 | 0.888 ± 0.033 | 0.585 ± 0.170 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.344 ± 0.003 | 0.937 ± 0.012 | 0.523 ± 0.110 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.303 ± 0.013 | 0.931 ± 0.033 | 0.469 ± 0.247 |
| 0.05 | 8192 | Spectral signature | 0.695 ± 0.021 | 0.977 ± 0.014 | 0.900 ± 0.054 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 0.993 ± 0.019 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 0.996 ± 0.012 | 0.992 ± 0.021 |
| 0.05 | None | Spectral signature | 0.757 ± 0.021 | 0.993 ± 0.012 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.290 ± 0.053 | 0.701 ± 0.050 | 0.150 ± 0.066 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.282 ± 0.040 | 0.693 ± 0.071 | 0.179 ± 0.100 |
| 0.1 | 128 | Spectral signature | 0.134 ± 0.067 | 0.483 ± 0.053 | 0.050 ± 0.043 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.470 ± 0.089 | 0.897 ± 0.076 | 0.536 ± 0.206 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.475 ± 0.060 | 0.912 ± 0.056 | 0.511 ± 0.179 |
| 0.1 | 1024 | Spectral signature | 0.537 ± 0.037 | 0.872 ± 0.024 | 0.557 ± 0.073 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.822 ± 0.090 | 0.989 ± 0.014 | 0.971 ± 0.040 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.910 ± 0.060 | 0.995 ± 0.006 | 0.982 ± 0.031 |
| 0.1 | 8192 | Spectral signature | 0.731 ± 0.029 | 0.980 ± 0.012 | 0.904 ± 0.046 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 0.993 ± 0.012 | 0.993 ± 0.012 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 0.996 ± 0.007 | 0.993 ± 0.012 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.993 ± 0.010 | 0.993 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0040 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.390, 1024 shots: 0.657, 8192 shots: 0.941, None shots: 0.996 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

