# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9800 | 1.0000 | 1.0000 | 0.740 (0.732–0.761) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.336 | 0.646 | 0.124 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.343 | 0.650 | 0.134 |
| Spectral signature | 128 | 0.243 | 0.541 | 0.102 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.618 | 0.899 | 0.612 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.572 | 0.867 | 0.478 |
| Spectral signature | 1024 | 0.368 | 0.684 | 0.168 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.994 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.900 | 0.993 | 0.960 |
| Spectral signature | 8192 | 0.606 | 0.884 | 0.332 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | exact | 0.985 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | exact | 0.889 | 1.000 | 1.000 |
| Spectral signature | exact | 0.664 | 0.919 | 0.544 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.006 | 0.596 ± 0.049 | 0.080 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.005 | 0.583 ± 0.084 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.443 ± 0.165 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.055 ± 0.017 | 0.818 ± 0.137 | 0.240 ± 0.324 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.036 ± 0.032 | 0.564 ± 0.371 | 0.080 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.532 ± 0.179 | 0.160 ± 0.208 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.029 ± 0.022 | 0.575 ± 0.186 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.294 ± 0.090 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.552 ± 0.132 | 0.080 ± 0.136 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.828 ± 0.141 | 0.974 ± 0.073 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.243 ± 0.121 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.554 ± 0.116 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.152 ± 0.048 | 0.641 ± 0.139 | 0.080 ± 0.050 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.036 | 0.628 ± 0.087 | 0.096 ± 0.075 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.058 | 0.506 ± 0.084 | 0.064 ± 0.083 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.230 ± 0.052 | 0.827 ± 0.076 | 0.296 ± 0.218 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.230 ± 0.064 | 0.810 ± 0.073 | 0.168 ± 0.108 |
| 0.05 | 1024 | Spectral signature | 0.127 ± 0.062 | 0.586 ± 0.085 | 0.128 ± 0.065 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.705 ± 0.491 | 0.945 ± 0.112 | 0.720 ± 0.544 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.080 ± 0.208 | 0.479 ± 0.341 | 0.176 ± 0.489 |
| 0.05 | 8192 | Spectral signature | 0.108 ± 0.060 | 0.681 ± 0.077 | 0.104 ± 0.083 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.906 ± 0.126 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.311 ± 0.038 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.108 ± 0.066 | 0.710 ± 0.063 | 0.072 ± 0.065 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.240 ± 0.039 | 0.662 ± 0.058 | 0.136 ± 0.056 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.233 ± 0.044 | 0.618 ± 0.082 | 0.113 ± 0.047 |
| 0.1 | 128 | Spectral signature | 0.129 ± 0.065 | 0.497 ± 0.083 | 0.060 ± 0.053 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.430 ± 0.025 | 0.862 ± 0.024 | 0.381 ± 0.116 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.459 ± 0.060 | 0.881 ± 0.030 | 0.415 ± 0.109 |
| 0.1 | 1024 | Spectral signature | 0.322 ± 0.078 | 0.720 ± 0.077 | 0.253 ± 0.115 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.994 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.886 ± 0.167 | 0.990 ± 0.015 | 0.943 ± 0.099 |
| 0.1 | 8192 | Spectral signature | 0.511 ± 0.096 | 0.878 ± 0.066 | 0.442 ± 0.168 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.994 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.877 ± 0.078 | 0.993 ± 0.007 | 0.928 ± 0.067 |
| 0.1 | None | Spectral signature | 0.568 ± 0.081 | 0.889 ± 0.051 | 0.215 ± 0.104 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0140 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.343, 1024 shots: 0.618, 8192 shots: 0.994, None shots: 0.985 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

