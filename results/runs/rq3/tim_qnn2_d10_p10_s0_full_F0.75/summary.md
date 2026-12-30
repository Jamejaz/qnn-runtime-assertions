# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9930 | 1.0000 | 1.0000 | 0.763 (0.733–0.782) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.349 | 0.653 | 0.132 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 128 | 0.266 | 0.559 | 0.068 |
| Spectral signature | 128 | 0.203 | 0.501 | 0.052 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.636 | 0.918 | 0.604 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.598 | 0.891 | 0.480 |
| Spectral signature | 1024 | 0.154 | 0.456 | 0.046 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.996 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.986 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.115 | 0.457 | 0.026 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.988 | 1.000 | 1.000 |
| Spectral signature | exact | 0.019 | 0.452 | 0.024 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.009 | 0.624 ± 0.085 | 0.120 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.015 | 0.610 ± 0.130 | 0.240 ± 0.208 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.501 ± 0.239 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.056 ± 0.015 | 0.807 ± 0.087 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.042 ± 0.007 | 0.717 ± 0.129 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.509 ± 0.175 | 0.080 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.065 ± 0.014 | 0.781 ± 0.041 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.058 ± 0.013 | 0.783 ± 0.042 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.329 ± 0.099 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.900 ± 0.170 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.071 ± 0.016 | 0.849 ± 0.041 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.302 ± 0.075 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.149 ± 0.031 | 0.654 ± 0.075 | 0.108 ± 0.078 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.130 ± 0.024 | 0.578 ± 0.061 | 0.069 ± 0.040 |
| 0.05 | 128 | Spectral signature | 0.049 ± 0.034 | 0.483 ± 0.074 | 0.038 ± 0.058 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.215 ± 0.035 | 0.805 ± 0.067 | 0.215 ± 0.174 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.183 ± 0.021 | 0.726 ± 0.016 | 0.077 ± 0.089 |
| 0.05 | 1024 | Spectral signature | 0.025 ± 0.032 | 0.467 ± 0.058 | 0.015 ± 0.026 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.848 ± 0.397 | 0.962 ± 0.106 | 0.800 ± 0.555 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.250 ± 0.051 | 0.775 ± 0.067 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.335 ± 0.049 | 0.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.341 ± 0.095 | 0.849 ± 0.060 | 0.008 ± 0.021 |
| 0.05 | None | Spectral signature | 0.000 ± 0.000 | 0.325 ± 0.035 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.241 ± 0.045 | 0.629 ± 0.091 | 0.138 ± 0.059 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.212 ± 0.028 | 0.581 ± 0.055 | 0.058 ± 0.054 |
| 0.1 | 128 | Spectral signature | 0.102 ± 0.044 | 0.483 ± 0.049 | 0.036 ± 0.028 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.383 ± 0.087 | 0.817 ± 0.096 | 0.338 ± 0.167 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.336 ± 0.136 | 0.752 ± 0.128 | 0.207 ± 0.247 |
| 0.1 | 1024 | Spectral signature | 0.070 ± 0.074 | 0.439 ± 0.123 | 0.018 ± 0.023 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.993 ± 0.009 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.987 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.029 ± 0.026 | 0.404 ± 0.058 | 0.007 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.006 ± 0.010 | 0.410 ± 0.011 | 0.007 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0040 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.349, 1024 shots: 0.636, 8192 shots: 0.996, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

