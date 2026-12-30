# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9990 | 1.0000 | 1.0000 | 0.841 (0.825–0.847) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.314 | 0.604 | 0.100 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.288 | 0.552 | 0.072 |
| Spectral signature | 128 | 0.182 | 0.491 | 0.040 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.519 | 0.827 | 0.418 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.432 | 0.746 | 0.366 |
| Spectral signature | 1024 | 0.283 | 0.584 | 0.100 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.851 | 0.961 | 0.856 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.826 | 0.931 | 0.784 |
| Spectral signature | 8192 | 0.312 | 0.606 | 0.042 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.929 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.855 | 0.956 | 0.846 |
| Spectral signature | exact | 0.386 | 0.623 | 0.010 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.007 | 0.662 ± 0.097 | 0.040 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.041 ± 0.008 | 0.660 ± 0.037 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.424 ± 0.141 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.047 ± 0.008 | 0.724 ± 0.090 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.026 ± 0.019 | 0.543 ± 0.195 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.464 ± 0.118 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.027 ± 0.015 | 0.602 ± 0.195 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.012 ± 0.012 | 0.338 ± 0.140 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.315 ± 0.128 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.878 ± 0.155 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.339 ± 0.104 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.278 ± 0.069 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.143 ± 0.033 | 0.610 ± 0.063 | 0.046 ± 0.040 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.116 ± 0.030 | 0.550 ± 0.087 | 0.062 ± 0.043 |
| 0.05 | 128 | Spectral signature | 0.055 ± 0.050 | 0.487 ± 0.103 | 0.038 ± 0.034 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.150 ± 0.014 | 0.659 ± 0.047 | 0.162 ± 0.040 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.118 ± 0.049 | 0.560 ± 0.177 | 0.092 ± 0.099 |
| 0.05 | 1024 | Spectral signature | 0.043 ± 0.058 | 0.511 ± 0.045 | 0.038 ± 0.068 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.278 ± 0.419 | 0.705 ± 0.177 | 0.162 ± 0.449 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.032 ± 0.027 | 0.325 ± 0.126 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.006 ± 0.017 | 0.327 ± 0.112 | 0.008 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.904 ± 0.084 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.141 ± 0.086 | 0.733 ± 0.308 | 0.369 ± 0.282 |
| 0.05 | None | Spectral signature | 0.006 ± 0.017 | 0.325 ± 0.051 | 0.008 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.220 ± 0.011 | 0.606 ± 0.025 | 0.095 ± 0.051 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.203 ± 0.033 | 0.571 ± 0.062 | 0.062 ± 0.020 |
| 0.1 | 128 | Spectral signature | 0.099 ± 0.032 | 0.469 ± 0.014 | 0.022 ± 0.010 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.305 ± 0.046 | 0.726 ± 0.068 | 0.236 ± 0.126 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.218 ± 0.077 | 0.595 ± 0.166 | 0.171 ± 0.134 |
| 0.1 | 1024 | Spectral signature | 0.123 ± 0.080 | 0.501 ± 0.072 | 0.044 ± 0.052 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.835 ± 0.046 | 0.941 ± 0.022 | 0.807 ± 0.078 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.389 ± 0.518 | 0.600 ± 0.365 | 0.316 ± 0.530 |
| 0.1 | 8192 | Spectral signature | 0.035 ± 0.030 | 0.410 ± 0.064 | 0.011 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.869 ± 0.065 | 0.995 ± 0.012 | 0.960 ± 0.111 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.298 ± 0.032 | 0.775 ± 0.095 | 0.356 ± 0.304 |
| 0.1 | None | Spectral signature | 0.009 ± 0.010 | 0.402 ± 0.049 | 0.011 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0080 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.314, 1024 shots: 0.519, 8192 shots: 0.851, None shots: 0.929 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

