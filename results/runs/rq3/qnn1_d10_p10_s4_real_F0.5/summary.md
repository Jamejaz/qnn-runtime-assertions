# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9846 | 0.9978 | 0.9777 | 0.500 (0.450–0.545) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.619 | 0.808 | 0.367 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.600 | 0.787 | 0.346 |
| Spectral signature | 128 | 0.424 | 0.588 | 0.131 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.855 | 0.964 | 0.836 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.814 | 0.949 | 0.774 |
| Spectral signature | 1024 | 0.496 | 0.679 | 0.302 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.918 | 0.986 | 0.938 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.887 | 0.978 | 0.894 |
| Spectral signature | 8192 | 0.505 | 0.702 | 0.371 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.924 | 0.988 | 0.951 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.897 | 0.980 | 0.909 |
| Spectral signature | exact | 0.509 | 0.708 | 0.387 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.035 ± 0.006 | 0.675 ± 0.071 | 0.140 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.010 | 0.612 ± 0.093 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.464 ± 0.138 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.013 | 0.742 ± 0.101 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.023 ± 0.012 | 0.524 ± 0.113 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.378 ± 0.090 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.057 ± 0.015 | 0.817 ± 0.064 | 0.180 ± 0.204 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.025 ± 0.009 | 0.557 ± 0.195 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.440 ± 0.069 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.068 ± 0.020 | 0.813 ± 0.153 | 0.200 ± 0.196 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.035 ± 0.011 | 0.655 ± 0.137 | 0.060 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.420 ± 0.101 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.164 ± 0.038 | 0.698 ± 0.104 | 0.145 ± 0.132 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.113 ± 0.018 | 0.563 ± 0.037 | 0.090 ± 0.063 |
| 0.05 | 128 | Spectral signature | 0.041 ± 0.038 | 0.509 ± 0.090 | 0.027 ± 0.022 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.228 ± 0.032 | 0.810 ± 0.068 | 0.247 ± 0.151 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.136 ± 0.041 | 0.607 ± 0.087 | 0.051 ± 0.037 |
| 0.05 | 1024 | Spectral signature | 0.028 ± 0.038 | 0.431 ± 0.053 | 0.004 ± 0.011 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.282 ± 0.055 | 0.845 ± 0.077 | 0.380 ± 0.092 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.105 ± 0.031 | 0.560 ± 0.104 | 0.035 ± 0.040 |
| 0.05 | 8192 | Spectral signature | 0.025 ± 0.022 | 0.458 ± 0.034 | 0.024 ± 0.020 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.323 ± 0.092 | 0.878 ± 0.057 | 0.478 ± 0.228 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.111 ± 0.046 | 0.556 ± 0.108 | 0.008 ± 0.022 |
| 0.05 | None | Spectral signature | 0.028 ± 0.016 | 0.465 ± 0.038 | 0.012 ± 0.022 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.271 ± 0.066 | 0.664 ± 0.092 | 0.170 ± 0.129 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.199 ± 0.025 | 0.567 ± 0.029 | 0.059 ± 0.045 |
| 0.1 | 128 | Spectral signature | 0.105 ± 0.033 | 0.476 ± 0.070 | 0.050 ± 0.031 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.528 ± 0.102 | 0.913 ± 0.053 | 0.591 ± 0.216 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.220 ± 0.086 | 0.613 ± 0.118 | 0.031 ± 0.041 |
| 0.1 | 1024 | Spectral signature | 0.099 ± 0.049 | 0.466 ± 0.074 | 0.026 ± 0.025 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.852 ± 0.037 | 0.986 ± 0.005 | 0.928 ± 0.024 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.260 ± 0.149 | 0.631 ± 0.203 | 0.067 ± 0.099 |
| 0.1 | 8192 | Spectral signature | 0.090 ± 0.058 | 0.495 ± 0.071 | 0.020 ± 0.019 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.864 ± 0.020 | 0.988 ± 0.005 | 0.944 ± 0.018 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.178 ± 0.018 | 0.522 ± 0.012 | 0.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.077 ± 0.049 | 0.503 ± 0.073 | 0.031 ± 0.026 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9978, CA drop=+0.0012 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.619, 1024 shots: 0.855, 8192 shots: 0.918, None shots: 0.924 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

