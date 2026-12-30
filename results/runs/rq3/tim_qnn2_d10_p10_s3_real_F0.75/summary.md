# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9970 | 1.0000 | 1.0000 | 0.846 (0.831–0.874) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.273 | 0.548 | 0.058 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.260 | 0.517 | 0.050 |
| Spectral signature | 128 | 0.182 | 0.481 | 0.034 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.527 | 0.833 | 0.424 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.183 | 0.424 | 0.036 |
| Spectral signature | 1024 | 0.118 | 0.400 | 0.014 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.917 | 0.993 | 0.974 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.888 | 0.982 | 0.948 |
| Spectral signature | 8192 | 0.026 | 0.270 | 0.012 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.991 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.768 | 1.000 | 1.000 |
| Spectral signature | exact | 0.008 | 0.226 | 0.010 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.007 | 0.668 ± 0.050 | 0.080 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.022 | 0.605 ± 0.139 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.556 ± 0.251 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.005 | 0.694 ± 0.038 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.016 | 0.621 ± 0.136 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.497 ± 0.090 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.039 ± 0.008 | 0.698 ± 0.093 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.011 ± 0.009 | 0.407 ± 0.124 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.322 ± 0.170 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.878 ± 0.155 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.037 ± 0.013 | 0.704 ± 0.123 | 0.120 ± 0.222 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.255 ± 0.089 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.141 ± 0.021 | 0.603 ± 0.036 | 0.108 ± 0.104 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.127 ± 0.029 | 0.597 ± 0.044 | 0.054 ± 0.080 |
| 0.05 | 128 | Spectral signature | 0.043 ± 0.044 | 0.479 ± 0.059 | 0.015 ± 0.026 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.145 ± 0.012 | 0.694 ± 0.033 | 0.131 ± 0.157 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.105 ± 0.037 | 0.534 ± 0.108 | 0.023 ± 0.043 |
| 0.05 | 1024 | Spectral signature | 0.049 ± 0.058 | 0.440 ± 0.085 | 0.046 ± 0.052 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.212 ± 0.055 | 0.750 ± 0.092 | 0.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.031 ± 0.028 | 0.443 ± 0.054 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.006 ± 0.017 | 0.285 ± 0.060 | 0.008 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.979 ± 0.059 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.168 ± 0.027 | 0.664 ± 0.057 | 0.038 ± 0.048 |
| 0.05 | None | Spectral signature | 0.006 ± 0.017 | 0.231 ± 0.044 | 0.008 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.217 ± 0.035 | 0.593 ± 0.063 | 0.089 ± 0.054 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.195 ± 0.025 | 0.572 ± 0.044 | 0.082 ± 0.056 |
| 0.1 | 128 | Spectral signature | 0.129 ± 0.042 | 0.497 ± 0.060 | 0.039 ± 0.053 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.301 ± 0.037 | 0.734 ± 0.024 | 0.221 ± 0.051 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.195 ± 0.079 | 0.578 ± 0.153 | 0.086 ± 0.081 |
| 0.1 | 1024 | Spectral signature | 0.071 ± 0.042 | 0.441 ± 0.040 | 0.025 ± 0.025 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.904 ± 0.036 | 0.992 ± 0.009 | 0.957 ± 0.053 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.076 ± 0.042 | 0.457 ± 0.035 | 0.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.020 ± 0.024 | 0.308 ± 0.039 | 0.007 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.987 ± 0.037 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.289 ± 0.033 | 0.657 ± 0.064 | 0.036 ± 0.099 |
| 0.1 | None | Spectral signature | 0.006 ± 0.010 | 0.246 ± 0.034 | 0.007 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0060 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.273, 1024 shots: 0.527, 8192 shots: 0.917, None shots: 0.991 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

