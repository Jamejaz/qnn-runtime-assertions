# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9829 | 0.9987 | 0.9991 | 0.116 (0.019–0.211) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.620 | 0.811 | 0.343 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.624 | 0.814 | 0.358 |
| Spectral signature | 128 | 0.441 | 0.615 | 0.170 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.845 | 0.955 | 0.814 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.819 | 0.939 | 0.765 |
| Spectral signature | 1024 | 0.556 | 0.747 | 0.376 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.892 | 0.974 | 0.902 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.858 | 0.963 | 0.844 |
| Spectral signature | 8192 | 0.567 | 0.773 | 0.493 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.893 | 0.977 | 0.922 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.859 | 0.965 | 0.856 |
| Spectral signature | exact | 0.575 | 0.781 | 0.517 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.034 ± 0.008 | 0.677 ± 0.124 | 0.140 ± 0.167 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.040 ± 0.011 | 0.690 ± 0.091 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.518 ± 0.132 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.053 ± 0.010 | 0.769 ± 0.088 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.035 ± 0.003 | 0.709 ± 0.076 | 0.120 ± 0.162 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.482 ± 0.038 | 0.080 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.058 ± 0.015 | 0.786 ± 0.069 | 0.060 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.046 ± 0.014 | 0.733 ± 0.127 | 0.060 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.444 ± 0.054 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.055 ± 0.014 | 0.776 ± 0.051 | 0.060 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.045 ± 0.011 | 0.728 ± 0.067 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.440 ± 0.014 | 0.080 ± 0.104 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.167 ± 0.035 | 0.703 ± 0.116 | 0.165 ± 0.098 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.164 ± 0.055 | 0.689 ± 0.146 | 0.161 ± 0.116 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.030 | 0.495 ± 0.059 | 0.031 ± 0.028 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.282 ± 0.032 | 0.880 ± 0.029 | 0.369 ± 0.149 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.247 ± 0.068 | 0.849 ± 0.060 | 0.298 ± 0.206 |
| 0.05 | 1024 | Spectral signature | 0.050 ± 0.045 | 0.451 ± 0.066 | 0.047 ± 0.041 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.271 ± 0.038 | 0.844 ± 0.028 | 0.192 ± 0.087 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.233 ± 0.009 | 0.820 ± 0.016 | 0.098 ± 0.093 |
| 0.05 | 8192 | Spectral signature | 0.060 ± 0.058 | 0.450 ± 0.040 | 0.063 ± 0.070 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.351 ± 0.230 | 0.872 ± 0.096 | 0.353 ± 0.472 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.504 ± 0.318 | 0.910 ± 0.111 | 0.600 ± 0.547 |
| 0.05 | None | Spectral signature | 0.057 ± 0.056 | 0.455 ± 0.050 | 0.063 ± 0.061 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.336 ± 0.049 | 0.767 ± 0.065 | 0.209 ± 0.095 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.339 ± 0.039 | 0.779 ± 0.042 | 0.231 ± 0.078 |
| 0.1 | 128 | Spectral signature | 0.111 ± 0.027 | 0.488 ± 0.048 | 0.052 ± 0.037 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.652 ± 0.018 | 0.934 ± 0.019 | 0.765 ± 0.024 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.681 ± 0.044 | 0.943 ± 0.019 | 0.778 ± 0.045 |
| 0.1 | 1024 | Spectral signature | 0.151 ± 0.056 | 0.549 ± 0.055 | 0.093 ± 0.062 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.818 ± 0.023 | 0.975 ± 0.012 | 0.894 ± 0.039 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.797 ± 0.046 | 0.968 ± 0.019 | 0.881 ± 0.045 |
| 0.1 | 8192 | Spectral signature | 0.160 ± 0.047 | 0.566 ± 0.078 | 0.111 ± 0.045 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.818 ± 0.057 | 0.974 ± 0.018 | 0.900 ± 0.043 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.813 ± 0.035 | 0.969 ± 0.015 | 0.896 ± 0.035 |
| 0.1 | None | Spectral signature | 0.151 ± 0.038 | 0.568 ± 0.050 | 0.122 ± 0.040 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0043 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.624, 1024 shots: 0.845, 8192 shots: 0.892, None shots: 0.893 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

