# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9829 | 0.9987 | 0.9821 | 0.500 (0.406–0.573) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.504 | 0.703 | 0.244 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.533 | 0.695 | 0.129 |
| Spectral signature | 128 | 0.415 | 0.582 | 0.139 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.653 | 0.828 | 0.296 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.641 | 0.828 | 0.301 |
| Spectral signature | 1024 | 0.478 | 0.661 | 0.297 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.699 | 0.861 | 0.349 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.683 | 0.851 | 0.291 |
| Spectral signature | 8192 | 0.483 | 0.671 | 0.361 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.701 | 0.867 | 0.300 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.682 | 0.858 | 0.295 |
| Spectral signature | exact | 0.480 | 0.672 | 0.366 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.012 | 0.660 ± 0.090 | 0.100 ± 0.088 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.017 | 0.625 ± 0.168 | 0.140 ± 0.142 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.401 ± 0.140 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.049 ± 0.011 | 0.734 ± 0.093 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.015 | 0.703 ± 0.077 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.541 ± 0.106 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.069 ± 0.008 | 0.829 ± 0.029 | 0.220 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.043 ± 0.006 | 0.738 ± 0.081 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.539 ± 0.118 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.070 ± 0.006 | 0.839 ± 0.045 | 0.260 ± 0.142 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.042 ± 0.007 | 0.742 ± 0.075 | 0.060 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.556 ± 0.097 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.153 ± 0.019 | 0.645 ± 0.049 | 0.173 ± 0.047 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.138 ± 0.021 | 0.630 ± 0.047 | 0.114 ± 0.072 |
| 0.05 | 128 | Spectral signature | 0.069 ± 0.030 | 0.500 ± 0.043 | 0.043 ± 0.044 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.235 ± 0.030 | 0.800 ± 0.034 | 0.200 ± 0.104 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.154 ± 0.041 | 0.678 ± 0.072 | 0.059 ± 0.060 |
| 0.05 | 1024 | Spectral signature | 0.060 ± 0.038 | 0.513 ± 0.082 | 0.063 ± 0.056 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.300 ± 0.037 | 0.864 ± 0.036 | 0.286 ± 0.076 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.161 ± 0.015 | 0.685 ± 0.015 | 0.024 ± 0.011 |
| 0.05 | 8192 | Spectral signature | 0.082 ± 0.029 | 0.528 ± 0.112 | 0.059 ± 0.030 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.298 ± 0.042 | 0.867 ± 0.037 | 0.275 ± 0.112 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.153 ± 0.032 | 0.680 ± 0.055 | 0.008 ± 0.022 |
| 0.05 | None | Spectral signature | 0.069 ± 0.022 | 0.531 ± 0.113 | 0.043 ± 0.047 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.267 ± 0.018 | 0.660 ± 0.022 | 0.165 ± 0.070 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.243 ± 0.040 | 0.648 ± 0.039 | 0.148 ± 0.065 |
| 0.1 | 128 | Spectral signature | 0.113 ± 0.046 | 0.518 ± 0.080 | 0.056 ± 0.038 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.380 ± 0.023 | 0.811 ± 0.031 | 0.211 ± 0.160 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.294 ± 0.064 | 0.719 ± 0.068 | 0.056 ± 0.042 |
| 0.1 | 1024 | Spectral signature | 0.200 ± 0.037 | 0.588 ± 0.046 | 0.102 ± 0.057 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.465 ± 0.026 | 0.871 ± 0.014 | 0.335 ± 0.074 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.309 ± 0.028 | 0.740 ± 0.037 | 0.096 ± 0.144 |
| 0.1 | 8192 | Spectral signature | 0.279 ± 0.082 | 0.644 ± 0.077 | 0.220 ± 0.131 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.514 ± 0.058 | 0.890 ± 0.017 | 0.428 ± 0.070 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.311 ± 0.007 | 0.728 ± 0.051 | 0.156 ± 0.181 |
| 0.1 | None | Spectral signature | 0.284 ± 0.058 | 0.655 ± 0.046 | 0.256 ± 0.092 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0005 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.533, 1024 shots: 0.653, 8192 shots: 0.699, None shots: 0.701 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

