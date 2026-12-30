# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9654 | 0.8458 | 0.0076 | 0.990 (0.989–0.992) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.615 | 0.803 | 0.320 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 128 | 0.611 | 0.801 | 0.281 |
| Spectral signature | 128 | 0.458 | 0.630 | 0.169 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.788 | 0.925 | 0.724 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.778 | 0.923 | 0.708 |
| Spectral signature | 1024 | 0.537 | 0.735 | 0.434 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.816 | 0.949 | 0.786 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.800 | 0.945 | 0.760 |
| Spectral signature | 8192 | 0.547 | 0.748 | 0.504 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.815 | 0.947 | 0.779 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.800 | 0.946 | 0.766 |
| Spectral signature | exact | 0.550 | 0.752 | 0.520 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.005 | 0.680 ± 0.124 | 0.180 ± 0.239 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.010 | 0.601 ± 0.147 | 0.100 ± 0.152 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.510 ± 0.079 | 0.100 ± 0.088 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.048 ± 0.008 | 0.744 ± 0.098 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.032 ± 0.019 | 0.584 ± 0.187 | 0.080 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.032 ± 0.089 | 0.468 ± 0.108 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.053 ± 0.016 | 0.792 ± 0.130 | 0.100 ± 0.176 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.026 ± 0.014 | 0.518 ± 0.203 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.457 ± 0.116 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.055 ± 0.015 | 0.799 ± 0.081 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.026 ± 0.015 | 0.610 ± 0.155 | 0.060 ± 0.068 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.465 ± 0.121 | 0.100 ± 0.088 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.159 ± 0.042 | 0.685 ± 0.080 | 0.133 ± 0.088 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.153 ± 0.031 | 0.658 ± 0.106 | 0.145 ± 0.033 |
| 0.05 | 128 | Spectral signature | 0.063 ± 0.066 | 0.493 ± 0.075 | 0.051 ± 0.066 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.246 ± 0.047 | 0.830 ± 0.068 | 0.349 ± 0.333 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.163 ± 0.106 | 0.689 ± 0.138 | 0.165 ± 0.323 |
| 0.05 | 1024 | Spectral signature | 0.063 ± 0.046 | 0.439 ± 0.054 | 0.051 ± 0.028 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.256 ± 0.069 | 0.823 ± 0.063 | 0.224 ± 0.240 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.094 ± 0.050 | 0.572 ± 0.102 | 0.024 ± 0.020 |
| 0.05 | 8192 | Spectral signature | 0.069 ± 0.051 | 0.430 ± 0.058 | 0.047 ± 0.047 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.312 ± 0.039 | 0.861 ± 0.031 | 0.376 ± 0.327 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.106 ± 0.057 | 0.577 ± 0.151 | 0.027 ± 0.022 |
| 0.05 | None | Spectral signature | 0.069 ± 0.036 | 0.428 ± 0.053 | 0.059 ± 0.046 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.295 ± 0.052 | 0.723 ± 0.038 | 0.226 ± 0.119 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.305 ± 0.056 | 0.721 ± 0.060 | 0.219 ± 0.119 |
| 0.1 | 128 | Spectral signature | 0.132 ± 0.039 | 0.505 ± 0.045 | 0.056 ± 0.024 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.549 ± 0.056 | 0.878 ± 0.035 | 0.639 ± 0.071 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.523 ± 0.150 | 0.845 ± 0.119 | 0.587 ± 0.180 |
| 0.1 | 1024 | Spectral signature | 0.110 ± 0.020 | 0.488 ± 0.043 | 0.065 ± 0.037 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.642 ± 0.073 | 0.903 ± 0.023 | 0.674 ± 0.061 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.679 ± 0.081 | 0.895 ± 0.037 | 0.689 ± 0.074 |
| 0.1 | 8192 | Spectral signature | 0.120 ± 0.038 | 0.466 ± 0.048 | 0.059 ± 0.039 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.670 ± 0.065 | 0.910 ± 0.027 | 0.711 ± 0.072 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.712 ± 0.045 | 0.908 ± 0.029 | 0.706 ± 0.066 |
| 0.1 | None | Spectral signature | 0.123 ± 0.035 | 0.461 ± 0.050 | 0.070 ± 0.034 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.8458, CA drop=+0.0180 -> NOT VALID: fix the reproduction first

