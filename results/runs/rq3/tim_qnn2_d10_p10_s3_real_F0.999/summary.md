# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9970 | 1.0000 | 0.0140 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.490 | 0.799 | 0.342 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.472 | 0.777 | 0.254 |
| Spectral signature | 128 | 0.398 | 0.681 | 0.250 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.914 | 0.982 | 0.930 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.884 | 0.975 | 0.900 |
| Spectral signature | 1024 | 0.698 | 0.934 | 0.818 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.944 | 0.992 | 0.960 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.942 | 0.993 | 0.962 |
| Spectral signature | 8192 | 0.736 | 0.968 | 0.910 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.938 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.933 | 0.998 | 1.000 |
| Spectral signature | exact | 0.755 | 0.978 | 0.938 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.042 ± 0.018 | 0.720 ± 0.134 | 0.160 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.040 ± 0.015 | 0.694 ± 0.117 | 0.080 ± 0.222 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.596 ± 0.100 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.063 ± 0.016 | 0.869 ± 0.092 | 0.240 ± 0.208 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.064 ± 0.008 | 0.897 ± 0.027 | 0.360 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.554 ± 0.171 | 0.992 ± 0.008 | 0.960 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.095 ± 0.011 | 0.968 ± 0.015 | 0.840 ± 0.208 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.091 ± 0.015 | 0.979 ± 0.020 | 0.880 ± 0.222 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.856 ± 0.132 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.459 ± 0.552 | 0.948 ± 0.061 | 0.400 ± 0.680 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.189 ± 0.066 | 0.769 ± 0.124 | 0.308 ± 0.205 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.166 ± 0.047 | 0.715 ± 0.106 | 0.162 ± 0.141 |
| 0.05 | 128 | Spectral signature | 0.172 ± 0.069 | 0.623 ± 0.126 | 0.177 ± 0.099 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.412 ± 0.253 | 0.928 ± 0.038 | 0.669 ± 0.201 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.462 ± 0.253 | 0.934 ± 0.032 | 0.731 ± 0.165 |
| 0.05 | 1024 | Spectral signature | 0.658 ± 0.051 | 0.955 ± 0.028 | 0.854 ± 0.052 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.919 ± 0.059 | 0.994 ± 0.007 | 0.946 ± 0.099 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.908 ± 0.052 | 0.996 ± 0.004 | 0.977 ± 0.026 |
| 0.05 | 8192 | Spectral signature | 0.800 ± 0.000 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.924 ± 0.054 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.892 ± 0.063 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.316 ± 0.094 | 0.736 ± 0.105 | 0.200 ± 0.160 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.309 ± 0.100 | 0.727 ± 0.127 | 0.214 ± 0.146 |
| 0.1 | 128 | Spectral signature | 0.271 ± 0.118 | 0.687 ± 0.089 | 0.221 ± 0.105 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.814 ± 0.140 | 0.967 ± 0.031 | 0.871 ± 0.110 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.807 ± 0.054 | 0.974 ± 0.009 | 0.886 ± 0.060 |
| 0.1 | 1024 | Spectral signature | 0.709 ± 0.054 | 0.971 ± 0.022 | 0.854 ± 0.097 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.922 ± 0.036 | 0.993 ± 0.005 | 0.964 ± 0.031 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.926 ± 0.037 | 0.995 ± 0.003 | 0.964 ± 0.031 |
| 0.1 | 8192 | Spectral signature | 0.777 ± 0.024 | 0.993 ± 0.007 | 0.968 ± 0.036 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.930 ± 0.059 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.908 ± 0.035 | 0.999 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0060 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.490, 1024 shots: 0.914, 8192 shots: 0.944, None shots: 0.938 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

