# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9930 | 1.0000 | 1.0000 | 0.679 (0.661–0.693) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 128 | 0.322 | 0.598 | 0.060 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.272 | 0.582 | 0.050 |
| Spectral signature | 128 | 0.179 | 0.473 | 0.042 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.475 | 0.792 | 0.330 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.383 | 0.683 | 0.280 |
| Spectral signature | 1024 | 0.248 | 0.555 | 0.086 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.911 | 0.987 | 0.934 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.612 | 0.892 | 0.626 |
| Spectral signature | 8192 | 0.272 | 0.601 | 0.068 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | exact | 0.938 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.628 | 0.905 | 0.682 |
| Spectral signature | exact | 0.362 | 0.668 | 0.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.037 ± 0.003 | 0.626 ± 0.105 | 0.080 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.008 | 0.619 ± 0.057 | 0.200 ± 0.176 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.534 ± 0.154 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.049 ± 0.014 | 0.772 ± 0.095 | 0.120 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.016 | 0.660 ± 0.145 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.551 ± 0.131 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.067 ± 0.020 | 0.770 ± 0.063 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.053 ± 0.025 | 0.750 ± 0.081 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.467 ± 0.149 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.878 ± 0.155 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.068 ± 0.008 | 0.802 ± 0.039 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.409 ± 0.214 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.130 ± 0.020 | 0.584 ± 0.054 | 0.077 ± 0.089 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.120 ± 0.018 | 0.570 ± 0.058 | 0.069 ± 0.062 |
| 0.05 | 128 | Spectral signature | 0.092 ± 0.054 | 0.499 ± 0.045 | 0.085 ± 0.062 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.170 ± 0.022 | 0.711 ± 0.077 | 0.146 ± 0.052 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.160 ± 0.029 | 0.665 ± 0.040 | 0.077 ± 0.076 |
| 0.05 | 1024 | Spectral signature | 0.092 ± 0.081 | 0.544 ± 0.052 | 0.062 ± 0.072 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.353 ± 0.287 | 0.810 ± 0.069 | 0.169 ± 0.340 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.335 ± 0.297 | 0.819 ± 0.043 | 0.169 ± 0.339 |
| 0.05 | 8192 | Spectral signature | 0.012 ± 0.021 | 0.472 ± 0.072 | 0.008 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.892 ± 0.062 | 0.996 ± 0.007 | 0.977 ± 0.043 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.637 ± 0.436 | 0.942 ± 0.096 | 0.592 ± 0.672 |
| 0.05 | None | Spectral signature | 0.000 ± 0.000 | 0.490 ± 0.076 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.219 ± 0.010 | 0.585 ± 0.029 | 0.071 ± 0.041 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.207 ± 0.022 | 0.573 ± 0.057 | 0.064 ± 0.056 |
| 0.1 | 128 | Spectral signature | 0.123 ± 0.048 | 0.494 ± 0.034 | 0.057 ± 0.059 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.259 ± 0.037 | 0.659 ± 0.048 | 0.096 ± 0.046 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.274 ± 0.037 | 0.665 ± 0.058 | 0.054 ± 0.050 |
| 0.1 | 1024 | Spectral signature | 0.120 ± 0.048 | 0.511 ± 0.056 | 0.054 ± 0.052 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.856 ± 0.101 | 0.974 ± 0.026 | 0.918 ± 0.085 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.678 ± 0.123 | 0.908 ± 0.087 | 0.693 ± 0.140 |
| 0.1 | 8192 | Spectral signature | 0.089 ± 0.057 | 0.487 ± 0.077 | 0.011 ± 0.030 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.867 ± 0.119 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.624 ± 0.098 | 0.984 ± 0.011 | 0.893 ± 0.090 |
| 0.1 | None | Spectral signature | 0.206 ± 0.051 | 0.530 ± 0.061 | 0.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0020 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.322, 1024 shots: 0.475, 8192 shots: 0.911, None shots: 0.938 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

