# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9720 | 1.0000 | 1.0000 | 0.751 (0.736–0.780) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.288 | 0.580 | 0.100 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.300 | 0.575 | 0.072 |
| Spectral signature | 128 | 0.184 | 0.482 | 0.032 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.569 | 0.871 | 0.440 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.537 | 0.854 | 0.368 |
| Spectral signature | 1024 | 0.259 | 0.569 | 0.078 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.981 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.965 | 0.999 | 0.994 |
| Spectral signature | 8192 | 0.347 | 0.683 | 0.098 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.985 | 0.983 | 0.970 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.985 | 0.993 | 0.970 |
| Spectral signature | exact | 0.462 | 0.768 | 0.218 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.049 ± 0.021 | 0.744 ± 0.117 | 0.120 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.027 | 0.632 ± 0.194 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.451 ± 0.183 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.052 ± 0.010 | 0.819 ± 0.106 | 0.120 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.048 ± 0.011 | 0.768 ± 0.032 | 0.080 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.533 ± 0.187 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.068 ± 0.009 | 0.811 ± 0.028 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.039 ± 0.013 | 0.677 ± 0.071 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.704 ± 0.195 | 0.080 ± 0.136 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.027 ± 0.007 | 0.586 ± 0.067 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.760 ± 0.128 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.136 ± 0.023 | 0.598 ± 0.063 | 0.080 ± 0.093 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.113 ± 0.017 | 0.564 ± 0.049 | 0.080 ± 0.099 |
| 0.05 | 128 | Spectral signature | 0.038 ± 0.051 | 0.467 ± 0.084 | 0.040 ± 0.061 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.207 ± 0.043 | 0.772 ± 0.105 | 0.224 ± 0.257 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.159 ± 0.023 | 0.673 ± 0.047 | 0.096 ± 0.027 |
| 0.05 | 1024 | Spectral signature | 0.102 ± 0.076 | 0.578 ± 0.062 | 0.088 ± 0.108 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.580 ± 0.222 | 0.987 ± 0.018 | 0.952 ± 0.082 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.633 ± 0.266 | 0.985 ± 0.025 | 0.920 ± 0.172 |
| 0.05 | 8192 | Spectral signature | 0.184 ± 0.090 | 0.743 ± 0.039 | 0.152 ± 0.096 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.817 ± 0.493 | 0.895 ± 0.293 | 0.800 ± 0.555 |
| 0.05 | None | Spectral signature | 0.203 ± 0.053 | 0.820 ± 0.061 | 0.144 ± 0.057 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.252 ± 0.020 | 0.654 ± 0.076 | 0.115 ± 0.056 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.231 ± 0.022 | 0.600 ± 0.035 | 0.092 ± 0.062 |
| 0.1 | 128 | Spectral signature | 0.086 ± 0.035 | 0.488 ± 0.015 | 0.019 ± 0.017 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.401 ± 0.071 | 0.866 ± 0.041 | 0.415 ± 0.125 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.329 ± 0.083 | 0.789 ± 0.090 | 0.304 ± 0.291 |
| 0.1 | 1024 | Spectral signature | 0.206 ± 0.083 | 0.606 ± 0.107 | 0.131 ± 0.107 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.957 ± 0.013 | 0.999 ± 0.001 | 0.996 ± 0.011 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.943 ± 0.022 | 0.999 ± 0.001 | 0.996 ± 0.011 |
| 0.1 | 8192 | Spectral signature | 0.394 ± 0.044 | 0.809 ± 0.028 | 0.315 ± 0.078 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.992 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.992 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.578 ± 0.037 | 0.866 ± 0.016 | 0.369 ± 0.059 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0220 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.300, 1024 shots: 0.569, 8192 shots: 0.981, None shots: 0.985 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

