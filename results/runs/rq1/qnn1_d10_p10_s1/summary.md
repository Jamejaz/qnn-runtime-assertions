# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9832 | 0.9984 | 0.9972 | 0.107 (0.030–0.178) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 128 | 0.454 | 0.604 | 0.101 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.353 | 0.534 | 0.097 |
| Spectral signature | 128 | 0.387 | 0.544 | 0.082 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.597 | 0.783 | 0.247 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.529 | 0.703 | 0.171 |
| Spectral signature | 1024 | 0.404 | 0.572 | 0.163 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.645 | 0.834 | 0.333 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.555 | 0.720 | 0.082 |
| Spectral signature | 8192 | 0.407 | 0.578 | 0.173 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | exact | 0.663 | 0.847 | 0.403 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.549 | 0.730 | 0.180 |
| Spectral signature | exact | 0.414 | 0.582 | 0.177 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.033 ± 0.005 | 0.649 ± 0.066 | 0.120 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.007 | 0.589 ± 0.050 | 0.120 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.533 ± 0.112 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.036 ± 0.011 | 0.653 ± 0.130 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.027 ± 0.010 | 0.540 ± 0.079 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.080 ± 0.099 | 0.604 ± 0.147 | 0.160 ± 0.188 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.048 ± 0.015 | 0.745 ± 0.086 | 0.120 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.028 ± 0.007 | 0.527 ± 0.067 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.112 ± 0.054 | 0.565 ± 0.109 | 0.240 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.054 ± 0.016 | 0.764 ± 0.101 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.028 ± 0.006 | 0.544 ± 0.050 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.064 ± 0.083 | 0.561 ± 0.111 | 0.220 ± 0.104 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.133 ± 0.016 | 0.618 ± 0.048 | 0.082 ± 0.040 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.113 ± 0.011 | 0.578 ± 0.046 | 0.110 ± 0.061 |
| 0.05 | 128 | Spectral signature | 0.091 ± 0.052 | 0.533 ± 0.041 | 0.082 ± 0.056 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.156 ± 0.031 | 0.678 ± 0.075 | 0.165 ± 0.138 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.102 ± 0.024 | 0.554 ± 0.106 | 0.086 ± 0.056 |
| 0.05 | 1024 | Spectral signature | 0.139 ± 0.076 | 0.559 ± 0.060 | 0.149 ± 0.101 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.197 ± 0.045 | 0.758 ± 0.098 | 0.145 ± 0.136 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.090 ± 0.041 | 0.539 ± 0.090 | 0.055 ± 0.053 |
| 0.05 | 8192 | Spectral signature | 0.154 ± 0.058 | 0.552 ± 0.043 | 0.184 ± 0.078 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.194 ± 0.030 | 0.763 ± 0.049 | 0.106 ± 0.092 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.079 ± 0.026 | 0.495 ± 0.074 | 0.027 ± 0.022 |
| 0.05 | None | Spectral signature | 0.148 ± 0.064 | 0.546 ± 0.046 | 0.169 ± 0.078 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.211 ± 0.009 | 0.579 ± 0.043 | 0.053 ± 0.037 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.200 ± 0.033 | 0.561 ± 0.064 | 0.079 ± 0.032 |
| 0.1 | 128 | Spectral signature | 0.151 ± 0.022 | 0.527 ± 0.022 | 0.073 ± 0.014 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.247 ± 0.041 | 0.663 ± 0.054 | 0.117 ± 0.075 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.180 ± 0.069 | 0.532 ± 0.137 | 0.070 ± 0.071 |
| 0.1 | 1024 | Spectral signature | 0.229 ± 0.056 | 0.576 ± 0.060 | 0.171 ± 0.031 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.329 ± 0.092 | 0.760 ± 0.091 | 0.169 ± 0.098 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.136 ± 0.062 | 0.456 ± 0.144 | 0.037 ± 0.040 |
| 0.1 | 8192 | Spectral signature | 0.229 ± 0.028 | 0.574 ± 0.042 | 0.211 ± 0.027 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.333 ± 0.081 | 0.762 ± 0.061 | 0.128 ± 0.141 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.112 ± 0.016 | 0.465 ± 0.073 | 0.013 ± 0.013 |
| 0.1 | None | Spectral signature | 0.227 ± 0.023 | 0.571 ± 0.045 | 0.222 ± 0.037 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9984, CA drop=+0.0002 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.454, 1024 shots: 0.597, 8192 shots: 0.645, None shots: 0.663 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

