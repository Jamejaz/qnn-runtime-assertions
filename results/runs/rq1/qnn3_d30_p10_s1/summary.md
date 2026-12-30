# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN3-30, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9685 | 0.9649 | 0.9997 | 1.0000 | 0.203 (0.076–0.293) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.760 | 0.891 | 0.688 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.732 | 0.877 | 0.633 |
| Spectral signature | 128 | 0.552 | 0.739 | 0.387 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.846 | 0.950 | 0.807 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.766 | 0.926 | 0.705 |
| Spectral signature | 1024 | 0.563 | 0.772 | 0.550 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.947 | 0.994 | 0.982 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.770 | 0.938 | 0.711 |
| Spectral signature | 8192 | 0.554 | 0.772 | 0.582 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | exact | 0.953 | 0.995 | 0.988 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.765 | 0.939 | 0.708 |
| Spectral signature | exact | 0.558 | 0.774 | 0.588 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.037 ± 0.006 | 0.672 ± 0.113 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.024 ± 0.008 | 0.539 ± 0.061 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.466 ± 0.127 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.051 ± 0.011 | 0.730 ± 0.027 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.025 ± 0.014 | 0.567 ± 0.170 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.080 ± 0.070 | 0.480 ± 0.175 | 0.140 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.053 ± 0.010 | 0.710 ± 0.119 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.032 ± 0.022 | 0.623 ± 0.135 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.080 ± 0.122 | 0.478 ± 0.176 | 0.200 ± 0.176 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.055 ± 0.011 | 0.773 ± 0.051 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.019 ± 0.008 | 0.474 ± 0.122 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.080 ± 0.122 | 0.477 ± 0.182 | 0.200 ± 0.176 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.195 ± 0.041 | 0.732 ± 0.078 | 0.306 ± 0.181 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.182 ± 0.034 | 0.726 ± 0.063 | 0.227 ± 0.206 |
| 0.05 | 128 | Spectral signature | 0.072 ± 0.011 | 0.542 ± 0.030 | 0.067 ± 0.028 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.296 ± 0.119 | 0.787 ± 0.048 | 0.443 ± 0.356 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.305 ± 0.088 | 0.806 ± 0.061 | 0.545 ± 0.125 |
| 0.05 | 1024 | Spectral signature | 0.151 ± 0.053 | 0.558 ± 0.060 | 0.161 ± 0.085 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.364 ± 0.091 | 0.827 ± 0.074 | 0.596 ± 0.138 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.401 ± 0.106 | 0.856 ± 0.060 | 0.608 ± 0.143 |
| 0.05 | 8192 | Spectral signature | 0.126 ± 0.073 | 0.548 ± 0.072 | 0.133 ± 0.095 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.375 ± 0.104 | 0.830 ± 0.073 | 0.592 ± 0.138 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.385 ± 0.121 | 0.848 ± 0.079 | 0.624 ± 0.165 |
| 0.05 | None | Spectral signature | 0.132 ± 0.075 | 0.548 ± 0.072 | 0.129 ± 0.101 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.443 ± 0.092 | 0.833 ± 0.055 | 0.509 ± 0.109 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.442 ± 0.092 | 0.827 ± 0.041 | 0.550 ± 0.086 |
| 0.1 | 128 | Spectral signature | 0.267 ± 0.198 | 0.638 ± 0.161 | 0.233 ± 0.223 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.727 ± 0.083 | 0.945 ± 0.019 | 0.774 ± 0.072 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.658 ± 0.059 | 0.855 ± 0.038 | 0.669 ± 0.066 |
| 0.1 | 1024 | Spectral signature | 0.458 ± 0.076 | 0.760 ± 0.044 | 0.485 ± 0.105 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.805 ± 0.126 | 0.954 ± 0.084 | 0.859 ± 0.151 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.678 ± 0.055 | 0.879 ± 0.062 | 0.681 ± 0.059 |
| 0.1 | 8192 | Spectral signature | 0.467 ± 0.074 | 0.763 ± 0.063 | 0.506 ± 0.145 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.815 ± 0.114 | 0.958 ± 0.083 | 0.869 ± 0.162 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.682 ± 0.057 | 0.895 ± 0.058 | 0.681 ± 0.065 |
| 0.1 | None | Spectral signature | 0.465 ± 0.079 | 0.764 ± 0.063 | 0.530 ± 0.142 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9997, CA drop=+0.0036 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.760, 1024 shots: 0.846, 8192 shots: 0.947, None shots: 0.953 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

