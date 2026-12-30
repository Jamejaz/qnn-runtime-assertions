# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9796 | 0.9906 | 0.1347 | 0.901 (0.886–0.913) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.475 | 0.642 | 0.099 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.436 | 0.581 | 0.081 |
| Spectral signature | 128 | 0.383 | 0.533 | 0.067 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.537 | 0.691 | 0.301 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.534 | 0.694 | 0.295 |
| Spectral signature | 1024 | 0.426 | 0.594 | 0.130 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.582 | 0.715 | 0.411 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.577 | 0.719 | 0.402 |
| Spectral signature | 8192 | 0.440 | 0.610 | 0.172 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.600 | 0.719 | 0.451 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.599 | 0.725 | 0.439 |
| Spectral signature | exact | 0.444 | 0.612 | 0.193 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.006 | 0.633 ± 0.049 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.028 ± 0.012 | 0.532 ± 0.177 | 0.100 ± 0.124 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.569 ± 0.052 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.039 ± 0.006 | 0.641 ± 0.103 | 0.100 ± 0.215 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.036 ± 0.010 | 0.663 ± 0.091 | 0.060 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.064 ± 0.083 | 0.578 ± 0.074 | 0.140 ± 0.142 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.036 ± 0.004 | 0.664 ± 0.076 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.034 ± 0.009 | 0.637 ± 0.139 | 0.120 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.048 ± 0.133 | 0.604 ± 0.098 | 0.160 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.038 ± 0.009 | 0.695 ± 0.097 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.034 ± 0.010 | 0.703 ± 0.135 | 0.140 ± 0.142 |
| 0.01 | None | Spectral signature | 0.032 ± 0.089 | 0.597 ± 0.092 | 0.200 ± 0.124 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.130 ± 0.010 | 0.626 ± 0.051 | 0.102 ± 0.068 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.110 ± 0.025 | 0.566 ± 0.103 | 0.082 ± 0.096 |
| 0.05 | 128 | Spectral signature | 0.082 ± 0.047 | 0.499 ± 0.053 | 0.090 ± 0.053 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.156 ± 0.022 | 0.663 ± 0.049 | 0.133 ± 0.076 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.147 ± 0.024 | 0.662 ± 0.059 | 0.125 ± 0.072 |
| 0.05 | 1024 | Spectral signature | 0.117 ± 0.055 | 0.584 ± 0.034 | 0.102 ± 0.044 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.149 ± 0.014 | 0.667 ± 0.074 | 0.110 ± 0.098 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.150 ± 0.012 | 0.719 ± 0.057 | 0.192 ± 0.122 |
| 0.05 | 8192 | Spectral signature | 0.164 ± 0.045 | 0.610 ± 0.027 | 0.157 ± 0.073 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.158 ± 0.011 | 0.682 ± 0.044 | 0.149 ± 0.087 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.153 ± 0.013 | 0.704 ± 0.047 | 0.165 ± 0.085 |
| 0.05 | None | Spectral signature | 0.180 ± 0.045 | 0.613 ± 0.034 | 0.188 ± 0.087 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.212 ± 0.028 | 0.595 ± 0.035 | 0.100 ± 0.065 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.198 ± 0.044 | 0.564 ± 0.078 | 0.081 ± 0.030 |
| 0.1 | 128 | Spectral signature | 0.154 ± 0.029 | 0.547 ± 0.050 | 0.070 ± 0.017 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.299 ± 0.070 | 0.703 ± 0.070 | 0.165 ± 0.111 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.270 ± 0.036 | 0.689 ± 0.069 | 0.144 ± 0.058 |
| 0.1 | 1024 | Spectral signature | 0.227 ± 0.019 | 0.606 ± 0.020 | 0.143 ± 0.035 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.266 ± 0.013 | 0.690 ± 0.014 | 0.137 ± 0.088 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.272 ± 0.015 | 0.689 ± 0.048 | 0.128 ± 0.067 |
| 0.1 | 8192 | Spectral signature | 0.262 ± 0.035 | 0.629 ± 0.033 | 0.180 ± 0.024 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.278 ± 0.019 | 0.679 ± 0.033 | 0.137 ± 0.095 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.276 ± 0.014 | 0.711 ± 0.057 | 0.181 ± 0.089 |
| 0.1 | None | Spectral signature | 0.276 ± 0.048 | 0.639 ± 0.027 | 0.200 ± 0.029 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9906, CA drop=+0.0075 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.475, 1024 shots: 0.537, 8192 shots: 0.582, None shots: 0.600 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

