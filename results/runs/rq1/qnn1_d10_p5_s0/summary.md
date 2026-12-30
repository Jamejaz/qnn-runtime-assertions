# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 5%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9863 | 0.9984 | 0.9978 | 0.098 (0.049–0.152) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.472 | 0.780 | 0.281 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.443 | 0.756 | 0.272 |
| Spectral signature | 128 | 0.339 | 0.622 | 0.171 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.747 | 0.941 | 0.748 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.728 | 0.941 | 0.709 |
| Spectral signature | 1024 | 0.509 | 0.797 | 0.443 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.833 | 0.969 | 0.862 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.807 | 0.967 | 0.836 |
| Spectral signature | 8192 | 0.593 | 0.862 | 0.609 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | exact | 0.848 | 0.975 | 0.878 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | exact | 0.803 | 0.966 | 0.826 |
| Spectral signature | exact | 0.595 | 0.865 | 0.637 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.013 | 0.690 ± 0.166 | 0.140 ± 0.188 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.043 ± 0.011 | 0.673 ± 0.120 | 0.080 ± 0.162 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.465 ± 0.070 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.051 ± 0.014 | 0.791 ± 0.067 | 0.240 ± 0.142 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.043 ± 0.021 | 0.713 ± 0.181 | 0.080 ± 0.162 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.569 ± 0.081 | 0.060 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.078 ± 0.005 | 0.892 ± 0.023 | 0.260 ± 0.208 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.062 ± 0.018 | 0.817 ± 0.070 | 0.140 ± 0.167 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.535 ± 0.086 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.073 ± 0.005 | 0.862 ± 0.048 | 0.260 ± 0.257 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.063 ± 0.014 | 0.810 ± 0.060 | 0.120 ± 0.162 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.543 ± 0.082 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.162 ± 0.048 | 0.677 ± 0.111 | 0.133 ± 0.133 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.145 ± 0.032 | 0.657 ± 0.103 | 0.125 ± 0.072 |
| 0.05 | 128 | Spectral signature | 0.076 ± 0.072 | 0.518 ± 0.082 | 0.071 ± 0.056 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.272 ± 0.061 | 0.873 ± 0.059 | 0.435 ± 0.231 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.289 ± 0.048 | 0.889 ± 0.047 | 0.482 ± 0.191 |
| 0.05 | 1024 | Spectral signature | 0.110 ± 0.066 | 0.516 ± 0.130 | 0.118 ± 0.067 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.346 ± 0.076 | 0.903 ± 0.062 | 0.475 ± 0.227 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.338 ± 0.052 | 0.906 ± 0.038 | 0.447 ± 0.193 |
| 0.05 | 8192 | Spectral signature | 0.079 ± 0.055 | 0.517 ± 0.062 | 0.067 ± 0.053 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.327 ± 0.054 | 0.896 ± 0.052 | 0.455 ± 0.135 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.351 ± 0.059 | 0.911 ± 0.038 | 0.443 ± 0.166 |
| 0.05 | None | Spectral signature | 0.091 ± 0.042 | 0.506 ± 0.052 | 0.063 ± 0.044 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.307 ± 0.058 | 0.750 ± 0.072 | 0.235 ± 0.078 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.293 ± 0.062 | 0.714 ± 0.075 | 0.181 ± 0.091 |
| 0.1 | 128 | Spectral signature | 0.197 ± 0.065 | 0.561 ± 0.051 | 0.124 ± 0.077 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.569 ± 0.053 | 0.930 ± 0.025 | 0.663 ± 0.101 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.551 ± 0.029 | 0.932 ± 0.017 | 0.650 ± 0.064 |
| 0.1 | 1024 | Spectral signature | 0.510 ± 0.045 | 0.845 ± 0.037 | 0.543 ± 0.067 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.714 ± 0.086 | 0.963 ± 0.019 | 0.837 ± 0.077 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.628 ± 0.068 | 0.946 ± 0.023 | 0.685 ± 0.142 |
| 0.1 | 8192 | Spectral signature | 0.625 ± 0.037 | 0.915 ± 0.016 | 0.730 ± 0.036 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.765 ± 0.050 | 0.971 ± 0.009 | 0.861 ± 0.060 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.626 ± 0.039 | 0.951 ± 0.018 | 0.711 ± 0.099 |
| 0.1 | None | Spectral signature | 0.641 ± 0.032 | 0.924 ± 0.019 | 0.767 ± 0.063 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9984, CA drop=-0.0022 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.472, 1024 shots: 0.747, 8192 shots: 0.833, None shots: 0.848 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

