# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 1%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9882 | 0.9852 | 0.9972 | 0.163 (0.080–0.239) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.151 | 0.727 | 0.165 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.131 | 0.684 | 0.097 |
| Spectral signature | 128 | 0.023 | 0.476 | 0.028 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.211 | 0.843 | 0.270 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.217 | 0.852 | 0.238 |
| Spectral signature | 1024 | 0.016 | 0.420 | 0.012 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.255 | 0.894 | 0.278 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.237 | 0.878 | 0.266 |
| Spectral signature | 8192 | 0.023 | 0.370 | 0.028 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | exact | 0.262 | 0.909 | 0.387 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.238 | 0.874 | 0.246 |
| Spectral signature | exact | 0.035 | 0.366 | 0.036 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.006 | 0.771 ± 0.027 | 0.140 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.017 | 0.686 ± 0.148 | 0.140 ± 0.142 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.490 ± 0.114 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.062 ± 0.017 | 0.847 ± 0.046 | 0.280 ± 0.204 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.065 ± 0.017 | 0.835 ± 0.050 | 0.300 ± 0.152 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.547 ± 0.062 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.073 ± 0.017 | 0.889 ± 0.055 | 0.400 ± 0.248 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.075 ± 0.010 | 0.892 ± 0.044 | 0.420 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.521 ± 0.093 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.079 ± 0.006 | 0.889 ± 0.034 | 0.300 ± 0.124 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.078 ± 0.008 | 0.896 ± 0.038 | 0.500 ± 0.124 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.525 ± 0.087 | 0.100 ± 0.124 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.168 ± 0.017 | 0.756 ± 0.042 | 0.184 ± 0.084 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.173 ± 0.063 | 0.738 ± 0.178 | 0.188 ± 0.115 |
| 0.05 | 128 | Spectral signature | 0.079 ± 0.054 | 0.537 ± 0.072 | 0.063 ± 0.063 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.311 ± 0.014 | 0.918 ± 0.014 | 0.612 ± 0.101 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.307 ± 0.029 | 0.912 ± 0.023 | 0.537 ± 0.192 |
| 0.05 | 1024 | Spectral signature | 0.072 ± 0.043 | 0.512 ± 0.082 | 0.055 ± 0.053 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.355 ± 0.027 | 0.945 ± 0.020 | 0.635 ± 0.174 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.337 ± 0.012 | 0.941 ± 0.016 | 0.655 ± 0.094 |
| 0.05 | 8192 | Spectral signature | 0.094 ± 0.054 | 0.569 ± 0.073 | 0.086 ± 0.050 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.343 ± 0.006 | 0.942 ± 0.014 | 0.620 ± 0.142 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.346 ± 0.015 | 0.942 ± 0.011 | 0.694 ± 0.044 |
| 0.05 | None | Spectral signature | 0.079 ± 0.046 | 0.575 ± 0.062 | 0.086 ± 0.047 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.326 ± 0.060 | 0.742 ± 0.080 | 0.228 ± 0.072 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.303 ± 0.124 | 0.739 ± 0.165 | 0.194 ± 0.147 |
| 0.1 | 128 | Spectral signature | 0.199 ± 0.117 | 0.590 ± 0.118 | 0.128 ± 0.101 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.532 ± 0.034 | 0.929 ± 0.014 | 0.602 ± 0.109 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.508 ± 0.034 | 0.920 ± 0.012 | 0.574 ± 0.074 |
| 0.1 | 1024 | Spectral signature | 0.433 ± 0.118 | 0.806 ± 0.076 | 0.391 ± 0.174 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.651 ± 0.033 | 0.972 ± 0.006 | 0.824 ± 0.049 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.565 ± 0.025 | 0.944 ± 0.014 | 0.680 ± 0.051 |
| 0.1 | 8192 | Spectral signature | 0.516 ± 0.063 | 0.871 ± 0.041 | 0.517 ± 0.104 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.642 ± 0.020 | 0.970 ± 0.005 | 0.833 ± 0.053 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.585 ± 0.014 | 0.951 ± 0.004 | 0.706 ± 0.022 |
| 0.1 | None | Spectral signature | 0.527 ± 0.035 | 0.884 ± 0.031 | 0.559 ± 0.075 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9852, CA drop=-0.0017 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.151, 1024 shots: 0.217, 8192 shots: 0.255, None shots: 0.262 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

