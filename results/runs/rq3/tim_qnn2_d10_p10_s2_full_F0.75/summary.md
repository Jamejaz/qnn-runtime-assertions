# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9660 | 1.0000 | 1.0000 | 0.866 (0.860–0.868) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.329 | 0.616 | 0.082 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.327 | 0.631 | 0.102 |
| Spectral signature | 128 | 0.178 | 0.492 | 0.034 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.673 | 0.926 | 0.668 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.647 | 0.906 | 0.604 |
| Spectral signature | 1024 | 0.418 | 0.710 | 0.266 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.991 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.970 | 0.999 | 0.998 |
| Spectral signature | 8192 | 0.654 | 0.913 | 0.744 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.990 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | exact | 0.981 | 1.000 | 1.000 |
| Spectral signature | exact | 0.741 | 0.982 | 0.912 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.045 ± 0.018 | 0.708 ± 0.129 | 0.240 ± 0.272 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.005 | 0.642 ± 0.113 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.439 ± 0.074 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.055 ± 0.003 | 0.808 ± 0.075 | 0.280 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.039 ± 0.015 | 0.679 ± 0.130 | 0.120 ± 0.222 |
| 0.01 | 1024 | Spectral signature | 0.092 ± 0.171 | 0.598 ± 0.147 | 0.200 ± 0.176 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.043 ± 0.010 | 0.685 ± 0.060 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.005 ± 0.009 | 0.437 ± 0.145 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.593 ± 0.149 | 0.120 ± 0.136 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.037 ± 0.013 | 0.629 ± 0.066 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.531 ± 0.152 | 0.240 ± 0.208 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.159 ± 0.036 | 0.646 ± 0.081 | 0.080 ± 0.086 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.117 ± 0.041 | 0.569 ± 0.114 | 0.056 ± 0.044 |
| 0.05 | 128 | Spectral signature | 0.032 ± 0.028 | 0.454 ± 0.060 | 0.008 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.250 ± 0.078 | 0.816 ± 0.103 | 0.344 ± 0.305 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.221 ± 0.044 | 0.794 ± 0.088 | 0.216 ± 0.130 |
| 0.05 | 1024 | Spectral signature | 0.127 ± 0.170 | 0.604 ± 0.157 | 0.144 ± 0.201 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.988 ± 0.022 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.992 ± 0.014 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.337 ± 0.135 | 0.743 ± 0.090 | 0.400 ± 0.199 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.394 ± 0.103 | 0.775 ± 0.084 | 0.488 ± 0.138 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.271 ± 0.061 | 0.656 ± 0.067 | 0.173 ± 0.132 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.209 ± 0.042 | 0.568 ± 0.053 | 0.100 ± 0.098 |
| 0.1 | 128 | Spectral signature | 0.135 ± 0.049 | 0.515 ± 0.043 | 0.050 ± 0.021 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.446 ± 0.097 | 0.882 ± 0.056 | 0.465 ± 0.183 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.378 ± 0.131 | 0.803 ± 0.143 | 0.292 ± 0.248 |
| 0.1 | 1024 | Spectral signature | 0.354 ± 0.169 | 0.708 ± 0.161 | 0.292 ± 0.220 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.986 ± 0.021 | 0.999 ± 0.001 | 0.996 ± 0.011 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.980 ± 0.018 | 0.998 ± 0.004 | 0.985 ± 0.031 |
| 0.1 | 8192 | Spectral signature | 0.665 ± 0.041 | 0.953 ± 0.015 | 0.796 ± 0.065 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.986 ± 0.024 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.962 ± 0.033 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.720 ± 0.041 | 0.979 ± 0.014 | 0.896 ± 0.058 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0280 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.329, 1024 shots: 0.673, 8192 shots: 0.991, None shots: 0.990 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

