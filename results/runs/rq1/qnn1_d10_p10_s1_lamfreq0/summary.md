# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9848 | 0.9991 | 0.9969 | 0.059 (0.005–0.116) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.541 | 0.741 | 0.232 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.551 | 0.734 | 0.199 |
| Spectral signature | 128 | 0.393 | 0.551 | 0.090 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.775 | 0.929 | 0.703 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.746 | 0.915 | 0.636 |
| Spectral signature | 1024 | 0.510 | 0.674 | 0.164 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.862 | 0.965 | 0.849 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.831 | 0.962 | 0.839 |
| Spectral signature | 8192 | 0.558 | 0.729 | 0.206 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.868 | 0.969 | 0.860 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.842 | 0.967 | 0.862 |
| Spectral signature | exact | 0.564 | 0.734 | 0.210 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.006 | 0.717 ± 0.056 | 0.140 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.011 | 0.603 ± 0.154 | 0.080 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.503 ± 0.077 | 0.120 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.040 ± 0.004 | 0.680 ± 0.069 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.037 ± 0.006 | 0.674 ± 0.125 | 0.080 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.032 ± 0.054 | 0.607 ± 0.147 | 0.160 ± 0.142 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.054 ± 0.013 | 0.768 ± 0.091 | 0.100 ± 0.088 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.039 ± 0.008 | 0.733 ± 0.130 | 0.200 ± 0.124 |
| 0.01 | 8192 | Spectral signature | 0.080 ± 0.070 | 0.602 ± 0.183 | 0.160 ± 0.142 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.057 ± 0.010 | 0.799 ± 0.063 | 0.200 ± 0.196 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.046 ± 0.009 | 0.747 ± 0.089 | 0.120 ± 0.204 |
| 0.01 | None | Spectral signature | 0.096 ± 0.083 | 0.601 ± 0.196 | 0.180 ± 0.162 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.150 ± 0.022 | 0.658 ± 0.062 | 0.129 ± 0.070 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.146 ± 0.027 | 0.653 ± 0.060 | 0.141 ± 0.047 |
| 0.05 | 128 | Spectral signature | 0.082 ± 0.042 | 0.548 ± 0.046 | 0.094 ± 0.063 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.209 ± 0.043 | 0.783 ± 0.082 | 0.255 ± 0.168 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.182 ± 0.034 | 0.780 ± 0.026 | 0.200 ± 0.101 |
| 0.05 | 1024 | Spectral signature | 0.189 ± 0.044 | 0.641 ± 0.086 | 0.188 ± 0.037 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.251 ± 0.057 | 0.808 ± 0.064 | 0.106 ± 0.116 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.107 ± 0.048 | 0.628 ± 0.127 | 0.059 ± 0.138 |
| 0.05 | 8192 | Spectral signature | 0.205 ± 0.048 | 0.680 ± 0.071 | 0.231 ± 0.068 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.256 ± 0.032 | 0.820 ± 0.038 | 0.078 ± 0.057 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.127 ± 0.069 | 0.676 ± 0.188 | 0.137 ± 0.248 |
| 0.05 | None | Spectral signature | 0.220 ± 0.050 | 0.686 ± 0.079 | 0.239 ± 0.061 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.252 ± 0.047 | 0.652 ± 0.087 | 0.131 ± 0.055 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.266 ± 0.040 | 0.695 ± 0.055 | 0.150 ± 0.036 |
| 0.1 | 128 | Spectral signature | 0.151 ± 0.019 | 0.535 ± 0.035 | 0.085 ± 0.041 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.345 ± 0.056 | 0.797 ± 0.040 | 0.233 ± 0.103 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.286 ± 0.145 | 0.719 ± 0.273 | 0.224 ± 0.161 |
| 0.1 | 1024 | Spectral signature | 0.295 ± 0.054 | 0.713 ± 0.036 | 0.254 ± 0.070 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.477 ± 0.046 | 0.863 ± 0.036 | 0.289 ± 0.112 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.297 ± 0.076 | 0.790 ± 0.165 | 0.302 ± 0.245 |
| 0.1 | 8192 | Spectral signature | 0.382 ± 0.051 | 0.751 ± 0.049 | 0.335 ± 0.073 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.446 ± 0.054 | 0.849 ± 0.039 | 0.243 ± 0.113 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.323 ± 0.005 | 0.875 ± 0.019 | 0.420 ± 0.149 |
| 0.1 | None | Spectral signature | 0.390 ± 0.059 | 0.761 ± 0.044 | 0.354 ± 0.054 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=-0.0014 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.551, 1024 shots: 0.775, 8192 shots: 0.862, None shots: 0.868 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

