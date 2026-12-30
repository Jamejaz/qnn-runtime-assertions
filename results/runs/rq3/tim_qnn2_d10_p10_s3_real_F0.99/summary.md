# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9890 | 1.0000 | 0.2920 | 0.990 (0.989–0.991) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.388 | 0.701 | 0.194 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.370 | 0.683 | 0.148 |
| Spectral signature | 128 | 0.307 | 0.602 | 0.160 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.811 | 0.959 | 0.830 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.752 | 0.941 | 0.776 |
| Spectral signature | 1024 | 0.619 | 0.882 | 0.670 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.909 | 0.983 | 0.940 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.916 | 0.990 | 0.952 |
| Spectral signature | 8192 | 0.712 | 0.946 | 0.862 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.952 | 0.994 | 0.992 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.848 | 0.998 | 0.992 |
| Spectral signature | exact | 0.733 | 0.959 | 0.912 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.051 ± 0.013 | 0.775 ± 0.114 | 0.000 ± 0.000 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.042 ± 0.008 | 0.673 ± 0.084 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.511 ± 0.222 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.057 ± 0.018 | 0.825 ± 0.117 | 0.120 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.048 ± 0.014 | 0.757 ± 0.101 | 0.080 ± 0.222 |
| 0.01 | 1024 | Spectral signature | 0.431 ± 0.249 | 0.856 ± 0.132 | 0.640 ± 0.324 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.083 ± 0.012 | 0.903 ± 0.039 | 0.280 ± 0.283 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.078 ± 0.017 | 0.885 ± 0.046 | 0.240 ± 0.208 |
| 0.01 | 8192 | Spectral signature | 0.677 ± 0.105 | 0.991 ± 0.020 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.956 ± 0.076 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.028 ± 0.037 | 0.760 ± 0.069 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.175 ± 0.038 | 0.710 ± 0.067 | 0.208 ± 0.120 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.146 ± 0.029 | 0.642 ± 0.075 | 0.108 ± 0.092 |
| 0.05 | 128 | Spectral signature | 0.111 ± 0.092 | 0.581 ± 0.111 | 0.100 ± 0.115 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.252 ± 0.072 | 0.833 ± 0.105 | 0.369 ± 0.327 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.234 ± 0.014 | 0.818 ± 0.034 | 0.300 ± 0.133 |
| 0.05 | 1024 | Spectral signature | 0.566 ± 0.157 | 0.890 ± 0.111 | 0.715 ± 0.207 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.915 ± 0.053 | 0.994 ± 0.009 | 0.962 ± 0.058 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.930 ± 0.031 | 0.995 ± 0.006 | 0.977 ± 0.043 |
| 0.05 | 8192 | Spectral signature | 0.757 ± 0.044 | 0.995 ± 0.006 | 0.962 ± 0.034 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.992 ± 0.013 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.992 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.282 ± 0.088 | 0.691 ± 0.092 | 0.122 ± 0.050 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.245 ± 0.082 | 0.632 ± 0.151 | 0.100 ± 0.058 |
| 0.1 | 128 | Spectral signature | 0.181 ± 0.056 | 0.584 ± 0.080 | 0.111 ± 0.081 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.547 ± 0.209 | 0.899 ± 0.094 | 0.637 ± 0.287 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.471 ± 0.104 | 0.882 ± 0.079 | 0.581 ± 0.218 |
| 0.1 | 1024 | Spectral signature | 0.581 ± 0.084 | 0.881 ± 0.056 | 0.659 ± 0.104 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.917 ± 0.049 | 0.991 ± 0.013 | 0.959 ± 0.060 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.929 ± 0.047 | 0.991 ± 0.013 | 0.959 ± 0.050 |
| 0.1 | 8192 | Spectral signature | 0.750 ± 0.038 | 0.982 ± 0.017 | 0.937 ± 0.048 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.963 ± 0.032 | 0.991 ± 0.018 | 0.989 ± 0.021 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.933 ± 0.118 | 0.991 ± 0.016 | 0.989 ± 0.021 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0020 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.388, 1024 shots: 0.811, 8192 shots: 0.916, None shots: 0.952 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

