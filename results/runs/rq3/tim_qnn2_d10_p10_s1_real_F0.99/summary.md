# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9990 | 1.0000 | 0.2920 | 0.990 (0.990–0.990) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.380 | 0.713 | 0.154 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.155 | 0.350 | 0.010 |
| Spectral signature | 128 | 0.243 | 0.524 | 0.064 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.712 | 0.947 | 0.718 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.696 | 0.950 | 0.754 |
| Spectral signature | 1024 | 0.566 | 0.840 | 0.510 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.977 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.988 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.763 | 0.984 | 0.904 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | exact | 0.990 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.997 | 1.000 | 1.000 |
| Spectral signature | exact | 0.800 | 1.000 | 1.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.046 ± 0.012 | 0.820 ± 0.094 | 0.240 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.015 | 0.661 ± 0.163 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.472 ± 0.224 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.059 ± 0.014 | 0.910 ± 0.046 | 0.360 ± 0.272 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.056 ± 0.013 | 0.908 ± 0.051 | 0.480 ± 0.416 |
| 0.01 | 1024 | Spectral signature | 0.308 ± 0.135 | 0.873 ± 0.143 | 0.600 ± 0.393 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.085 ± 0.006 | 0.948 ± 0.013 | 0.560 ± 0.208 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.078 ± 0.007 | 0.939 ± 0.043 | 0.600 ± 0.465 |
| 0.01 | 8192 | Spectral signature | 0.677 ± 0.105 | 0.993 ± 0.015 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.088 ± 0.009 | 0.854 ± 0.012 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.147 ± 0.029 | 0.666 ± 0.037 | 0.138 ± 0.072 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.145 ± 0.050 | 0.633 ± 0.118 | 0.123 ± 0.119 |
| 0.05 | 128 | Spectral signature | 0.080 ± 0.079 | 0.497 ± 0.083 | 0.069 ± 0.085 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.292 ± 0.067 | 0.901 ± 0.051 | 0.438 ± 0.261 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.277 ± 0.073 | 0.919 ± 0.039 | 0.615 ± 0.139 |
| 0.05 | 1024 | Spectral signature | 0.449 ± 0.128 | 0.856 ± 0.090 | 0.592 ± 0.231 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.637 ± 0.227 | 0.991 ± 0.016 | 0.954 ± 0.104 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.935 ± 0.051 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.763 ± 0.042 | 0.995 ± 0.004 | 0.969 ± 0.040 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.275 ± 0.034 | 0.687 ± 0.050 | 0.139 ± 0.059 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.253 ± 0.070 | 0.646 ± 0.082 | 0.132 ± 0.120 |
| 0.1 | 128 | Spectral signature | 0.120 ± 0.056 | 0.479 ± 0.088 | 0.046 ± 0.051 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.555 ± 0.059 | 0.936 ± 0.031 | 0.689 ± 0.124 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.537 ± 0.061 | 0.943 ± 0.018 | 0.704 ± 0.053 |
| 0.1 | 1024 | Spectral signature | 0.517 ± 0.063 | 0.867 ± 0.043 | 0.568 ± 0.112 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.961 ± 0.031 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.972 ± 0.028 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.791 ± 0.010 | 0.997 ± 0.004 | 0.989 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 0.999 ± 0.003 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.380, 1024 shots: 0.712, 8192 shots: 0.988, None shots: 0.997 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

