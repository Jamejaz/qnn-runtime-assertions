# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9940 | 1.0000 | 0.0780 | 0.990 (0.989–0.990) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.464 | 0.775 | 0.262 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.448 | 0.760 | 0.224 |
| Spectral signature | 128 | 0.296 | 0.602 | 0.126 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.851 | 0.982 | 0.898 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.836 | 0.980 | 0.890 |
| Spectral signature | 1024 | 0.645 | 0.906 | 0.704 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.979 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.983 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.766 | 0.971 | 0.944 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.996 | 1.000 | 1.000 |
| Spectral signature | exact | 0.774 | 0.972 | 0.968 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.019 | 0.687 ± 0.199 | 0.120 ± 0.333 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.016 | 0.622 ± 0.144 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.499 ± 0.175 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.065 ± 0.012 | 0.867 ± 0.099 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.063 ± 0.018 | 0.891 ± 0.104 | 0.400 ± 0.393 |
| 0.01 | 1024 | Spectral signature | 0.308 ± 0.302 | 0.895 ± 0.114 | 0.600 ± 0.393 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.094 ± 0.014 | 0.897 ± 0.035 | 0.160 ± 0.208 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.083 ± 0.013 | 0.858 ± 0.033 | 0.080 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.615 ± 0.135 | 0.996 ± 0.005 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.027 ± 0.034 | 0.697 ± 0.258 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.708 ± 0.105 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.175 ± 0.038 | 0.746 ± 0.069 | 0.192 ± 0.179 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.168 ± 0.043 | 0.689 ± 0.107 | 0.131 ± 0.080 |
| 0.05 | 128 | Spectral signature | 0.098 ± 0.073 | 0.561 ± 0.055 | 0.100 ± 0.080 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.377 ± 0.080 | 0.956 ± 0.027 | 0.692 ± 0.250 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.368 ± 0.067 | 0.960 ± 0.022 | 0.700 ± 0.195 |
| 0.05 | 1024 | Spectral signature | 0.591 ± 0.083 | 0.954 ± 0.026 | 0.769 ± 0.112 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.954 ± 0.060 | 0.996 ± 0.009 | 0.992 ± 0.021 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.967 ± 0.057 | 0.996 ± 0.010 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.782 ± 0.021 | 0.994 ± 0.013 | 0.985 ± 0.026 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 0.994 ± 0.016 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.295 ± 0.030 | 0.728 ± 0.058 | 0.168 ± 0.066 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.260 ± 0.059 | 0.677 ± 0.106 | 0.096 ± 0.094 |
| 0.1 | 128 | Spectral signature | 0.197 ± 0.044 | 0.592 ± 0.054 | 0.121 ± 0.053 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.746 ± 0.092 | 0.983 ± 0.008 | 0.900 ± 0.071 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.716 ± 0.067 | 0.985 ± 0.008 | 0.914 ± 0.067 |
| 0.1 | 1024 | Spectral signature | 0.674 ± 0.068 | 0.955 ± 0.027 | 0.804 ± 0.068 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.989 ± 0.015 | 1.000 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.991 ± 0.014 | 1.000 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.791 ± 0.016 | 0.995 ± 0.008 | 0.989 ± 0.020 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.995 ± 0.008 | 0.993 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0030 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.464, 1024 shots: 0.851, 8192 shots: 0.983, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

