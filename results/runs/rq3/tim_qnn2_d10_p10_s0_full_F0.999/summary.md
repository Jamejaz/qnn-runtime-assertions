# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9540 | 0.9900 | 0.0280 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.674 | 0.915 | 0.668 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.670 | 0.906 | 0.666 |
| Spectral signature | 128 | 0.502 | 0.785 | 0.398 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.878 | 0.986 | 0.928 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.910 | 0.992 | 0.946 |
| Spectral signature | 1024 | 0.709 | 0.946 | 0.852 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.855 | 0.995 | 0.972 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.948 | 0.999 | 0.994 |
| Spectral signature | 8192 | 0.742 | 0.968 | 0.912 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | exact | 0.996 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.984 | 0.998 | 0.992 |
| Spectral signature | exact | 0.744 | 0.974 | 0.928 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.056 ± 0.010 | 0.854 ± 0.089 | 0.360 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.023 | 0.695 ± 0.243 | 0.200 ± 0.176 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.678 ± 0.182 | 0.200 ± 0.176 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.073 ± 0.003 | 0.941 ± 0.031 | 0.480 ± 0.377 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.071 ± 0.010 | 0.944 ± 0.022 | 0.480 ± 0.283 |
| 0.01 | 1024 | Spectral signature | 0.492 ± 0.160 | 0.983 ± 0.016 | 0.880 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.689 ± 0.458 | 0.991 ± 0.020 | 0.920 ± 0.222 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.441 ± 0.573 | 0.977 ± 0.028 | 0.920 ± 0.222 |
| 0.01 | 8192 | Spectral signature | 0.677 ± 0.171 | 0.994 ± 0.009 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.878 ± 0.155 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.109 ± 0.026 | 0.884 ± 0.009 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.738 ± 0.085 | 0.999 ± 0.004 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.225 ± 0.039 | 0.833 ± 0.079 | 0.315 ± 0.198 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.179 ± 0.104 | 0.746 ± 0.239 | 0.200 ± 0.183 |
| 0.05 | 128 | Spectral signature | 0.265 ± 0.113 | 0.762 ± 0.029 | 0.308 ± 0.151 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.828 ± 0.135 | 0.980 ± 0.021 | 0.892 ± 0.092 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.863 ± 0.097 | 0.993 ± 0.009 | 0.962 ± 0.048 |
| 0.05 | 1024 | Spectral signature | 0.695 ± 0.092 | 0.981 ± 0.019 | 0.900 ± 0.110 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.839 ± 0.122 | 0.992 ± 0.009 | 0.962 ± 0.058 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.900 ± 0.091 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.782 ± 0.034 | 0.997 ± 0.005 | 0.985 ± 0.026 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.964 ± 0.101 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.434 ± 0.036 | 0.878 ± 0.019 | 0.446 ± 0.035 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.405 ± 0.047 | 0.864 ± 0.032 | 0.429 ± 0.107 |
| 0.1 | 128 | Spectral signature | 0.420 ± 0.071 | 0.789 ± 0.032 | 0.436 ± 0.108 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.877 ± 0.040 | 0.977 ± 0.025 | 0.914 ± 0.055 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.888 ± 0.029 | 0.990 ± 0.006 | 0.929 ± 0.041 |
| 0.1 | 1024 | Spectral signature | 0.729 ± 0.038 | 0.972 ± 0.017 | 0.893 ± 0.057 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.869 ± 0.093 | 0.998 ± 0.003 | 0.979 ± 0.036 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.951 ± 0.034 | 0.999 ± 0.001 | 0.993 ± 0.012 |
| 0.1 | 8192 | Spectral signature | 0.783 ± 0.015 | 0.996 ± 0.002 | 0.979 ± 0.019 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9900, CA drop=+0.0430 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.674, 1024 shots: 0.910, 8192 shots: 0.948, None shots: 0.996 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

