# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9858 | 0.9991 | 0.9962 | 0.179 (0.079–0.265) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.471 | 0.665 | 0.188 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.344 | 0.464 | 0.027 |
| Spectral signature | 128 | 0.311 | 0.441 | 0.027 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.669 | 0.831 | 0.507 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.610 | 0.803 | 0.329 |
| Spectral signature | 1024 | 0.305 | 0.442 | 0.015 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.739 | 0.879 | 0.653 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.175 | 0.339 | 0.007 |
| Spectral signature | 8192 | 0.314 | 0.446 | 0.008 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | exact | 0.743 | 0.875 | 0.660 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.170 | 0.332 | 0.008 |
| Spectral signature | exact | 0.316 | 0.446 | 0.006 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.012 | 0.697 ± 0.107 | 0.240 ± 0.142 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.015 | 0.585 ± 0.129 | 0.020 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.424 ± 0.092 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.044 ± 0.014 | 0.721 ± 0.110 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.044 ± 0.014 | 0.708 ± 0.061 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.433 ± 0.063 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.054 ± 0.014 | 0.758 ± 0.081 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.051 ± 0.015 | 0.730 ± 0.080 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.420 ± 0.097 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.059 ± 0.009 | 0.767 ± 0.067 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.050 ± 0.017 | 0.742 ± 0.084 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.424 ± 0.103 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.135 ± 0.013 | 0.637 ± 0.036 | 0.067 ± 0.037 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.123 ± 0.037 | 0.587 ± 0.093 | 0.067 ± 0.056 |
| 0.05 | 128 | Spectral signature | 0.025 ± 0.017 | 0.421 ± 0.049 | 0.027 ± 0.013 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.198 ± 0.022 | 0.753 ± 0.043 | 0.071 ± 0.078 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.184 ± 0.023 | 0.728 ± 0.044 | 0.024 ± 0.032 |
| 0.05 | 1024 | Spectral signature | 0.025 ± 0.011 | 0.412 ± 0.027 | 0.012 ± 0.013 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.228 ± 0.038 | 0.791 ± 0.053 | 0.020 ± 0.054 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.215 ± 0.047 | 0.770 ± 0.043 | 0.004 ± 0.011 |
| 0.05 | 8192 | Spectral signature | 0.009 ± 0.017 | 0.402 ± 0.029 | 0.008 ± 0.013 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.251 ± 0.031 | 0.805 ± 0.044 | 0.035 ± 0.044 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.233 ± 0.021 | 0.777 ± 0.034 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.009 ± 0.017 | 0.394 ± 0.028 | 0.012 ± 0.022 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.243 ± 0.033 | 0.639 ± 0.039 | 0.144 ± 0.026 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.210 ± 0.054 | 0.587 ± 0.087 | 0.102 ± 0.102 |
| 0.1 | 128 | Spectral signature | 0.080 ± 0.014 | 0.467 ± 0.028 | 0.019 ± 0.020 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.347 ± 0.021 | 0.775 ± 0.026 | 0.135 ± 0.081 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.327 ± 0.020 | 0.755 ± 0.008 | 0.048 ± 0.034 |
| 0.1 | 1024 | Spectral signature | 0.068 ± 0.015 | 0.442 ± 0.018 | 0.015 ± 0.013 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.414 ± 0.039 | 0.833 ± 0.028 | 0.144 ± 0.057 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.391 ± 0.020 | 0.804 ± 0.020 | 0.043 ± 0.015 |
| 0.1 | 8192 | Spectral signature | 0.055 ± 0.012 | 0.410 ± 0.027 | 0.007 ± 0.015 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.424 ± 0.034 | 0.843 ± 0.025 | 0.131 ± 0.071 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.402 ± 0.013 | 0.812 ± 0.015 | 0.041 ± 0.017 |
| 0.1 | None | Spectral signature | 0.043 ± 0.010 | 0.410 ± 0.031 | 0.017 ± 0.017 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=+0.0014 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.471, 1024 shots: 0.669, 8192 shots: 0.739, None shots: 0.743 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

