# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9851 | 0.9800 | 0.9981 | 0.9956 | 0.062 (0.005–0.145) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.597 | 0.789 | 0.322 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.603 | 0.799 | 0.325 |
| Spectral signature | 128 | 0.404 | 0.563 | 0.113 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.790 | 0.929 | 0.733 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.785 | 0.926 | 0.715 |
| Spectral signature | 1024 | 0.478 | 0.662 | 0.211 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.843 | 0.963 | 0.813 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.839 | 0.961 | 0.808 |
| Spectral signature | 8192 | 0.523 | 0.708 | 0.265 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.853 | 0.967 | 0.833 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.847 | 0.964 | 0.818 |
| Spectral signature | exact | 0.528 | 0.714 | 0.280 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.008 | 0.698 ± 0.091 | 0.120 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.009 | 0.639 ± 0.107 | 0.020 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.499 ± 0.110 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.058 ± 0.016 | 0.792 ± 0.070 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.038 ± 0.013 | 0.674 ± 0.099 | 0.100 ± 0.152 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.529 ± 0.101 | 0.080 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.052 ± 0.010 | 0.774 ± 0.056 | 0.140 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.024 ± 0.013 | 0.551 ± 0.182 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.588 ± 0.041 | 0.080 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.047 ± 0.008 | 0.751 ± 0.051 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.036 ± 0.008 | 0.674 ± 0.098 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.565 ± 0.060 | 0.080 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.158 ± 0.033 | 0.677 ± 0.074 | 0.153 ± 0.065 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.146 ± 0.017 | 0.658 ± 0.080 | 0.114 ± 0.116 |
| 0.05 | 128 | Spectral signature | 0.079 ± 0.082 | 0.490 ± 0.076 | 0.067 ± 0.097 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.250 ± 0.014 | 0.833 ± 0.020 | 0.216 ± 0.097 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.198 ± 0.037 | 0.760 ± 0.058 | 0.137 ± 0.152 |
| 0.05 | 1024 | Spectral signature | 0.113 ± 0.085 | 0.606 ± 0.051 | 0.110 ± 0.076 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.250 ± 0.028 | 0.845 ± 0.026 | 0.333 ± 0.239 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.229 ± 0.044 | 0.811 ± 0.072 | 0.345 ± 0.237 |
| 0.05 | 8192 | Spectral signature | 0.082 ± 0.035 | 0.594 ± 0.040 | 0.067 ± 0.033 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.264 ± 0.075 | 0.851 ± 0.068 | 0.247 ± 0.192 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.222 ± 0.032 | 0.811 ± 0.076 | 0.361 ± 0.238 |
| 0.05 | None | Spectral signature | 0.079 ± 0.034 | 0.598 ± 0.070 | 0.071 ± 0.037 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.311 ± 0.036 | 0.732 ± 0.047 | 0.194 ± 0.078 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.271 ± 0.051 | 0.690 ± 0.072 | 0.137 ± 0.080 |
| 0.1 | 128 | Spectral signature | 0.150 ± 0.065 | 0.539 ± 0.056 | 0.072 ± 0.073 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.528 ± 0.079 | 0.914 ± 0.035 | 0.576 ± 0.176 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.492 ± 0.067 | 0.900 ± 0.038 | 0.550 ± 0.199 |
| 0.1 | 1024 | Spectral signature | 0.215 ± 0.052 | 0.614 ± 0.055 | 0.137 ± 0.059 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.748 ± 0.028 | 0.964 ± 0.017 | 0.865 ± 0.051 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.738 ± 0.019 | 0.963 ± 0.010 | 0.863 ± 0.061 |
| 0.1 | 8192 | Spectral signature | 0.224 ± 0.029 | 0.641 ± 0.023 | 0.137 ± 0.015 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.771 ± 0.041 | 0.967 ± 0.012 | 0.880 ± 0.036 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.746 ± 0.020 | 0.966 ± 0.007 | 0.872 ± 0.043 |
| 0.1 | None | Spectral signature | 0.204 ± 0.028 | 0.643 ± 0.038 | 0.119 ± 0.047 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9981, CA drop=+0.0051 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.603, 1024 shots: 0.790, 8192 shots: 0.843, None shots: 0.853 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

