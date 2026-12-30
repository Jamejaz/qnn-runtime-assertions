# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9851 | 0.9981 | 0.9839 | 0.500 (0.410–0.584) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.551 | 0.746 | 0.260 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.564 | 0.744 | 0.222 |
| Spectral signature | 128 | 0.422 | 0.583 | 0.137 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.706 | 0.888 | 0.596 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.696 | 0.878 | 0.566 |
| Spectral signature | 1024 | 0.477 | 0.652 | 0.232 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.806 | 0.952 | 0.786 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.729 | 0.921 | 0.644 |
| Spectral signature | 8192 | 0.484 | 0.665 | 0.293 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.811 | 0.957 | 0.807 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.728 | 0.926 | 0.667 |
| Spectral signature | exact | 0.485 | 0.668 | 0.297 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.037 ± 0.006 | 0.677 ± 0.028 | 0.100 ± 0.152 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.004 | 0.646 ± 0.046 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.469 ± 0.119 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.041 ± 0.010 | 0.680 ± 0.075 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.009 | 0.651 ± 0.096 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.481 ± 0.091 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.041 ± 0.011 | 0.703 ± 0.095 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.042 ± 0.010 | 0.664 ± 0.090 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.462 ± 0.064 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.044 ± 0.013 | 0.695 ± 0.094 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.042 ± 0.008 | 0.669 ± 0.086 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.465 ± 0.072 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.174 ± 0.035 | 0.708 ± 0.069 | 0.133 ± 0.088 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.132 ± 0.062 | 0.597 ± 0.150 | 0.075 ± 0.096 |
| 0.05 | 128 | Spectral signature | 0.072 ± 0.076 | 0.514 ± 0.088 | 0.063 ± 0.074 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.181 ± 0.010 | 0.712 ± 0.019 | 0.035 ± 0.072 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.167 ± 0.007 | 0.683 ± 0.013 | 0.004 ± 0.011 |
| 0.05 | 1024 | Spectral signature | 0.057 ± 0.030 | 0.537 ± 0.043 | 0.039 ± 0.030 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.189 ± 0.014 | 0.738 ± 0.047 | 0.012 ± 0.022 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.187 ± 0.019 | 0.708 ± 0.014 | 0.004 ± 0.011 |
| 0.05 | 8192 | Spectral signature | 0.069 ± 0.045 | 0.555 ± 0.058 | 0.051 ± 0.033 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.184 ± 0.030 | 0.711 ± 0.046 | 0.024 ± 0.011 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.184 ± 0.014 | 0.710 ± 0.014 | 0.004 ± 0.011 |
| 0.05 | None | Spectral signature | 0.047 ± 0.028 | 0.563 ± 0.045 | 0.031 ± 0.033 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.279 ± 0.030 | 0.700 ± 0.032 | 0.202 ± 0.069 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.217 ± 0.069 | 0.582 ± 0.136 | 0.080 ± 0.084 |
| 0.1 | 128 | Spectral signature | 0.159 ± 0.103 | 0.551 ± 0.092 | 0.085 ± 0.091 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.315 ± 0.024 | 0.757 ± 0.044 | 0.054 ± 0.027 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.291 ± 0.020 | 0.712 ± 0.029 | 0.050 ± 0.031 |
| 0.1 | 1024 | Spectral signature | 0.193 ± 0.091 | 0.590 ± 0.075 | 0.104 ± 0.091 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.345 ± 0.029 | 0.777 ± 0.036 | 0.039 ± 0.025 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.326 ± 0.018 | 0.744 ± 0.023 | 0.022 ± 0.013 |
| 0.1 | 8192 | Spectral signature | 0.233 ± 0.092 | 0.617 ± 0.077 | 0.139 ± 0.104 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.351 ± 0.024 | 0.779 ± 0.034 | 0.056 ± 0.039 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.322 ± 0.010 | 0.751 ± 0.015 | 0.013 ± 0.006 |
| 0.1 | None | Spectral signature | 0.216 ± 0.084 | 0.621 ± 0.066 | 0.133 ± 0.106 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9981, CA drop=+0.0022 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.564, 1024 shots: 0.706, 8192 shots: 0.806, None shots: 0.811 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

