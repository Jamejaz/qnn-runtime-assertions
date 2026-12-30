# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9820 | 1.0000 | 1.0000 | 0.900 (0.895–0.910) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.283 | 0.589 | 0.094 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 128 | 0.269 | 0.543 | 0.074 |
| Spectral signature | 128 | 0.171 | 0.475 | 0.032 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.438 | 0.740 | 0.310 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.415 | 0.740 | 0.266 |
| Spectral signature | 1024 | 0.291 | 0.605 | 0.138 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.798 | 0.908 | 0.736 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.762 | 0.899 | 0.716 |
| Spectral signature | 8192 | 0.466 | 0.757 | 0.410 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 0.990 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | exact | 0.753 | 1.000 | 1.000 |
| Spectral signature | exact | 0.445 | 0.804 | 0.484 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.011 | 0.678 ± 0.134 | 0.080 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.016 | 0.596 ± 0.227 | 0.160 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.423 ± 0.244 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.039 ± 0.009 | 0.669 ± 0.047 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.032 ± 0.016 | 0.593 ± 0.202 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.062 ± 0.105 | 0.523 ± 0.210 | 0.160 ± 0.208 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.037 ± 0.022 | 0.623 ± 0.292 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.021 ± 0.024 | 0.422 ± 0.285 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.427 ± 0.086 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.928 ± 0.137 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.024 ± 0.014 | 0.545 ± 0.103 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.510 ± 0.108 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.138 ± 0.032 | 0.557 ± 0.041 | 0.048 ± 0.054 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.105 ± 0.018 | 0.530 ± 0.053 | 0.056 ± 0.057 |
| 0.05 | 128 | Spectral signature | 0.013 ± 0.022 | 0.461 ± 0.113 | 0.008 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.157 ± 0.022 | 0.706 ± 0.062 | 0.152 ± 0.054 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.127 ± 0.020 | 0.639 ± 0.080 | 0.112 ± 0.054 |
| 0.05 | 1024 | Spectral signature | 0.063 ± 0.056 | 0.504 ± 0.084 | 0.032 ± 0.065 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.304 ± 0.335 | 0.722 ± 0.156 | 0.264 ± 0.387 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.297 ± 0.358 | 0.733 ± 0.279 | 0.384 ± 0.350 |
| 0.05 | 8192 | Spectral signature | 0.102 ± 0.081 | 0.551 ± 0.104 | 0.096 ± 0.097 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.934 ± 0.072 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.839 ± 0.141 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.152 ± 0.076 | 0.550 ± 0.097 | 0.016 ± 0.027 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.219 ± 0.026 | 0.575 ± 0.056 | 0.063 ± 0.035 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.201 ± 0.017 | 0.555 ± 0.037 | 0.052 ± 0.038 |
| 0.1 | 128 | Spectral signature | 0.092 ± 0.062 | 0.453 ± 0.068 | 0.015 ± 0.030 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.277 ± 0.079 | 0.670 ± 0.093 | 0.189 ± 0.208 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.241 ± 0.084 | 0.624 ± 0.110 | 0.148 ± 0.147 |
| 0.1 | 1024 | Spectral signature | 0.169 ± 0.172 | 0.544 ± 0.174 | 0.119 ± 0.139 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.762 ± 0.145 | 0.900 ± 0.174 | 0.785 ± 0.268 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.586 ± 0.392 | 0.793 ± 0.263 | 0.522 ± 0.382 |
| 0.1 | 8192 | Spectral signature | 0.293 ± 0.157 | 0.644 ± 0.166 | 0.259 ± 0.208 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.861 ± 0.161 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.784 ± 0.188 | 0.990 ± 0.029 | 0.956 ± 0.123 |
| 0.1 | None | Spectral signature | 0.332 ± 0.143 | 0.652 ± 0.165 | 0.330 ± 0.215 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0140 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.283, 1024 shots: 0.438, 8192 shots: 0.798, None shots: 0.990 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

