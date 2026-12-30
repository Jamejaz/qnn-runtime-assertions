# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9808 | 0.9959 | 0.9411 | 0.501 (0.447–0.563) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.548 | 0.748 | 0.241 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.426 | 0.622 | 0.107 |
| Spectral signature | 128 | 0.378 | 0.529 | 0.069 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.752 | 0.917 | 0.647 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.695 | 0.878 | 0.554 |
| Spectral signature | 1024 | 0.495 | 0.672 | 0.272 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.823 | 0.956 | 0.805 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.763 | 0.928 | 0.699 |
| Spectral signature | 8192 | 0.502 | 0.694 | 0.316 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.840 | 0.956 | 0.802 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.786 | 0.938 | 0.688 |
| Spectral signature | exact | 0.508 | 0.701 | 0.331 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.010 | 0.670 ± 0.104 | 0.200 ± 0.176 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.004 | 0.596 ± 0.122 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.490 ± 0.045 | 0.080 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.044 ± 0.007 | 0.741 ± 0.085 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.041 ± 0.020 | 0.716 ± 0.117 | 0.060 ± 0.167 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.539 ± 0.105 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.039 ± 0.009 | 0.666 ± 0.094 | 0.080 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.032 ± 0.014 | 0.631 ± 0.147 | 0.080 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.517 ± 0.125 | 0.080 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.038 ± 0.008 | 0.673 ± 0.072 | 0.200 ± 0.124 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.020 ± 0.006 | 0.525 ± 0.050 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.532 ± 0.109 | 0.100 ± 0.088 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.162 ± 0.020 | 0.698 ± 0.040 | 0.145 ± 0.078 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.135 ± 0.032 | 0.631 ± 0.068 | 0.071 ± 0.047 |
| 0.05 | 128 | Spectral signature | 0.060 ± 0.035 | 0.481 ± 0.046 | 0.035 ± 0.032 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.203 ± 0.031 | 0.773 ± 0.057 | 0.212 ± 0.184 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.209 ± 0.027 | 0.776 ± 0.036 | 0.212 ± 0.165 |
| 0.05 | 1024 | Spectral signature | 0.044 ± 0.035 | 0.492 ± 0.049 | 0.039 ± 0.038 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.240 ± 0.050 | 0.825 ± 0.077 | 0.282 ± 0.208 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.271 ± 0.041 | 0.852 ± 0.032 | 0.404 ± 0.197 |
| 0.05 | 8192 | Spectral signature | 0.038 ± 0.041 | 0.500 ± 0.042 | 0.031 ± 0.044 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.259 ± 0.017 | 0.856 ± 0.037 | 0.314 ± 0.105 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.272 ± 0.041 | 0.844 ± 0.038 | 0.404 ± 0.219 |
| 0.05 | None | Spectral signature | 0.038 ± 0.036 | 0.502 ± 0.055 | 0.043 ± 0.050 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.260 ± 0.057 | 0.660 ± 0.082 | 0.124 ± 0.087 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.276 ± 0.062 | 0.692 ± 0.080 | 0.159 ± 0.066 |
| 0.1 | 128 | Spectral signature | 0.101 ± 0.050 | 0.493 ± 0.044 | 0.052 ± 0.034 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.459 ± 0.114 | 0.871 ± 0.062 | 0.533 ± 0.160 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.464 ± 0.078 | 0.875 ± 0.059 | 0.517 ± 0.182 |
| 0.1 | 1024 | Spectral signature | 0.095 ± 0.028 | 0.458 ± 0.020 | 0.030 ± 0.026 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.598 ± 0.146 | 0.927 ± 0.053 | 0.698 ± 0.182 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.574 ± 0.096 | 0.932 ± 0.033 | 0.698 ± 0.154 |
| 0.1 | 8192 | Spectral signature | 0.089 ± 0.028 | 0.462 ± 0.020 | 0.037 ± 0.022 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.648 ± 0.176 | 0.936 ± 0.059 | 0.741 ± 0.193 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.635 ± 0.105 | 0.942 ± 0.026 | 0.743 ± 0.116 |
| 0.1 | None | Spectral signature | 0.084 ± 0.019 | 0.461 ± 0.016 | 0.028 ± 0.022 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9959, CA drop=+0.0058 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.548, 1024 shots: 0.752, 8192 shots: 0.823, None shots: 0.840 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

