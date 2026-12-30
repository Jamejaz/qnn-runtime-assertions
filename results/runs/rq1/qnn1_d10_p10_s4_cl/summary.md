# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9863 | 0.8867 | 0.9987 | 0.101 (0.048–0.150) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.669 | 0.772 | 0.247 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.632 | 0.721 | 0.153 |
| Spectral signature | 128 | 0.513 | 0.512 | 0.050 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.828 | 0.930 | 0.646 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.759 | 0.876 | 0.446 |
| Spectral signature | 1024 | 0.542 | 0.569 | 0.098 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.893 | 0.966 | 0.853 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.832 | 0.929 | 0.613 |
| Spectral signature | 8192 | 0.557 | 0.592 | 0.113 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.904 | 0.970 | 0.883 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.833 | 0.930 | 0.592 |
| Spectral signature | exact | 0.557 | 0.597 | 0.124 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.011 | 0.723 ± 0.103 | 0.260 ± 0.188 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.035 ± 0.016 | 0.641 ± 0.142 | 0.120 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.080 ± 0.099 | 0.619 ± 0.170 | 0.160 ± 0.226 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.062 ± 0.006 | 0.832 ± 0.054 | 0.180 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.060 ± 0.008 | 0.826 ± 0.035 | 0.120 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.080 ± 0.070 | 0.724 ± 0.063 | 0.280 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.073 ± 0.018 | 0.844 ± 0.054 | 0.220 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.071 ± 0.007 | 0.857 ± 0.010 | 0.160 ± 0.142 |
| 0.01 | 8192 | Spectral signature | 0.080 ± 0.070 | 0.803 ± 0.082 | 0.360 ± 0.167 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.072 ± 0.023 | 0.802 ± 0.118 | 0.220 ± 0.239 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.068 ± 0.008 | 0.852 ± 0.013 | 0.240 ± 0.208 |
| 0.01 | None | Spectral signature | 0.112 ± 0.054 | 0.799 ± 0.085 | 0.360 ± 0.188 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.179 ± 0.031 | 0.727 ± 0.069 | 0.188 ± 0.131 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.175 ± 0.025 | 0.751 ± 0.065 | 0.196 ± 0.079 |
| 0.05 | 128 | Spectral signature | 0.170 ± 0.058 | 0.625 ± 0.050 | 0.173 ± 0.096 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.262 ± 0.016 | 0.857 ± 0.017 | 0.278 ± 0.137 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.256 ± 0.036 | 0.862 ± 0.015 | 0.247 ± 0.160 |
| 0.05 | 1024 | Spectral signature | 0.309 ± 0.030 | 0.823 ± 0.039 | 0.341 ± 0.072 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.316 ± 0.008 | 0.904 ± 0.012 | 0.380 ± 0.115 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.322 ± 0.011 | 0.902 ± 0.016 | 0.310 ± 0.165 |
| 0.05 | 8192 | Spectral signature | 0.409 ± 0.044 | 0.872 ± 0.046 | 0.498 ± 0.072 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.328 ± 0.028 | 0.912 ± 0.018 | 0.459 ± 0.118 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.329 ± 0.013 | 0.904 ± 0.022 | 0.337 ± 0.178 |
| 0.05 | None | Spectral signature | 0.413 ± 0.059 | 0.881 ± 0.043 | 0.510 ± 0.084 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.321 ± 0.078 | 0.749 ± 0.094 | 0.174 ± 0.068 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.292 ± 0.044 | 0.758 ± 0.058 | 0.200 ± 0.057 |
| 0.1 | 128 | Spectral signature | 0.225 ± 0.055 | 0.626 ± 0.045 | 0.128 ± 0.019 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.486 ± 0.063 | 0.889 ± 0.046 | 0.378 ± 0.133 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.480 ± 0.036 | 0.903 ± 0.025 | 0.417 ± 0.089 |
| 0.1 | 1024 | Spectral signature | 0.441 ± 0.062 | 0.837 ± 0.040 | 0.419 ± 0.098 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.557 ± 0.071 | 0.920 ± 0.035 | 0.443 ± 0.148 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.539 ± 0.051 | 0.927 ± 0.019 | 0.476 ± 0.121 |
| 0.1 | 8192 | Spectral signature | 0.510 ± 0.058 | 0.887 ± 0.029 | 0.519 ± 0.096 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.543 ± 0.085 | 0.925 ± 0.026 | 0.535 ± 0.121 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.543 ± 0.033 | 0.929 ± 0.015 | 0.483 ± 0.126 |
| 0.1 | None | Spectral signature | 0.502 ± 0.070 | 0.892 ± 0.032 | 0.509 ± 0.077 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.8867, CA drop=-0.0005 -> NOT VALID: fix the reproduction first

