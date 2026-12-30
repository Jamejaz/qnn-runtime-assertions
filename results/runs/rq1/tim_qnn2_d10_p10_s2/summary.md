# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9810 | 1.0000 | 1.0000 | 0.302 (0.188–0.477) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 128 | 0.423 | 0.732 | 0.220 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.399 | 0.713 | 0.216 |
| Spectral signature | 128 | 0.198 | 0.508 | 0.038 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.823 | 0.973 | 0.886 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.798 | 0.973 | 0.870 |
| Spectral signature | 1024 | 0.542 | 0.824 | 0.422 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.994 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.997 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.667 | 0.934 | 0.710 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | exact | 0.995 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.959 | 1.000 | 1.000 |
| Spectral signature | exact | 0.666 | 0.953 | 0.742 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.045 ± 0.014 | 0.778 ± 0.144 | 0.160 ± 0.324 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.050 ± 0.019 | 0.679 ± 0.149 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.533 ± 0.219 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.013 | 0.833 ± 0.139 | 0.360 ± 0.444 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.011 | 0.693 ± 0.058 | 0.040 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.520 ± 0.100 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.058 ± 0.018 | 0.752 ± 0.045 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.034 ± 0.017 | 0.626 ± 0.031 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.317 ± 0.143 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.029 ± 0.011 | 0.659 ± 0.149 | 0.080 ± 0.136 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.249 ± 0.174 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.157 ± 0.029 | 0.650 ± 0.083 | 0.128 ± 0.082 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.129 ± 0.015 | 0.605 ± 0.074 | 0.080 ± 0.050 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.051 | 0.458 ± 0.067 | 0.064 ± 0.067 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.269 ± 0.063 | 0.875 ± 0.116 | 0.408 ± 0.367 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.229 ± 0.119 | 0.795 ± 0.233 | 0.344 ± 0.455 |
| 0.05 | 1024 | Spectral signature | 0.032 ± 0.039 | 0.507 ± 0.049 | 0.016 ± 0.027 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.992 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.006 ± 0.018 | 0.320 ± 0.123 | 0.008 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.814 ± 0.401 | 0.943 ± 0.158 | 0.824 ± 0.489 |
| 0.05 | None | Spectral signature | 0.000 ± 0.000 | 0.273 ± 0.097 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.270 ± 0.046 | 0.691 ± 0.069 | 0.166 ± 0.099 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.265 ± 0.062 | 0.667 ± 0.088 | 0.102 ± 0.071 |
| 0.1 | 128 | Spectral signature | 0.123 ± 0.040 | 0.514 ± 0.040 | 0.060 ± 0.042 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.663 ± 0.076 | 0.968 ± 0.014 | 0.849 ± 0.116 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.645 ± 0.047 | 0.966 ± 0.020 | 0.789 ± 0.129 |
| 0.1 | 1024 | Spectral signature | 0.310 ± 0.301 | 0.657 ± 0.269 | 0.291 ± 0.415 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.998 ± 0.005 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.990 ± 0.008 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.295 ± 0.401 | 0.605 ± 0.376 | 0.309 ± 0.526 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.978 ± 0.027 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.382 ± 0.307 | 0.694 ± 0.303 | 0.309 ± 0.454 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0130 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.423, 1024 shots: 0.823, 8192 shots: 0.997, None shots: 0.995 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

