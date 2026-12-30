# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9960 | 1.0000 | 0.0820 | 0.990 (0.990–0.990) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.386 | 0.710 | 0.162 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.378 | 0.707 | 0.152 |
| Spectral signature | 128 | 0.274 | 0.592 | 0.130 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.768 | 0.968 | 0.844 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.683 | 0.946 | 0.698 |
| Spectral signature | 1024 | 0.595 | 0.865 | 0.496 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.939 | 0.999 | 0.996 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.898 | 0.997 | 0.984 |
| Spectral signature | 8192 | 0.747 | 0.966 | 0.890 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.883 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.990 | 1.000 | 1.000 |
| Spectral signature | exact | 0.776 | 0.981 | 0.970 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.037 ± 0.006 | 0.715 ± 0.101 | 0.040 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.041 ± 0.017 | 0.737 ± 0.135 | 0.240 ± 0.408 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.610 ± 0.233 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.058 ± 0.009 | 0.851 ± 0.052 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.053 ± 0.010 | 0.837 ± 0.061 | 0.240 ± 0.272 |
| 0.01 | 1024 | Spectral signature | 0.185 ± 0.249 | 0.828 ± 0.095 | 0.400 ± 0.304 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.082 ± 0.014 | 0.888 ± 0.038 | 0.240 ± 0.208 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.076 ± 0.021 | 0.884 ± 0.013 | 0.120 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.615 ± 0.191 | 0.991 ± 0.015 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.870 ± 0.218 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.093 ± 0.046 | 0.855 ± 0.046 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.585 ± 0.160 | 0.988 ± 0.012 | 0.920 ± 0.136 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.180 ± 0.026 | 0.705 ± 0.053 | 0.131 ± 0.080 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.153 ± 0.055 | 0.650 ± 0.151 | 0.123 ± 0.085 |
| 0.05 | 128 | Spectral signature | 0.111 ± 0.103 | 0.538 ± 0.092 | 0.123 ± 0.124 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.313 ± 0.043 | 0.936 ± 0.030 | 0.577 ± 0.182 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.280 ± 0.035 | 0.928 ± 0.041 | 0.523 ± 0.174 |
| 0.05 | 1024 | Spectral signature | 0.462 ± 0.076 | 0.908 ± 0.051 | 0.600 ± 0.129 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.851 ± 0.162 | 0.994 ± 0.006 | 0.969 ± 0.062 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.929 ± 0.084 | 0.998 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.720 ± 0.044 | 0.983 ± 0.024 | 0.931 ± 0.052 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.966 ± 0.060 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.769 ± 0.027 | 0.992 ± 0.017 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.267 ± 0.028 | 0.686 ± 0.047 | 0.129 ± 0.036 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.267 ± 0.055 | 0.686 ± 0.064 | 0.118 ± 0.101 |
| 0.1 | 128 | Spectral signature | 0.151 ± 0.092 | 0.519 ± 0.103 | 0.075 ± 0.065 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.544 ± 0.081 | 0.932 ± 0.036 | 0.579 ± 0.205 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.502 ± 0.048 | 0.928 ± 0.017 | 0.618 ± 0.105 |
| 0.1 | 1024 | Spectral signature | 0.540 ± 0.046 | 0.887 ± 0.025 | 0.575 ± 0.053 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.937 ± 0.041 | 0.994 ± 0.014 | 0.964 ± 0.077 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.927 ± 0.037 | 0.997 ± 0.003 | 0.982 ± 0.016 |
| 0.1 | 8192 | Spectral signature | 0.774 ± 0.032 | 0.987 ± 0.012 | 0.961 ± 0.040 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.954 ± 0.055 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.994 ± 0.010 | 0.993 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0020 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.386, 1024 shots: 0.768, 8192 shots: 0.939, None shots: 0.990 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

