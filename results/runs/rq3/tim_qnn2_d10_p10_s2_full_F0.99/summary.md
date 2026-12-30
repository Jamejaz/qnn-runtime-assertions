# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9780 | 1.0000 | 0.1020 | 0.990 (0.989–0.991) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.359 | 0.668 | 0.098 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.377 | 0.684 | 0.122 |
| Spectral signature | 128 | 0.238 | 0.527 | 0.080 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.648 | 0.908 | 0.562 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.622 | 0.908 | 0.562 |
| Spectral signature | 1024 | 0.493 | 0.791 | 0.390 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.948 | 0.998 | 0.992 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.945 | 0.992 | 0.978 |
| Spectral signature | 8192 | 0.672 | 0.927 | 0.732 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.995 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.985 | 0.996 | 0.990 |
| Spectral signature | exact | 0.709 | 0.958 | 0.852 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.013 | 0.658 ± 0.222 | 0.200 ± 0.248 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.008 | 0.601 ± 0.116 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.567 ± 0.149 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.063 ± 0.019 | 0.848 ± 0.058 | 0.240 ± 0.208 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.055 ± 0.016 | 0.850 ± 0.079 | 0.320 ± 0.222 |
| 0.01 | 1024 | Spectral signature | 0.123 ± 0.085 | 0.791 ± 0.112 | 0.240 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.077 ± 0.006 | 0.894 ± 0.055 | 0.360 ± 0.368 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.077 ± 0.015 | 0.886 ± 0.077 | 0.360 ± 0.408 |
| 0.01 | 8192 | Spectral signature | 0.492 ± 0.160 | 0.933 ± 0.084 | 0.720 ± 0.222 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.956 ± 0.076 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.039 ± 0.030 | 0.679 ± 0.273 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.492 ± 0.160 | 0.975 ± 0.017 | 0.720 ± 0.136 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.166 ± 0.028 | 0.698 ± 0.051 | 0.168 ± 0.096 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.146 ± 0.039 | 0.649 ± 0.087 | 0.112 ± 0.096 |
| 0.05 | 128 | Spectral signature | 0.089 ± 0.051 | 0.535 ± 0.060 | 0.088 ± 0.082 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.219 ± 0.067 | 0.802 ± 0.099 | 0.240 ± 0.153 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.257 ± 0.051 | 0.865 ± 0.034 | 0.360 ± 0.122 |
| 0.05 | 1024 | Spectral signature | 0.349 ± 0.088 | 0.828 ± 0.024 | 0.400 ± 0.145 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.844 ± 0.185 | 0.993 ± 0.010 | 0.976 ± 0.044 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.956 ± 0.031 | 0.999 ± 0.002 | 0.992 ± 0.022 |
| 0.05 | 8192 | Spectral signature | 0.667 ± 0.062 | 0.960 ± 0.025 | 0.864 ± 0.090 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.992 ± 0.023 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.992 ± 0.014 | 0.995 ± 0.015 | 0.992 ± 0.022 |
| 0.05 | None | Spectral signature | 0.686 ± 0.045 | 0.978 ± 0.022 | 0.864 ± 0.057 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.244 ± 0.030 | 0.673 ± 0.061 | 0.151 ± 0.083 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.259 ± 0.036 | 0.689 ± 0.091 | 0.132 ± 0.114 |
| 0.1 | 128 | Spectral signature | 0.165 ± 0.035 | 0.551 ± 0.022 | 0.075 ± 0.062 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.505 ± 0.041 | 0.916 ± 0.023 | 0.525 ± 0.210 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.515 ± 0.052 | 0.917 ± 0.021 | 0.532 ± 0.175 |
| 0.1 | 1024 | Spectral signature | 0.505 ± 0.083 | 0.866 ± 0.030 | 0.453 ± 0.128 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.950 ± 0.039 | 0.997 ± 0.004 | 0.985 ± 0.020 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.961 ± 0.031 | 0.996 ± 0.008 | 0.989 ± 0.021 |
| 0.1 | 8192 | Spectral signature | 0.728 ± 0.047 | 0.976 ± 0.024 | 0.898 ± 0.067 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.992 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.992 ± 0.010 | 0.999 ± 0.002 | 0.992 ± 0.013 |
| 0.1 | None | Spectral signature | 0.776 ± 0.031 | 0.990 ± 0.013 | 0.970 ± 0.049 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0160 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.377, 1024 shots: 0.648, 8192 shots: 0.948, None shots: 0.995 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

