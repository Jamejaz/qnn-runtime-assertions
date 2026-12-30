# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9870 | 0.9484 | 0.9972 | 0.107 (0.030–0.178) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.698 | 0.807 | 0.280 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.610 | 0.767 | 0.272 |
| Spectral signature | 128 | 0.515 | 0.519 | 0.057 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.855 | 0.947 | 0.740 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.840 | 0.941 | 0.699 |
| Spectral signature | 1024 | 0.578 | 0.592 | 0.051 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.891 | 0.970 | 0.859 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.879 | 0.970 | 0.850 |
| Spectral signature | 8192 | 0.596 | 0.612 | 0.046 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.906 | 0.976 | 0.887 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.889 | 0.975 | 0.886 |
| Spectral signature | exact | 0.607 | 0.619 | 0.043 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.046 ± 0.007 | 0.716 ± 0.087 | 0.140 ± 0.167 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.041 ± 0.014 | 0.689 ± 0.150 | 0.140 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.495 ± 0.080 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.016 | 0.762 ± 0.098 | 0.180 ± 0.162 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.036 ± 0.019 | 0.633 ± 0.172 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.032 ± 0.054 | 0.506 ± 0.173 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.046 ± 0.013 | 0.758 ± 0.080 | 0.100 ± 0.152 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.014 | 0.719 ± 0.092 | 0.080 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.490 ± 0.114 | 0.060 ± 0.167 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.043 ± 0.012 | 0.741 ± 0.053 | 0.100 ± 0.088 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.010 | 0.715 ± 0.065 | 0.100 ± 0.124 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.491 ± 0.124 | 0.100 ± 0.176 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.171 ± 0.041 | 0.727 ± 0.077 | 0.184 ± 0.063 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.160 ± 0.045 | 0.694 ± 0.104 | 0.169 ± 0.104 |
| 0.05 | 128 | Spectral signature | 0.079 ± 0.041 | 0.542 ± 0.064 | 0.078 ± 0.062 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.257 ± 0.060 | 0.856 ± 0.052 | 0.306 ± 0.139 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.218 ± 0.058 | 0.809 ± 0.084 | 0.231 ± 0.141 |
| 0.05 | 1024 | Spectral signature | 0.132 ± 0.075 | 0.549 ± 0.057 | 0.137 ± 0.093 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.287 ± 0.047 | 0.866 ± 0.040 | 0.267 ± 0.106 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.258 ± 0.023 | 0.836 ± 0.034 | 0.196 ± 0.086 |
| 0.05 | 8192 | Spectral signature | 0.161 ± 0.072 | 0.582 ± 0.098 | 0.169 ± 0.087 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.248 ± 0.042 | 0.824 ± 0.073 | 0.224 ± 0.149 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.249 ± 0.042 | 0.826 ± 0.070 | 0.239 ± 0.180 |
| 0.05 | None | Spectral signature | 0.161 ± 0.061 | 0.580 ± 0.095 | 0.176 ± 0.096 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.357 ± 0.047 | 0.788 ± 0.069 | 0.283 ± 0.122 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.353 ± 0.068 | 0.778 ± 0.087 | 0.293 ± 0.147 |
| 0.1 | 128 | Spectral signature | 0.212 ± 0.093 | 0.592 ± 0.100 | 0.130 ± 0.099 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.618 ± 0.120 | 0.937 ± 0.036 | 0.693 ± 0.178 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.606 ± 0.073 | 0.943 ± 0.028 | 0.685 ± 0.144 |
| 0.1 | 1024 | Spectral signature | 0.347 ± 0.123 | 0.720 ± 0.102 | 0.293 ± 0.189 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.818 ± 0.050 | 0.982 ± 0.008 | 0.920 ± 0.049 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.772 ± 0.043 | 0.981 ± 0.006 | 0.904 ± 0.049 |
| 0.1 | 8192 | Spectral signature | 0.391 ± 0.152 | 0.743 ± 0.113 | 0.361 ± 0.199 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.843 ± 0.062 | 0.985 ± 0.005 | 0.926 ± 0.050 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.786 ± 0.039 | 0.983 ± 0.005 | 0.911 ± 0.033 |
| 0.1 | None | Spectral signature | 0.391 ± 0.126 | 0.742 ± 0.107 | 0.367 ± 0.197 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9484, CA drop=-0.0036 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.698, 1024 shots: 0.855, 8192 shots: 0.891, None shots: 0.906 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

