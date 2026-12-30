# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9764 | 0.9846 | 0.1253 | 0.900 (0.882–0.914) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.625 | 0.816 | 0.356 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.599 | 0.791 | 0.314 |
| Spectral signature | 128 | 0.444 | 0.610 | 0.172 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.818 | 0.947 | 0.730 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.759 | 0.922 | 0.635 |
| Spectral signature | 1024 | 0.493 | 0.686 | 0.353 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.857 | 0.965 | 0.827 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.766 | 0.946 | 0.699 |
| Spectral signature | 8192 | 0.490 | 0.688 | 0.417 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.877 | 0.973 | 0.866 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | exact | 0.769 | 0.952 | 0.720 |
| Spectral signature | exact | 0.488 | 0.692 | 0.414 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.011 | 0.651 ± 0.054 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.015 | 0.591 ± 0.193 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.425 ± 0.105 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.054 ± 0.012 | 0.805 ± 0.068 | 0.200 ± 0.196 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.039 ± 0.030 | 0.641 ± 0.234 | 0.100 ± 0.176 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.393 ± 0.109 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.062 ± 0.031 | 0.810 ± 0.131 | 0.180 ± 0.239 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.054 ± 0.036 | 0.752 ± 0.133 | 0.100 ± 0.152 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.434 ± 0.059 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.068 ± 0.023 | 0.840 ± 0.101 | 0.320 ± 0.239 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.055 ± 0.036 | 0.758 ± 0.129 | 0.120 ± 0.104 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.398 ± 0.079 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.174 ± 0.027 | 0.720 ± 0.063 | 0.169 ± 0.115 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.162 ± 0.053 | 0.664 ± 0.139 | 0.129 ± 0.097 |
| 0.05 | 128 | Spectral signature | 0.088 ± 0.036 | 0.521 ± 0.085 | 0.078 ± 0.046 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.327 ± 0.055 | 0.904 ± 0.055 | 0.569 ± 0.141 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.299 ± 0.121 | 0.854 ± 0.120 | 0.463 ± 0.278 |
| 0.05 | 1024 | Spectral signature | 0.063 ± 0.039 | 0.492 ± 0.092 | 0.063 ± 0.036 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.589 ± 0.025 | 0.976 ± 0.006 | 0.882 ± 0.062 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.452 ± 0.122 | 0.942 ± 0.030 | 0.635 ± 0.145 |
| 0.05 | 8192 | Spectral signature | 0.088 ± 0.071 | 0.506 ± 0.093 | 0.086 ± 0.084 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.636 ± 0.053 | 0.978 ± 0.004 | 0.890 ± 0.074 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.570 ± 0.131 | 0.968 ± 0.023 | 0.843 ± 0.125 |
| 0.05 | None | Spectral signature | 0.079 ± 0.054 | 0.492 ± 0.065 | 0.071 ± 0.059 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.304 ± 0.053 | 0.735 ± 0.065 | 0.213 ± 0.089 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.272 ± 0.117 | 0.662 ± 0.178 | 0.146 ± 0.115 |
| 0.1 | 128 | Spectral signature | 0.162 ± 0.088 | 0.542 ± 0.091 | 0.101 ± 0.067 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.690 ± 0.047 | 0.958 ± 0.013 | 0.774 ± 0.092 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.658 ± 0.061 | 0.951 ± 0.018 | 0.761 ± 0.085 |
| 0.1 | 1024 | Spectral signature | 0.300 ± 0.170 | 0.666 ± 0.190 | 0.295 ± 0.224 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.801 ± 0.041 | 0.982 ± 0.006 | 0.901 ± 0.038 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.766 ± 0.032 | 0.977 ± 0.009 | 0.854 ± 0.060 |
| 0.1 | 8192 | Spectral signature | 0.360 ± 0.176 | 0.693 ± 0.168 | 0.353 ± 0.212 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.828 ± 0.040 | 0.985 ± 0.006 | 0.931 ± 0.029 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.788 ± 0.048 | 0.981 ± 0.008 | 0.893 ± 0.065 |
| 0.1 | None | Spectral signature | 0.357 ± 0.163 | 0.697 ± 0.175 | 0.372 ± 0.237 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9846, CA drop=+0.0108 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.625, 1024 shots: 0.818, 8192 shots: 0.857, None shots: 0.877 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

