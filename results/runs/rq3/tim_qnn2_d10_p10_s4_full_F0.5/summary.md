# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9950 | 1.0000 | 1.0000 | 0.495 (0.336–0.577) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.427 | 0.748 | 0.254 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.424 | 0.745 | 0.204 |
| Spectral signature | 128 | 0.259 | 0.552 | 0.076 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.914 | 0.989 | 0.958 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.888 | 0.987 | 0.930 |
| Spectral signature | 1024 | 0.531 | 0.842 | 0.342 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.985 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.978 | 0.999 | 1.000 |
| Spectral signature | 8192 | 0.784 | 0.987 | 0.934 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.992 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.979 | 0.995 | 0.958 |
| Spectral signature | exact | 0.800 | 0.999 | 1.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.009 | 0.708 ± 0.106 | 0.240 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.006 | 0.677 ± 0.023 | 0.160 ± 0.272 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.478 ± 0.257 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.069 ± 0.019 | 0.856 ± 0.049 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.074 ± 0.025 | 0.871 ± 0.080 | 0.120 ± 0.222 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.769 ± 0.168 | 0.160 ± 0.324 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.269 ± 0.508 | 0.865 ± 0.099 | 0.200 ± 0.555 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.108 ± 0.018 | 0.881 ± 0.026 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.866 ± 0.058 | 0.120 ± 0.136 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.130 ± 0.001 | 0.878 ± 0.010 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.893 ± 0.015 | 0.080 ± 0.136 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.147 ± 0.020 | 0.680 ± 0.044 | 0.138 ± 0.110 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.018 | 0.672 ± 0.046 | 0.131 ± 0.072 |
| 0.05 | 128 | Spectral signature | 0.068 ± 0.073 | 0.563 ± 0.080 | 0.077 ± 0.089 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.307 ± 0.042 | 0.892 ± 0.026 | 0.192 ± 0.232 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.329 ± 0.094 | 0.899 ± 0.066 | 0.354 ± 0.244 |
| 0.05 | 1024 | Spectral signature | 0.234 ± 0.064 | 0.799 ± 0.061 | 0.262 ± 0.109 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.750 ± 0.414 | 0.948 ± 0.089 | 0.600 ± 0.680 |
| 0.05 | 8192 | Spectral signature | 0.302 ± 0.042 | 0.909 ± 0.016 | 0.308 ± 0.089 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.528 ± 0.330 | 0.898 ± 0.072 | 0.200 ± 0.555 |
| 0.05 | None | Spectral signature | 0.271 ± 0.139 | 0.925 ± 0.015 | 0.315 ± 0.195 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.314 ± 0.051 | 0.752 ± 0.057 | 0.186 ± 0.051 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.291 ± 0.025 | 0.711 ± 0.024 | 0.164 ± 0.074 |
| 0.1 | 128 | Spectral signature | 0.151 ± 0.037 | 0.571 ± 0.033 | 0.079 ± 0.034 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.881 ± 0.047 | 0.994 ± 0.004 | 0.975 ± 0.012 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.715 ± 0.288 | 0.946 ± 0.074 | 0.639 ± 0.525 |
| 0.1 | 1024 | Spectral signature | 0.437 ± 0.027 | 0.853 ± 0.009 | 0.336 ± 0.069 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 0.999 ± 0.003 | 0.996 ± 0.010 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.993 ± 0.009 | 1.000 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.683 ± 0.057 | 0.961 ± 0.012 | 0.714 ± 0.159 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 0.999 ± 0.001 | 0.993 ± 0.012 |
| 0.1 | None | Spectral signature | 0.766 ± 0.045 | 0.973 ± 0.003 | 0.800 ± 0.145 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0080 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.427, 1024 shots: 0.914, 8192 shots: 0.985, None shots: 0.992 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

