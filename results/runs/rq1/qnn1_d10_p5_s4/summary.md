# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 5%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9841 | 0.9984 | 0.9987 | 0.101 (0.048–0.150) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.423 | 0.719 | 0.255 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.423 | 0.720 | 0.255 |
| Spectral signature | 128 | 0.191 | 0.486 | 0.048 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.740 | 0.927 | 0.732 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.685 | 0.891 | 0.645 |
| Spectral signature | 1024 | 0.167 | 0.458 | 0.019 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.838 | 0.965 | 0.866 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.754 | 0.937 | 0.778 |
| Spectral signature | 8192 | 0.167 | 0.451 | 0.024 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.849 | 0.969 | 0.882 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.768 | 0.943 | 0.800 |
| Spectral signature | exact | 0.167 | 0.450 | 0.024 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.005 | 0.661 ± 0.041 | 0.060 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.005 | 0.625 ± 0.026 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.523 ± 0.066 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.040 ± 0.008 | 0.695 ± 0.041 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.025 ± 0.011 | 0.580 ± 0.130 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.440 ± 0.168 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.040 ± 0.010 | 0.687 ± 0.075 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.036 ± 0.013 | 0.667 ± 0.095 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.441 ± 0.077 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.041 ± 0.006 | 0.669 ± 0.081 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.039 ± 0.016 | 0.689 ± 0.086 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.440 ± 0.078 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.141 ± 0.010 | 0.648 ± 0.050 | 0.098 ± 0.071 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.129 ± 0.013 | 0.614 ± 0.049 | 0.067 ± 0.013 |
| 0.05 | 128 | Spectral signature | 0.044 ± 0.042 | 0.503 ± 0.071 | 0.035 ± 0.040 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.209 ± 0.025 | 0.778 ± 0.043 | 0.086 ± 0.066 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.145 ± 0.032 | 0.661 ± 0.099 | 0.047 ± 0.061 |
| 0.05 | 1024 | Spectral signature | 0.019 ± 0.016 | 0.441 ± 0.043 | 0.020 ± 0.017 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.209 ± 0.023 | 0.792 ± 0.030 | 0.102 ± 0.036 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.151 ± 0.044 | 0.655 ± 0.120 | 0.047 ± 0.074 |
| 0.05 | 8192 | Spectral signature | 0.022 ± 0.022 | 0.437 ± 0.023 | 0.016 ± 0.020 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.229 ± 0.024 | 0.810 ± 0.025 | 0.106 ± 0.061 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.150 ± 0.024 | 0.676 ± 0.068 | 0.055 ± 0.072 |
| 0.05 | None | Spectral signature | 0.028 ± 0.029 | 0.435 ± 0.023 | 0.016 ± 0.020 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.280 ± 0.030 | 0.707 ± 0.029 | 0.161 ± 0.051 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.267 ± 0.054 | 0.659 ± 0.079 | 0.111 ± 0.081 |
| 0.1 | 128 | Spectral signature | 0.113 ± 0.015 | 0.493 ± 0.022 | 0.033 ± 0.024 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.508 ± 0.114 | 0.859 ± 0.056 | 0.589 ± 0.160 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.583 ± 0.131 | 0.884 ± 0.036 | 0.615 ± 0.186 |
| 0.1 | 1024 | Spectral signature | 0.076 ± 0.018 | 0.433 ± 0.030 | 0.024 ± 0.006 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.782 ± 0.072 | 0.944 ± 0.046 | 0.819 ± 0.091 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.773 ± 0.050 | 0.946 ± 0.014 | 0.813 ± 0.059 |
| 0.1 | 8192 | Spectral signature | 0.050 ± 0.015 | 0.414 ± 0.042 | 0.007 ± 0.015 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.790 ± 0.032 | 0.954 ± 0.015 | 0.830 ± 0.026 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.794 ± 0.043 | 0.951 ± 0.026 | 0.820 ± 0.032 |
| 0.1 | None | Spectral signature | 0.046 ± 0.014 | 0.408 ± 0.037 | 0.013 ± 0.017 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9984, CA drop=+0.0017 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.423, 1024 shots: 0.740, 8192 shots: 0.838, None shots: 0.849 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

