# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9829 | 0.9962 | 0.9843 | 0.499 (0.451–0.552) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.570 | 0.759 | 0.215 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 128 | 0.189 | 0.377 | 0.016 |
| Spectral signature | 128 | 0.396 | 0.549 | 0.082 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.754 | 0.917 | 0.613 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.647 | 0.852 | 0.421 |
| Spectral signature | 1024 | 0.431 | 0.588 | 0.103 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.810 | 0.946 | 0.748 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.668 | 0.885 | 0.529 |
| Spectral signature | 8192 | 0.444 | 0.604 | 0.117 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | exact | 0.830 | 0.955 | 0.785 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.682 | 0.895 | 0.554 |
| Spectral signature | exact | 0.444 | 0.605 | 0.129 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.048 ± 0.007 | 0.764 ± 0.051 | 0.200 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.040 ± 0.010 | 0.717 ± 0.073 | 0.120 ± 0.162 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.454 ± 0.111 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.054 ± 0.012 | 0.790 ± 0.087 | 0.220 ± 0.204 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.054 ± 0.011 | 0.797 ± 0.056 | 0.200 ± 0.152 |
| 0.01 | 1024 | Spectral signature | 0.064 ± 0.130 | 0.531 ± 0.155 | 0.140 ± 0.188 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.057 ± 0.003 | 0.787 ± 0.067 | 0.160 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.054 ± 0.015 | 0.772 ± 0.047 | 0.120 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.048 ± 0.089 | 0.514 ± 0.147 | 0.120 ± 0.204 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.054 ± 0.008 | 0.760 ± 0.069 | 0.160 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.053 ± 0.010 | 0.776 ± 0.033 | 0.100 ± 0.000 |
| 0.01 | None | Spectral signature | 0.048 ± 0.089 | 0.501 ± 0.146 | 0.120 ± 0.162 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.156 ± 0.005 | 0.729 ± 0.053 | 0.173 ± 0.092 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.059 | 0.659 ± 0.189 | 0.129 ± 0.078 |
| 0.05 | 128 | Spectral signature | 0.110 ± 0.048 | 0.589 ± 0.066 | 0.098 ± 0.071 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.208 ± 0.040 | 0.791 ± 0.059 | 0.192 ± 0.132 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.216 ± 0.043 | 0.789 ± 0.066 | 0.180 ± 0.141 |
| 0.05 | 1024 | Spectral signature | 0.139 ± 0.067 | 0.646 ± 0.080 | 0.153 ± 0.080 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.245 ± 0.051 | 0.813 ± 0.088 | 0.227 ± 0.116 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.216 ± 0.020 | 0.797 ± 0.036 | 0.094 ± 0.058 |
| 0.05 | 8192 | Spectral signature | 0.167 ± 0.060 | 0.669 ± 0.048 | 0.169 ± 0.070 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.248 ± 0.060 | 0.820 ± 0.065 | 0.153 ± 0.090 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.220 ± 0.026 | 0.792 ± 0.047 | 0.086 ± 0.097 |
| 0.05 | None | Spectral signature | 0.192 ± 0.064 | 0.673 ± 0.063 | 0.188 ± 0.056 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.295 ± 0.034 | 0.751 ± 0.034 | 0.207 ± 0.066 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.224 ± 0.144 | 0.601 ± 0.251 | 0.106 ± 0.108 |
| 0.1 | 128 | Spectral signature | 0.218 ± 0.036 | 0.597 ± 0.011 | 0.130 ± 0.037 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.399 ± 0.064 | 0.830 ± 0.057 | 0.307 ± 0.164 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.394 ± 0.037 | 0.836 ± 0.032 | 0.274 ± 0.079 |
| 0.1 | 1024 | Spectral signature | 0.233 ± 0.035 | 0.627 ± 0.038 | 0.150 ± 0.044 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.540 ± 0.037 | 0.918 ± 0.010 | 0.569 ± 0.089 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.421 ± 0.038 | 0.854 ± 0.030 | 0.274 ± 0.130 |
| 0.1 | 8192 | Spectral signature | 0.261 ± 0.036 | 0.640 ± 0.030 | 0.183 ± 0.059 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.555 ± 0.019 | 0.918 ± 0.008 | 0.552 ± 0.084 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.410 ± 0.045 | 0.853 ± 0.037 | 0.298 ± 0.106 |
| 0.1 | None | Spectral signature | 0.258 ± 0.038 | 0.644 ± 0.042 | 0.196 ± 0.083 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9962, CA drop=+0.0036 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.570, 1024 shots: 0.754, 8192 shots: 0.810, None shots: 0.830 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

