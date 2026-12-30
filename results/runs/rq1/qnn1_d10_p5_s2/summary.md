# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 5%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9880 | 0.9959 | 0.9972 | 0.163 (0.080–0.239) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.495 | 0.800 | 0.337 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.500 | 0.807 | 0.353 |
| Spectral signature | 128 | 0.184 | 0.480 | 0.025 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.747 | 0.948 | 0.738 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.739 | 0.941 | 0.714 |
| Spectral signature | 1024 | 0.479 | 0.762 | 0.403 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.827 | 0.972 | 0.869 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.814 | 0.967 | 0.846 |
| Spectral signature | 8192 | 0.525 | 0.806 | 0.470 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.826 | 0.976 | 0.882 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.809 | 0.969 | 0.855 |
| Spectral signature | exact | 0.534 | 0.805 | 0.479 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.011 | 0.697 ± 0.098 | 0.080 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.007 | 0.682 ± 0.066 | 0.160 ± 0.188 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.467 ± 0.079 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.059 ± 0.013 | 0.829 ± 0.098 | 0.200 ± 0.176 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.047 ± 0.024 | 0.729 ± 0.158 | 0.100 ± 0.124 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.535 ± 0.093 | 0.080 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.081 ± 0.016 | 0.888 ± 0.094 | 0.300 ± 0.124 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.061 ± 0.007 | 0.855 ± 0.037 | 0.180 ± 0.184 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.535 ± 0.105 | 0.060 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.086 ± 0.019 | 0.918 ± 0.033 | 0.380 ± 0.239 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.056 ± 0.004 | 0.842 ± 0.036 | 0.120 ± 0.204 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.542 ± 0.072 | 0.060 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.169 ± 0.040 | 0.702 ± 0.073 | 0.161 ± 0.121 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.179 ± 0.041 | 0.726 ± 0.074 | 0.208 ± 0.160 |
| 0.05 | 128 | Spectral signature | 0.063 ± 0.039 | 0.503 ± 0.078 | 0.043 ± 0.044 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.303 ± 0.031 | 0.884 ± 0.029 | 0.522 ± 0.037 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.319 ± 0.032 | 0.891 ± 0.026 | 0.502 ± 0.082 |
| 0.05 | 1024 | Spectral signature | 0.054 ± 0.033 | 0.537 ± 0.041 | 0.043 ± 0.044 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.400 ± 0.076 | 0.925 ± 0.027 | 0.631 ± 0.158 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.403 ± 0.070 | 0.927 ± 0.025 | 0.631 ± 0.172 |
| 0.05 | 8192 | Spectral signature | 0.107 ± 0.059 | 0.586 ± 0.076 | 0.078 ± 0.024 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.429 ± 0.067 | 0.935 ± 0.018 | 0.663 ± 0.104 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.403 ± 0.079 | 0.927 ± 0.024 | 0.624 ± 0.157 |
| 0.05 | None | Spectral signature | 0.091 ± 0.042 | 0.585 ± 0.064 | 0.090 ± 0.037 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.331 ± 0.057 | 0.768 ± 0.067 | 0.243 ± 0.161 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.341 ± 0.058 | 0.780 ± 0.067 | 0.274 ± 0.151 |
| 0.1 | 128 | Spectral signature | 0.133 ± 0.028 | 0.518 ± 0.047 | 0.050 ± 0.026 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.592 ± 0.044 | 0.929 ± 0.012 | 0.713 ± 0.066 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.598 ± 0.040 | 0.930 ± 0.010 | 0.700 ± 0.061 |
| 0.1 | 1024 | Spectral signature | 0.342 ± 0.090 | 0.702 ± 0.081 | 0.265 ± 0.126 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.706 ± 0.022 | 0.958 ± 0.009 | 0.793 ± 0.054 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.696 ± 0.027 | 0.955 ± 0.006 | 0.769 ± 0.020 |
| 0.1 | 8192 | Spectral signature | 0.452 ± 0.034 | 0.788 ± 0.036 | 0.431 ± 0.084 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.721 ± 0.029 | 0.963 ± 0.011 | 0.813 ± 0.039 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.714 ± 0.038 | 0.958 ± 0.009 | 0.783 ± 0.028 |
| 0.1 | None | Spectral signature | 0.456 ± 0.028 | 0.793 ± 0.037 | 0.459 ± 0.046 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9959, CA drop=-0.0014 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.500, 1024 shots: 0.747, 8192 shots: 0.827, None shots: 0.826 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

