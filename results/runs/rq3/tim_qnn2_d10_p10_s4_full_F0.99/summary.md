# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9820 | 1.0000 | 0.0760 | 0.990 (0.990–0.990) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.699 | 0.927 | 0.736 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.688 | 0.919 | 0.662 |
| Spectral signature | 128 | 0.550 | 0.828 | 0.532 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.925 | 0.990 | 0.944 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.915 | 0.988 | 0.950 |
| Spectral signature | 1024 | 0.717 | 0.946 | 0.848 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.969 | 0.999 | 0.994 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.961 | 0.995 | 0.984 |
| Spectral signature | 8192 | 0.741 | 0.965 | 0.906 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.889 | 0.998 | 0.974 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.909 | 0.997 | 0.974 |
| Spectral signature | exact | 0.747 | 0.967 | 0.926 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.054 ± 0.009 | 0.824 ± 0.096 | 0.200 ± 0.176 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.041 ± 0.024 | 0.656 ± 0.262 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.123 ± 0.209 | 0.688 ± 0.228 | 0.200 ± 0.351 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.080 ± 0.007 | 0.959 ± 0.008 | 0.640 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.078 ± 0.005 | 0.981 ± 0.019 | 0.960 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.677 ± 0.105 | 0.998 ± 0.002 | 1.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.256 ± 0.439 | 0.960 ± 0.035 | 0.640 ± 0.368 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.243 ± 0.448 | 0.960 ± 0.033 | 0.640 ± 0.509 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.243 ± 0.034 | 0.864 ± 0.056 | 0.400 ± 0.230 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.245 ± 0.027 | 0.861 ± 0.055 | 0.416 ± 0.143 |
| 0.05 | 128 | Spectral signature | 0.356 ± 0.102 | 0.812 ± 0.043 | 0.440 ± 0.136 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.848 ± 0.172 | 0.993 ± 0.004 | 0.944 ± 0.027 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.764 ± 0.307 | 0.994 ± 0.010 | 0.976 ± 0.044 |
| 0.05 | 1024 | Spectral signature | 0.749 ± 0.022 | 0.990 ± 0.008 | 0.952 ± 0.042 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.971 ± 0.030 | 0.999 ± 0.001 | 0.992 ± 0.022 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.967 ± 0.030 | 0.998 ± 0.004 | 0.984 ± 0.027 |
| 0.05 | 8192 | Spectral signature | 0.781 ± 0.022 | 0.999 ± 0.003 | 0.992 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.957 ± 0.043 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.911 ± 0.073 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.781 ± 0.022 | 0.999 ± 0.002 | 0.984 ± 0.027 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.489 ± 0.080 | 0.913 ± 0.044 | 0.622 ± 0.210 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.470 ± 0.049 | 0.902 ± 0.033 | 0.593 ± 0.150 |
| 0.1 | 128 | Spectral signature | 0.539 ± 0.044 | 0.859 ± 0.048 | 0.585 ± 0.058 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.930 ± 0.034 | 0.993 ± 0.004 | 0.967 ± 0.030 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.915 ± 0.033 | 0.995 ± 0.004 | 0.978 ± 0.030 |
| 0.1 | 1024 | Spectral signature | 0.747 ± 0.038 | 0.981 ± 0.010 | 0.926 ± 0.059 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.977 ± 0.013 | 0.999 ± 0.001 | 0.993 ± 0.013 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.973 ± 0.026 | 0.999 ± 0.003 | 0.993 ± 0.013 |
| 0.1 | 8192 | Spectral signature | 0.794 ± 0.016 | 0.997 ± 0.008 | 0.993 ± 0.021 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.950 ± 0.083 | 1.000 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.908 ± 0.079 | 1.000 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.997 ± 0.005 | 0.993 ± 0.013 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0050 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.699, 1024 shots: 0.925, 8192 shots: 0.969, None shots: 0.909 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

