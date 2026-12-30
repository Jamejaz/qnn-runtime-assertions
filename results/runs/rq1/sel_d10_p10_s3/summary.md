# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9839 | 0.9975 | 0.9978 | 0.089 (0.031–0.142) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.611 | 0.802 | 0.331 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.618 | 0.806 | 0.336 |
| Spectral signature | 128 | 0.425 | 0.590 | 0.143 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.780 | 0.930 | 0.683 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.800 | 0.937 | 0.694 |
| Spectral signature | 1024 | 0.494 | 0.680 | 0.304 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.861 | 0.969 | 0.861 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.847 | 0.961 | 0.816 |
| Spectral signature | 8192 | 0.500 | 0.689 | 0.376 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | exact | 0.867 | 0.973 | 0.870 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.859 | 0.965 | 0.826 |
| Spectral signature | exact | 0.505 | 0.693 | 0.385 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.007 | 0.734 ± 0.078 | 0.100 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.013 | 0.642 ± 0.133 | 0.100 ± 0.215 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.469 ± 0.098 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.058 ± 0.024 | 0.828 ± 0.126 | 0.340 ± 0.257 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.056 ± 0.015 | 0.825 ± 0.096 | 0.260 ± 0.208 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.480 ± 0.106 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.076 ± 0.002 | 0.908 ± 0.018 | 0.300 ± 0.152 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.068 ± 0.012 | 0.878 ± 0.036 | 0.220 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.437 ± 0.136 | 0.080 ± 0.162 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.080 ± 0.002 | 0.909 ± 0.014 | 0.200 ± 0.088 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.074 ± 0.006 | 0.893 ± 0.026 | 0.180 ± 0.162 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.471 ± 0.130 | 0.100 ± 0.124 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.163 ± 0.021 | 0.701 ± 0.064 | 0.153 ± 0.096 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.148 ± 0.040 | 0.664 ± 0.094 | 0.129 ± 0.101 |
| 0.05 | 128 | Spectral signature | 0.054 ± 0.030 | 0.480 ± 0.045 | 0.039 ± 0.017 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.268 ± 0.039 | 0.871 ± 0.049 | 0.424 ± 0.156 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.262 ± 0.043 | 0.876 ± 0.039 | 0.420 ± 0.198 |
| 0.05 | 1024 | Spectral signature | 0.135 ± 0.090 | 0.554 ± 0.073 | 0.133 ± 0.088 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.321 ± 0.041 | 0.916 ± 0.026 | 0.525 ± 0.148 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.301 ± 0.022 | 0.910 ± 0.028 | 0.447 ± 0.155 |
| 0.05 | 8192 | Spectral signature | 0.117 ± 0.088 | 0.501 ± 0.067 | 0.133 ± 0.101 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.319 ± 0.021 | 0.918 ± 0.022 | 0.486 ± 0.112 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.283 ± 0.052 | 0.904 ± 0.031 | 0.443 ± 0.165 |
| 0.05 | None | Spectral signature | 0.176 ± 0.054 | 0.552 ± 0.058 | 0.200 ± 0.080 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.294 ± 0.054 | 0.717 ± 0.063 | 0.196 ± 0.089 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.304 ± 0.061 | 0.728 ± 0.073 | 0.209 ± 0.100 |
| 0.1 | 128 | Spectral signature | 0.193 ± 0.117 | 0.557 ± 0.102 | 0.113 ± 0.102 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.471 ± 0.018 | 0.894 ± 0.016 | 0.485 ± 0.076 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.454 ± 0.054 | 0.894 ± 0.014 | 0.461 ± 0.065 |
| 0.1 | 1024 | Spectral signature | 0.357 ± 0.059 | 0.713 ± 0.064 | 0.337 ± 0.041 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.537 ± 0.032 | 0.927 ± 0.007 | 0.617 ± 0.030 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.517 ± 0.021 | 0.930 ± 0.010 | 0.604 ± 0.061 |
| 0.1 | 8192 | Spectral signature | 0.409 ± 0.052 | 0.765 ± 0.033 | 0.428 ± 0.086 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.552 ± 0.040 | 0.936 ± 0.010 | 0.630 ± 0.090 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.513 ± 0.022 | 0.933 ± 0.017 | 0.626 ± 0.066 |
| 0.1 | None | Spectral signature | 0.422 ± 0.053 | 0.762 ± 0.046 | 0.439 ± 0.074 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9975, CA drop=+0.0031 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.618, 1024 shots: 0.800, 8192 shots: 0.861, None shots: 0.867 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

