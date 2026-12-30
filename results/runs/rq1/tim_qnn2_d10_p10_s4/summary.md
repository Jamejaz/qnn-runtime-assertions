# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9930 | 1.0000 | 1.0000 | 0.258 (0.178–0.282) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.449 | 0.760 | 0.244 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.416 | 0.739 | 0.182 |
| Spectral signature | 128 | 0.235 | 0.542 | 0.084 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.834 | 0.965 | 0.870 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.669 | 0.915 | 0.626 |
| Spectral signature | 1024 | 0.378 | 0.705 | 0.132 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.998 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.681 | 0.978 | 0.874 |
| Spectral signature | 8192 | 0.482 | 0.828 | 0.210 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | exact | 1.000 | 1.000 | 1.000 |
| Spectral signature | exact | 0.547 | 0.879 | 0.104 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.011 | 0.664 ± 0.123 | 0.160 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.010 | 0.677 ± 0.066 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.517 ± 0.196 | 0.160 ± 0.272 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.069 ± 0.010 | 0.842 ± 0.039 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.072 ± 0.009 | 0.870 ± 0.046 | 0.120 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.691 ± 0.085 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.085 ± 0.012 | 0.839 ± 0.021 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.101 ± 0.007 | 0.897 ± 0.026 | 0.200 ± 0.248 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.782 ± 0.069 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.850 ± 0.170 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.124 ± 0.003 | 0.891 ± 0.009 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.843 ± 0.042 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.158 ± 0.030 | 0.676 ± 0.062 | 0.123 ± 0.098 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.139 ± 0.032 | 0.649 ± 0.056 | 0.062 ± 0.099 |
| 0.05 | 128 | Spectral signature | 0.055 ± 0.057 | 0.506 ± 0.076 | 0.046 ± 0.040 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.280 ± 0.008 | 0.862 ± 0.027 | 0.154 ± 0.139 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.289 ± 0.040 | 0.866 ± 0.033 | 0.123 ± 0.149 |
| 0.05 | 1024 | Spectral signature | 0.098 ± 0.091 | 0.688 ± 0.091 | 0.100 ± 0.120 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.946 ± 0.149 | 0.994 ± 0.015 | 0.985 ± 0.043 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.373 ± 0.014 | 0.876 ± 0.009 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.074 ± 0.074 | 0.818 ± 0.027 | 0.054 ± 0.054 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.953 ± 0.081 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.373 ± 0.034 | 0.870 ± 0.009 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.006 ± 0.017 | 0.870 ± 0.011 | 0.008 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.269 ± 0.037 | 0.670 ± 0.053 | 0.146 ± 0.091 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.255 ± 0.049 | 0.666 ± 0.074 | 0.121 ± 0.063 |
| 0.1 | 128 | Spectral signature | 0.149 ± 0.058 | 0.529 ± 0.055 | 0.107 ± 0.061 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.563 ± 0.143 | 0.917 ± 0.062 | 0.529 ± 0.441 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.551 ± 0.095 | 0.906 ± 0.039 | 0.411 ± 0.378 |
| 0.1 | 1024 | Spectral signature | 0.260 ± 0.066 | 0.728 ± 0.043 | 0.118 ± 0.051 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.700 ± 0.165 | 0.944 ± 0.062 | 0.561 ± 0.588 |
| 0.1 | 8192 | Spectral signature | 0.369 ± 0.058 | 0.838 ± 0.028 | 0.096 ± 0.034 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.759 ± 0.280 | 0.949 ± 0.083 | 0.586 ± 0.665 |
| 0.1 | None | Spectral signature | 0.443 ± 0.028 | 0.887 ± 0.011 | 0.007 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0060 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.449, 1024 shots: 0.834, 8192 shots: 0.998, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

