# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9868 | 0.9991 | 0.9991 | 0.078 (0.027–0.130) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.621 | 0.806 | 0.396 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.603 | 0.792 | 0.355 |
| Spectral signature | 128 | 0.439 | 0.600 | 0.146 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.822 | 0.937 | 0.783 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.781 | 0.919 | 0.730 |
| Spectral signature | 1024 | 0.534 | 0.722 | 0.347 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.864 | 0.962 | 0.873 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.827 | 0.937 | 0.792 |
| Spectral signature | 8192 | 0.549 | 0.749 | 0.408 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.866 | 0.968 | 0.878 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.830 | 0.942 | 0.798 |
| Spectral signature | exact | 0.555 | 0.752 | 0.417 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.011 | 0.644 ± 0.132 | 0.100 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.019 | 0.650 ± 0.207 | 0.060 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.567 ± 0.114 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.049 ± 0.016 | 0.775 ± 0.104 | 0.160 ± 0.188 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.045 ± 0.015 | 0.749 ± 0.122 | 0.160 ± 0.142 |
| 0.01 | 1024 | Spectral signature | 0.128 ± 0.166 | 0.641 ± 0.240 | 0.260 ± 0.188 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.039 ± 0.012 | 0.704 ± 0.111 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.042 ± 0.010 | 0.754 ± 0.163 | 0.200 ± 0.196 |
| 0.01 | 8192 | Spectral signature | 0.144 ± 0.130 | 0.655 ± 0.187 | 0.300 ± 0.232 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.036 ± 0.009 | 0.716 ± 0.135 | 0.080 ± 0.162 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.009 | 0.800 ± 0.131 | 0.340 ± 0.208 |
| 0.01 | None | Spectral signature | 0.160 ± 0.122 | 0.682 ± 0.172 | 0.300 ± 0.176 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.147 ± 0.015 | 0.658 ± 0.051 | 0.137 ± 0.081 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.149 ± 0.019 | 0.683 ± 0.043 | 0.157 ± 0.079 |
| 0.05 | 128 | Spectral signature | 0.123 ± 0.082 | 0.563 ± 0.043 | 0.118 ± 0.099 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.203 ± 0.032 | 0.781 ± 0.032 | 0.196 ± 0.115 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.186 ± 0.013 | 0.780 ± 0.026 | 0.118 ± 0.084 |
| 0.05 | 1024 | Spectral signature | 0.217 ± 0.077 | 0.674 ± 0.067 | 0.263 ± 0.101 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.170 ± 0.014 | 0.707 ± 0.035 | 0.039 ± 0.017 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.203 ± 0.006 | 0.828 ± 0.024 | 0.239 ± 0.116 |
| 0.05 | 8192 | Spectral signature | 0.249 ± 0.032 | 0.670 ± 0.062 | 0.298 ± 0.053 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.175 ± 0.022 | 0.709 ± 0.041 | 0.020 ± 0.017 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.206 ± 0.011 | 0.839 ± 0.020 | 0.314 ± 0.049 |
| 0.05 | None | Spectral signature | 0.271 ± 0.035 | 0.687 ± 0.054 | 0.298 ± 0.080 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.287 ± 0.036 | 0.713 ± 0.045 | 0.200 ± 0.040 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.284 ± 0.055 | 0.720 ± 0.077 | 0.182 ± 0.072 |
| 0.1 | 128 | Spectral signature | 0.211 ± 0.047 | 0.593 ± 0.061 | 0.123 ± 0.024 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.463 ± 0.113 | 0.851 ± 0.084 | 0.439 ± 0.251 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.497 ± 0.157 | 0.871 ± 0.042 | 0.525 ± 0.229 |
| 0.1 | 1024 | Spectral signature | 0.372 ± 0.076 | 0.736 ± 0.034 | 0.328 ± 0.095 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.847 ± 0.025 | 0.974 ± 0.013 | 0.873 ± 0.037 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.545 ± 0.272 | 0.902 ± 0.071 | 0.514 ± 0.369 |
| 0.1 | 8192 | Spectral signature | 0.396 ± 0.070 | 0.764 ± 0.047 | 0.411 ± 0.089 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.855 ± 0.025 | 0.974 ± 0.015 | 0.888 ± 0.040 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.724 ± 0.238 | 0.943 ± 0.065 | 0.752 ± 0.275 |
| 0.1 | None | Spectral signature | 0.409 ± 0.044 | 0.770 ± 0.034 | 0.400 ± 0.087 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=-0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.621, 1024 shots: 0.822, 8192 shots: 0.864, None shots: 0.866 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

