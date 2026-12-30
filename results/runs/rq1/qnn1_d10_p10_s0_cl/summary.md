# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9860 | 0.7441 | 0.9978 | 0.098 (0.049–0.152) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.663 | 0.765 | 0.304 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.672 | 0.776 | 0.309 |
| Spectral signature | 128 | 0.523 | 0.542 | 0.074 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.845 | 0.938 | 0.740 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.820 | 0.920 | 0.718 |
| Spectral signature | 1024 | 0.583 | 0.636 | 0.129 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.904 | 0.975 | 0.885 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.872 | 0.953 | 0.823 |
| Spectral signature | 8192 | 0.597 | 0.661 | 0.152 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.917 | 0.978 | 0.903 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.885 | 0.959 | 0.853 |
| Spectral signature | exact | 0.593 | 0.667 | 0.158 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.006 | 0.664 ± 0.062 | 0.120 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.041 ± 0.008 | 0.656 ± 0.063 | 0.080 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.477 ± 0.130 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.052 ± 0.016 | 0.777 ± 0.135 | 0.140 ± 0.142 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.037 ± 0.013 | 0.653 ± 0.122 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.417 ± 0.098 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.049 ± 0.012 | 0.786 ± 0.053 | 0.160 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.033 ± 0.006 | 0.582 ± 0.088 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.422 ± 0.081 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.049 ± 0.014 | 0.770 ± 0.108 | 0.140 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.034 ± 0.006 | 0.583 ± 0.125 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.409 ± 0.091 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.142 ± 0.033 | 0.630 ± 0.080 | 0.102 ± 0.083 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.128 ± 0.025 | 0.616 ± 0.077 | 0.094 ± 0.088 |
| 0.05 | 128 | Spectral signature | 0.044 ± 0.025 | 0.468 ± 0.037 | 0.035 ± 0.032 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.219 ± 0.043 | 0.809 ± 0.060 | 0.255 ± 0.191 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.146 ± 0.037 | 0.659 ± 0.081 | 0.086 ± 0.056 |
| 0.05 | 1024 | Spectral signature | 0.047 ± 0.039 | 0.464 ± 0.059 | 0.031 ± 0.033 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.238 ± 0.055 | 0.810 ± 0.059 | 0.267 ± 0.126 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.142 ± 0.034 | 0.646 ± 0.064 | 0.078 ± 0.049 |
| 0.05 | 8192 | Spectral signature | 0.041 ± 0.053 | 0.404 ± 0.039 | 0.039 ± 0.038 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.215 ± 0.031 | 0.770 ± 0.059 | 0.204 ± 0.159 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.142 ± 0.031 | 0.652 ± 0.065 | 0.059 ± 0.030 |
| 0.05 | None | Spectral signature | 0.041 ± 0.047 | 0.390 ± 0.068 | 0.039 ± 0.038 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.277 ± 0.042 | 0.687 ± 0.060 | 0.128 ± 0.074 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.241 ± 0.057 | 0.636 ± 0.072 | 0.109 ± 0.030 |
| 0.1 | 128 | Spectral signature | 0.104 ± 0.057 | 0.491 ± 0.047 | 0.037 ± 0.023 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.446 ± 0.115 | 0.865 ± 0.090 | 0.476 ± 0.159 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.375 ± 0.134 | 0.799 ± 0.160 | 0.293 ± 0.184 |
| 0.1 | 1024 | Spectral signature | 0.098 ± 0.035 | 0.439 ± 0.044 | 0.031 ± 0.033 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.602 ± 0.095 | 0.941 ± 0.030 | 0.713 ± 0.154 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.544 ± 0.198 | 0.900 ± 0.094 | 0.644 ± 0.278 |
| 0.1 | 8192 | Spectral signature | 0.089 ± 0.029 | 0.439 ± 0.025 | 0.039 ± 0.015 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.608 ± 0.055 | 0.942 ± 0.023 | 0.713 ± 0.093 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.557 ± 0.193 | 0.894 ± 0.118 | 0.646 ± 0.312 |
| 0.1 | None | Spectral signature | 0.086 ± 0.028 | 0.425 ± 0.027 | 0.035 ± 0.022 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.7441, CA drop=-0.0019 -> NOT VALID: fix the reproduction first

