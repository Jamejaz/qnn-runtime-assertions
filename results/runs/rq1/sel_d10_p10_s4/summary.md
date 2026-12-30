# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9863 | 0.9851 | 1.0000 | 0.9984 | 0.028 (0.002–0.067) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.454 | 0.607 | 0.088 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.323 | 0.437 | 0.031 |
| Spectral signature | 128 | 0.310 | 0.454 | 0.027 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.518 | 0.682 | 0.078 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.468 | 0.607 | 0.039 |
| Spectral signature | 1024 | 0.264 | 0.397 | 0.013 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.536 | 0.709 | 0.099 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.481 | 0.619 | 0.019 |
| Spectral signature | 8192 | 0.243 | 0.373 | 0.013 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.538 | 0.711 | 0.097 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.486 | 0.623 | 0.013 |
| Spectral signature | exact | 0.245 | 0.370 | 0.015 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.011 | 0.585 ± 0.081 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.029 ± 0.011 | 0.551 ± 0.091 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.515 ± 0.065 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.038 ± 0.003 | 0.673 ± 0.100 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.029 ± 0.011 | 0.589 ± 0.109 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.443 ± 0.072 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.043 ± 0.005 | 0.741 ± 0.031 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.033 ± 0.011 | 0.641 ± 0.091 | 0.060 ± 0.167 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.361 ± 0.091 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.038 ± 0.010 | 0.666 ± 0.076 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.030 ± 0.010 | 0.608 ± 0.090 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.401 ± 0.095 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.126 ± 0.022 | 0.586 ± 0.053 | 0.090 ± 0.056 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.122 ± 0.012 | 0.564 ± 0.060 | 0.082 ± 0.061 |
| 0.05 | 128 | Spectral signature | 0.054 ± 0.041 | 0.438 ± 0.059 | 0.039 ± 0.030 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.144 ± 0.011 | 0.661 ± 0.058 | 0.031 ± 0.028 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.123 ± 0.017 | 0.586 ± 0.027 | 0.004 ± 0.011 |
| 0.05 | 1024 | Spectral signature | 0.028 ± 0.016 | 0.419 ± 0.041 | 0.024 ± 0.020 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.160 ± 0.017 | 0.703 ± 0.026 | 0.075 ± 0.061 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.130 ± 0.026 | 0.618 ± 0.036 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.016 ± 0.014 | 0.395 ± 0.036 | 0.016 ± 0.020 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.164 ± 0.014 | 0.703 ± 0.029 | 0.098 ± 0.094 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.127 ± 0.021 | 0.613 ± 0.018 | 0.008 ± 0.013 |
| 0.05 | None | Spectral signature | 0.013 ± 0.016 | 0.391 ± 0.044 | 0.012 ± 0.022 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.204 ± 0.006 | 0.594 ± 0.016 | 0.089 ± 0.055 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.210 ± 0.033 | 0.580 ± 0.057 | 0.061 ± 0.045 |
| 0.1 | 128 | Spectral signature | 0.079 ± 0.035 | 0.473 ± 0.029 | 0.026 ± 0.013 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.272 ± 0.025 | 0.693 ± 0.023 | 0.072 ± 0.032 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.230 ± 0.023 | 0.612 ± 0.032 | 0.028 ± 0.014 |
| 0.1 | 1024 | Spectral signature | 0.047 ± 0.021 | 0.420 ± 0.033 | 0.013 ± 0.017 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.278 ± 0.034 | 0.706 ± 0.054 | 0.039 ± 0.024 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.249 ± 0.018 | 0.638 ± 0.024 | 0.017 ± 0.027 |
| 0.1 | 8192 | Spectral signature | 0.031 ± 0.018 | 0.396 ± 0.020 | 0.002 ± 0.005 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.274 ± 0.045 | 0.710 ± 0.055 | 0.119 ± 0.062 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.244 ± 0.023 | 0.640 ± 0.021 | 0.004 ± 0.006 |
| 0.1 | None | Spectral signature | 0.036 ± 0.024 | 0.398 ± 0.027 | 0.007 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0012 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.454, 1024 shots: 0.518, 8192 shots: 0.536, None shots: 0.538 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

