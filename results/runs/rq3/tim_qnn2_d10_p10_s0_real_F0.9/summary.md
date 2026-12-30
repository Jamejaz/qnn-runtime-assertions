# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9980 | 1.0000 | 0.6440 | 0.901 (0.891–0.912) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.478 | 0.806 | 0.318 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 128 | 0.468 | 0.778 | 0.296 |
| Spectral signature | 128 | 0.376 | 0.664 | 0.230 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.905 | 0.989 | 0.942 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.897 | 0.989 | 0.940 |
| Spectral signature | 1024 | 0.699 | 0.941 | 0.778 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.996 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.975 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.774 | 0.989 | 0.958 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.984 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| Spectral signature | exact | 0.794 | 0.997 | 0.992 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.012 | 0.656 ± 0.139 | 0.120 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.035 ± 0.016 | 0.594 ± 0.131 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.604 ± 0.202 | 0.120 ± 0.222 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.068 ± 0.015 | 0.883 ± 0.102 | 0.320 ± 0.451 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.063 ± 0.023 | 0.867 ± 0.112 | 0.360 ± 0.324 |
| 0.01 | 1024 | Spectral signature | 0.277 ± 0.391 | 0.897 ± 0.151 | 0.600 ± 0.582 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.098 ± 0.014 | 0.878 ± 0.032 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.083 ± 0.011 | 0.846 ± 0.036 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.615 ± 0.234 | 0.992 ± 0.012 | 0.920 ± 0.136 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.950 ± 0.139 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.183 ± 0.490 | 0.626 ± 0.302 | 0.200 ± 0.555 |
| 0.01 | None | Spectral signature | 0.708 ± 0.105 | 0.998 ± 0.005 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.160 ± 0.021 | 0.672 ± 0.057 | 0.131 ± 0.099 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.147 ± 0.031 | 0.669 ± 0.068 | 0.162 ± 0.062 |
| 0.05 | 128 | Spectral signature | 0.086 ± 0.057 | 0.570 ± 0.107 | 0.077 ± 0.058 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.407 ± 0.171 | 0.955 ± 0.055 | 0.792 ± 0.231 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.383 ± 0.123 | 0.960 ± 0.031 | 0.785 ± 0.171 |
| 0.05 | 1024 | Spectral signature | 0.652 ± 0.063 | 0.970 ± 0.015 | 0.854 ± 0.062 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.968 ± 0.023 | 0.999 ± 0.001 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.788 ± 0.021 | 0.993 ± 0.019 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.958 ± 0.056 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 0.995 ± 0.014 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.292 ± 0.049 | 0.715 ± 0.050 | 0.143 ± 0.083 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.289 ± 0.079 | 0.708 ± 0.094 | 0.161 ± 0.090 |
| 0.1 | 128 | Spectral signature | 0.177 ± 0.167 | 0.543 ± 0.126 | 0.118 ± 0.137 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.817 ± 0.077 | 0.987 ± 0.010 | 0.929 ± 0.052 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.792 ± 0.079 | 0.986 ± 0.006 | 0.936 ± 0.034 |
| 0.1 | 1024 | Spectral signature | 0.694 ± 0.069 | 0.964 ± 0.024 | 0.836 ± 0.096 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.979 ± 0.033 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.789 ± 0.015 | 0.996 ± 0.007 | 0.986 ± 0.019 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.979 ± 0.053 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.977 ± 0.040 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.998 ± 0.004 | 0.993 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.478, 1024 shots: 0.905, 8192 shots: 0.996, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

