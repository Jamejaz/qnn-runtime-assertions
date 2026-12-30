# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9822 | 0.9965 | 0.9015 | 0.752 (0.693–0.790) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.564 | 0.754 | 0.223 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.488 | 0.651 | 0.116 |
| Spectral signature | 128 | 0.411 | 0.575 | 0.110 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.724 | 0.900 | 0.539 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.465 | 0.621 | 0.052 |
| Spectral signature | 1024 | 0.502 | 0.681 | 0.203 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.784 | 0.935 | 0.683 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.650 | 0.802 | 0.497 |
| Spectral signature | 8192 | 0.534 | 0.721 | 0.271 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.803 | 0.946 | 0.749 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | exact | 0.656 | 0.808 | 0.507 |
| Spectral signature | exact | 0.540 | 0.728 | 0.283 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.037 ± 0.009 | 0.695 ± 0.099 | 0.160 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.009 | 0.605 ± 0.136 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.553 ± 0.101 | 0.120 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.011 | 0.774 ± 0.050 | 0.180 ± 0.184 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.035 ± 0.007 | 0.676 ± 0.136 | 0.120 ± 0.162 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.638 ± 0.140 | 0.080 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.054 ± 0.008 | 0.805 ± 0.082 | 0.260 ± 0.188 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.042 ± 0.011 | 0.704 ± 0.107 | 0.140 ± 0.142 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.599 ± 0.094 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.058 ± 0.006 | 0.821 ± 0.033 | 0.140 ± 0.142 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.048 ± 0.012 | 0.760 ± 0.052 | 0.160 ± 0.111 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.624 ± 0.070 | 0.100 ± 0.124 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.157 ± 0.031 | 0.687 ± 0.056 | 0.114 ± 0.099 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.146 ± 0.039 | 0.650 ± 0.092 | 0.094 ± 0.074 |
| 0.05 | 128 | Spectral signature | 0.107 ± 0.042 | 0.587 ± 0.021 | 0.090 ± 0.050 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.216 ± 0.038 | 0.828 ± 0.052 | 0.243 ± 0.118 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.161 ± 0.031 | 0.722 ± 0.059 | 0.145 ± 0.082 |
| 0.05 | 1024 | Spectral signature | 0.167 ± 0.055 | 0.657 ± 0.068 | 0.173 ± 0.040 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.237 ± 0.017 | 0.842 ± 0.025 | 0.247 ± 0.130 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.153 ± 0.025 | 0.667 ± 0.057 | 0.063 ± 0.053 |
| 0.05 | 8192 | Spectral signature | 0.189 ± 0.071 | 0.665 ± 0.056 | 0.180 ± 0.116 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.240 ± 0.011 | 0.838 ± 0.010 | 0.227 ± 0.053 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.170 ± 0.018 | 0.704 ± 0.044 | 0.082 ± 0.072 |
| 0.05 | None | Spectral signature | 0.217 ± 0.058 | 0.662 ± 0.048 | 0.200 ± 0.068 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.259 ± 0.028 | 0.656 ± 0.042 | 0.122 ± 0.063 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.233 ± 0.043 | 0.607 ± 0.067 | 0.081 ± 0.029 |
| 0.1 | 128 | Spectral signature | 0.153 ± 0.058 | 0.562 ± 0.016 | 0.072 ± 0.036 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.400 ± 0.069 | 0.853 ± 0.057 | 0.389 ± 0.168 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.271 ± 0.030 | 0.684 ± 0.038 | 0.091 ± 0.041 |
| 0.1 | 1024 | Spectral signature | 0.350 ± 0.048 | 0.736 ± 0.044 | 0.257 ± 0.085 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.396 ± 0.041 | 0.831 ± 0.045 | 0.235 ± 0.115 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.257 ± 0.034 | 0.663 ± 0.045 | 0.054 ± 0.054 |
| 0.1 | 8192 | Spectral signature | 0.376 ± 0.063 | 0.748 ± 0.059 | 0.322 ± 0.074 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.416 ± 0.035 | 0.851 ± 0.043 | 0.313 ± 0.155 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.265 ± 0.023 | 0.671 ± 0.039 | 0.089 ± 0.050 |
| 0.1 | None | Spectral signature | 0.410 ± 0.051 | 0.767 ± 0.039 | 0.343 ± 0.054 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9965, CA drop=+0.0036 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.564, 1024 shots: 0.724, 8192 shots: 0.784, None shots: 0.803 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

