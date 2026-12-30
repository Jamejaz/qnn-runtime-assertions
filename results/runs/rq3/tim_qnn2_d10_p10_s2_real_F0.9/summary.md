# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9820 | 1.0000 | 0.7420 | 0.900 (0.898–0.904) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.323 | 0.618 | 0.076 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.325 | 0.631 | 0.090 |
| Spectral signature | 128 | 0.221 | 0.518 | 0.060 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.585 | 0.892 | 0.496 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.589 | 0.894 | 0.444 |
| Spectral signature | 1024 | 0.453 | 0.768 | 0.324 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.919 | 0.989 | 0.952 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.936 | 0.994 | 0.982 |
| Spectral signature | 8192 | 0.616 | 0.887 | 0.674 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.897 | 0.940 | 0.866 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | exact | 0.928 | 0.999 | 0.990 |
| Spectral signature | exact | 0.627 | 0.908 | 0.764 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.007 | 0.744 ± 0.134 | 0.160 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.023 | 0.556 ± 0.260 | 0.000 ± 0.000 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.547 ± 0.064 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.021 | 0.790 ± 0.179 | 0.240 ± 0.324 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.053 ± 0.013 | 0.808 ± 0.130 | 0.200 ± 0.304 |
| 0.01 | 1024 | Spectral signature | 0.185 ± 0.160 | 0.829 ± 0.068 | 0.440 ± 0.272 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.084 ± 0.017 | 0.848 ± 0.037 | 0.139 ± 0.269 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.071 ± 0.013 | 0.880 ± 0.039 | 0.240 ± 0.272 |
| 0.01 | 8192 | Spectral signature | 0.492 ± 0.160 | 0.952 ± 0.035 | 0.720 ± 0.283 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.833 ± 0.094 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.092 ± 0.024 | 0.862 ± 0.030 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.585 ± 0.209 | 0.980 ± 0.025 | 0.800 ± 0.304 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.160 ± 0.014 | 0.667 ± 0.033 | 0.168 ± 0.082 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.145 ± 0.038 | 0.637 ± 0.072 | 0.072 ± 0.042 |
| 0.05 | 128 | Spectral signature | 0.076 ± 0.060 | 0.496 ± 0.073 | 0.080 ± 0.079 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.236 ± 0.011 | 0.837 ± 0.025 | 0.288 ± 0.119 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.203 ± 0.061 | 0.865 ± 0.130 | 0.360 ± 0.287 |
| 0.05 | 1024 | Spectral signature | 0.337 ± 0.077 | 0.844 ± 0.071 | 0.408 ± 0.124 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.328 ± 0.030 | 0.909 ± 0.017 | 0.352 ± 0.124 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.314 ± 0.043 | 0.910 ± 0.022 | 0.320 ± 0.186 |
| 0.05 | 8192 | Spectral signature | 0.641 ± 0.102 | 0.964 ± 0.018 | 0.824 ± 0.125 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.876 ± 0.074 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.338 ± 0.031 | 0.877 ± 0.011 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.654 ± 0.082 | 0.976 ± 0.020 | 0.824 ± 0.103 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.228 ± 0.020 | 0.614 ± 0.038 | 0.107 ± 0.052 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.210 ± 0.112 | 0.568 ± 0.199 | 0.056 ± 0.046 |
| 0.1 | 128 | Spectral signature | 0.113 ± 0.046 | 0.517 ± 0.054 | 0.052 ± 0.038 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.401 ± 0.104 | 0.840 ± 0.096 | 0.370 ± 0.221 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.416 ± 0.036 | 0.863 ± 0.040 | 0.415 ± 0.161 |
| 0.1 | 1024 | Spectral signature | 0.462 ± 0.044 | 0.826 ± 0.033 | 0.411 ± 0.079 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.718 ± 0.267 | 0.958 ± 0.046 | 0.737 ± 0.319 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.839 ± 0.223 | 0.985 ± 0.030 | 0.900 ± 0.227 |
| 0.1 | 8192 | Spectral signature | 0.631 ± 0.072 | 0.940 ± 0.042 | 0.767 ± 0.116 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.915 ± 0.028 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.936 ± 0.048 | 0.998 ± 0.004 | 0.989 ± 0.021 |
| 0.1 | None | Spectral signature | 0.696 ± 0.045 | 0.960 ± 0.028 | 0.822 ± 0.096 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0120 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.325, 1024 shots: 0.589, 8192 shots: 0.936, None shots: 0.928 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

