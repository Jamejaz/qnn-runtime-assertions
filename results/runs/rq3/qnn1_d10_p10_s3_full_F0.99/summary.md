# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9649 | 0.8687 | 0.0069 | 0.990 (0.988–0.992) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.632 | 0.816 | 0.311 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.613 | 0.802 | 0.331 |
| Spectral signature | 128 | 0.447 | 0.615 | 0.166 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.779 | 0.928 | 0.575 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.763 | 0.921 | 0.620 |
| Spectral signature | 1024 | 0.518 | 0.703 | 0.318 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.815 | 0.947 | 0.680 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.764 | 0.925 | 0.679 |
| Spectral signature | 8192 | 0.528 | 0.716 | 0.354 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | exact | 0.823 | 0.947 | 0.657 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.765 | 0.924 | 0.685 |
| Spectral signature | exact | 0.530 | 0.719 | 0.356 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.042 ± 0.007 | 0.718 ± 0.081 | 0.060 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.012 | 0.708 ± 0.125 | 0.120 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.064 ± 0.109 | 0.603 ± 0.118 | 0.200 ± 0.152 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.059 ± 0.011 | 0.835 ± 0.068 | 0.240 ± 0.286 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.056 ± 0.010 | 0.855 ± 0.084 | 0.340 ± 0.286 |
| 0.01 | 1024 | Spectral signature | 0.304 ± 0.247 | 0.818 ± 0.132 | 0.540 ± 0.324 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.061 ± 0.012 | 0.838 ± 0.038 | 0.200 ± 0.232 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.061 ± 0.009 | 0.843 ± 0.046 | 0.240 ± 0.167 |
| 0.01 | 8192 | Spectral signature | 0.448 ± 0.206 | 0.853 ± 0.103 | 0.680 ± 0.239 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.066 ± 0.015 | 0.821 ± 0.048 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.064 ± 0.012 | 0.844 ± 0.062 | 0.260 ± 0.111 |
| 0.01 | None | Spectral signature | 0.480 ± 0.172 | 0.864 ± 0.093 | 0.680 ± 0.162 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.151 ± 0.055 | 0.673 ± 0.140 | 0.118 ± 0.154 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.156 ± 0.034 | 0.693 ± 0.073 | 0.173 ± 0.088 |
| 0.05 | 128 | Spectral signature | 0.157 ± 0.050 | 0.622 ± 0.070 | 0.188 ± 0.050 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.280 ± 0.011 | 0.874 ± 0.027 | 0.431 ± 0.073 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.277 ± 0.030 | 0.882 ± 0.030 | 0.514 ± 0.102 |
| 0.05 | 1024 | Spectral signature | 0.454 ± 0.038 | 0.852 ± 0.049 | 0.573 ± 0.058 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.329 ± 0.030 | 0.899 ± 0.035 | 0.522 ± 0.125 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.320 ± 0.057 | 0.899 ± 0.055 | 0.588 ± 0.160 |
| 0.05 | 8192 | Spectral signature | 0.491 ± 0.042 | 0.879 ± 0.040 | 0.624 ± 0.063 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.321 ± 0.020 | 0.894 ± 0.033 | 0.427 ± 0.020 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.332 ± 0.025 | 0.905 ± 0.023 | 0.576 ± 0.104 |
| 0.05 | None | Spectral signature | 0.507 ± 0.052 | 0.883 ± 0.051 | 0.635 ± 0.074 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.309 ± 0.057 | 0.736 ± 0.049 | 0.202 ± 0.125 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.304 ± 0.044 | 0.732 ± 0.037 | 0.213 ± 0.093 |
| 0.1 | 128 | Spectral signature | 0.295 ± 0.094 | 0.673 ± 0.081 | 0.217 ± 0.107 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.524 ± 0.028 | 0.917 ± 0.016 | 0.600 ± 0.032 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.526 ± 0.024 | 0.915 ± 0.011 | 0.615 ± 0.031 |
| 0.1 | 1024 | Spectral signature | 0.532 ± 0.028 | 0.848 ± 0.022 | 0.569 ± 0.055 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.657 ± 0.055 | 0.948 ± 0.014 | 0.728 ± 0.073 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.671 ± 0.049 | 0.951 ± 0.014 | 0.767 ± 0.075 |
| 0.1 | 8192 | Spectral signature | 0.550 ± 0.036 | 0.867 ± 0.016 | 0.606 ± 0.055 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.659 ± 0.031 | 0.950 ± 0.010 | 0.741 ± 0.035 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.683 ± 0.038 | 0.952 ± 0.014 | 0.741 ± 0.059 |
| 0.1 | None | Spectral signature | 0.560 ± 0.039 | 0.871 ± 0.016 | 0.607 ± 0.076 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.8687, CA drop=+0.0224 -> NOT VALID: fix the reproduction first

