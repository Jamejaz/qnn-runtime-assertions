# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 1%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9846 | 0.9783 | 0.9978 | 0.098 (0.049–0.152) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 128 | 0.183 | 0.816 | 0.270 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 128 | 0.176 | 0.816 | 0.282 |
| Spectral signature | 128 | 0.232 | 0.700 | 0.290 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.180 | 0.809 | 0.121 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.153 | 0.863 | 0.302 |
| Spectral signature | 1024 | 0.419 | 0.880 | 0.556 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.153 | 0.799 | 0.133 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.156 | 0.849 | 0.169 |
| Spectral signature | 8192 | 0.474 | 0.900 | 0.641 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.150 | 0.775 | 0.129 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.156 | 0.842 | 0.141 |
| Spectral signature | exact | 0.513 | 0.911 | 0.665 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.008 | 0.704 ± 0.084 | 0.160 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.010 | 0.711 ± 0.088 | 0.100 ± 0.124 |
| 0.01 | 128 | Spectral signature | 0.064 ± 0.130 | 0.588 ± 0.065 | 0.140 ± 0.188 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.008 | 0.812 ± 0.088 | 0.220 ± 0.239 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.042 ± 0.007 | 0.795 ± 0.084 | 0.120 ± 0.104 |
| 0.01 | 1024 | Spectral signature | 0.208 ± 0.151 | 0.831 ± 0.108 | 0.480 ± 0.283 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.045 ± 0.003 | 0.791 ± 0.047 | 0.060 ± 0.111 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.044 ± 0.003 | 0.804 ± 0.030 | 0.080 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.368 ± 0.229 | 0.854 ± 0.102 | 0.560 ± 0.226 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.050 ± 0.008 | 0.815 ± 0.034 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.044 ± 0.002 | 0.801 ± 0.033 | 0.080 ± 0.104 |
| 0.01 | None | Spectral signature | 0.416 ± 0.178 | 0.855 ± 0.125 | 0.580 ± 0.283 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.220 ± 0.057 | 0.806 ± 0.091 | 0.247 ± 0.122 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.201 ± 0.093 | 0.740 ± 0.184 | 0.208 ± 0.174 |
| 0.05 | 128 | Spectral signature | 0.268 ± 0.068 | 0.719 ± 0.073 | 0.306 ± 0.107 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.207 ± 0.068 | 0.824 ± 0.073 | 0.267 ± 0.310 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.229 ± 0.059 | 0.875 ± 0.038 | 0.345 ± 0.277 |
| 0.05 | 1024 | Spectral signature | 0.491 ± 0.051 | 0.880 ± 0.016 | 0.631 ± 0.085 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.223 ± 0.042 | 0.837 ± 0.029 | 0.153 ± 0.099 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.210 ± 0.008 | 0.864 ± 0.009 | 0.208 ± 0.103 |
| 0.05 | 8192 | Spectral signature | 0.542 ± 0.058 | 0.923 ± 0.018 | 0.690 ± 0.083 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.210 ± 0.022 | 0.811 ± 0.025 | 0.086 ± 0.095 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.212 ± 0.004 | 0.864 ± 0.017 | 0.176 ± 0.096 |
| 0.05 | None | Spectral signature | 0.570 ± 0.042 | 0.933 ± 0.025 | 0.725 ± 0.062 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.381 ± 0.053 | 0.822 ± 0.035 | 0.319 ± 0.059 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.393 ± 0.050 | 0.828 ± 0.030 | 0.344 ± 0.110 |
| 0.1 | 128 | Spectral signature | 0.338 ± 0.055 | 0.719 ± 0.056 | 0.261 ± 0.071 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.600 ± 0.204 | 0.930 ± 0.075 | 0.661 ± 0.352 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.615 ± 0.215 | 0.945 ± 0.045 | 0.698 ± 0.298 |
| 0.1 | 1024 | Spectral signature | 0.538 ± 0.021 | 0.888 ± 0.017 | 0.602 ± 0.038 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.738 ± 0.265 | 0.948 ± 0.082 | 0.770 ± 0.370 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.861 ± 0.022 | 0.984 ± 0.010 | 0.906 ± 0.050 |
| 0.1 | 8192 | Spectral signature | 0.612 ± 0.030 | 0.930 ± 0.013 | 0.711 ± 0.058 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.772 ± 0.284 | 0.950 ± 0.096 | 0.776 ± 0.406 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.870 ± 0.016 | 0.988 ± 0.007 | 0.924 ± 0.051 |
| 0.1 | None | Spectral signature | 0.615 ± 0.034 | 0.936 ± 0.006 | 0.731 ± 0.034 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9783, CA drop=-0.0005 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.183, 1024 shots: 0.180, 8192 shots: 0.156, None shots: 0.156 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

