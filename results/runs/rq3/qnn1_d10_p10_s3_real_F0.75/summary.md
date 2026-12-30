# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9820 | 0.9953 | 0.7306 | 0.750 (0.714–0.781) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.555 | 0.747 | 0.269 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.570 | 0.747 | 0.180 |
| Spectral signature | 128 | 0.404 | 0.556 | 0.086 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.763 | 0.908 | 0.672 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.721 | 0.889 | 0.544 |
| Spectral signature | 1024 | 0.504 | 0.684 | 0.191 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.802 | 0.927 | 0.737 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.767 | 0.913 | 0.682 |
| Spectral signature | 8192 | 0.515 | 0.704 | 0.279 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.811 | 0.935 | 0.759 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 0.789 | 0.914 | 0.707 |
| Spectral signature | exact | 0.529 | 0.712 | 0.301 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.009 | 0.717 ± 0.127 | 0.240 ± 0.167 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.011 | 0.580 ± 0.115 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.517 ± 0.095 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.041 ± 0.016 | 0.730 ± 0.106 | 0.140 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.029 ± 0.026 | 0.560 ± 0.226 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.551 ± 0.081 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.037 ± 0.006 | 0.701 ± 0.100 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.019 ± 0.010 | 0.464 ± 0.119 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.489 ± 0.103 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.039 ± 0.007 | 0.699 ± 0.117 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.021 ± 0.007 | 0.478 ± 0.070 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.501 ± 0.098 | 0.080 ± 0.104 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.165 ± 0.034 | 0.717 ± 0.052 | 0.212 ± 0.061 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.116 ± 0.038 | 0.576 ± 0.084 | 0.082 ± 0.053 |
| 0.05 | 128 | Spectral signature | 0.054 ± 0.022 | 0.526 ± 0.059 | 0.047 ± 0.013 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.178 ± 0.055 | 0.733 ± 0.085 | 0.157 ± 0.148 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.150 ± 0.084 | 0.639 ± 0.182 | 0.122 ± 0.155 |
| 0.05 | 1024 | Spectral signature | 0.069 ± 0.022 | 0.505 ± 0.020 | 0.059 ± 0.030 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.203 ± 0.064 | 0.765 ± 0.088 | 0.122 ± 0.172 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.189 ± 0.086 | 0.711 ± 0.179 | 0.145 ± 0.166 |
| 0.05 | 8192 | Spectral signature | 0.054 ± 0.043 | 0.480 ± 0.066 | 0.051 ± 0.037 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.198 ± 0.061 | 0.731 ± 0.116 | 0.125 ± 0.175 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.175 ± 0.124 | 0.669 ± 0.268 | 0.157 ± 0.199 |
| 0.05 | None | Spectral signature | 0.054 ± 0.030 | 0.484 ± 0.054 | 0.043 ± 0.040 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.296 ± 0.047 | 0.719 ± 0.063 | 0.185 ± 0.082 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.228 ± 0.079 | 0.622 ± 0.118 | 0.109 ± 0.077 |
| 0.1 | 128 | Spectral signature | 0.150 ± 0.028 | 0.538 ± 0.055 | 0.069 ± 0.021 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.444 ± 0.056 | 0.869 ± 0.034 | 0.396 ± 0.187 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.450 ± 0.063 | 0.868 ± 0.041 | 0.376 ± 0.231 |
| 0.1 | 1024 | Spectral signature | 0.188 ± 0.034 | 0.592 ± 0.059 | 0.102 ± 0.056 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.479 ± 0.135 | 0.885 ± 0.074 | 0.522 ± 0.333 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.504 ± 0.095 | 0.902 ± 0.051 | 0.554 ± 0.323 |
| 0.1 | 8192 | Spectral signature | 0.203 ± 0.086 | 0.609 ± 0.083 | 0.104 ± 0.072 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.510 ± 0.088 | 0.904 ± 0.034 | 0.598 ± 0.215 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.532 ± 0.091 | 0.915 ± 0.035 | 0.644 ± 0.176 |
| 0.1 | None | Spectral signature | 0.199 ± 0.067 | 0.620 ± 0.064 | 0.107 ± 0.065 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9953, CA drop=+0.0053 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.570, 1024 shots: 0.763, 8192 shots: 0.802, None shots: 0.811 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

