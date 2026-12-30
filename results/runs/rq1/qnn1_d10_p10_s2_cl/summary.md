# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9860 | 0.7853 | 0.9972 | 0.163 (0.080–0.239) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.642 | 0.744 | 0.263 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.678 | 0.783 | 0.286 |
| Spectral signature | 128 | 0.522 | 0.539 | 0.080 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.862 | 0.952 | 0.769 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.844 | 0.941 | 0.736 |
| Spectral signature | 1024 | 0.568 | 0.612 | 0.116 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.905 | 0.976 | 0.893 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.881 | 0.965 | 0.844 |
| Spectral signature | 8192 | 0.577 | 0.635 | 0.144 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.910 | 0.979 | 0.894 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | exact | 0.885 | 0.969 | 0.853 |
| Spectral signature | exact | 0.577 | 0.638 | 0.136 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.047 ± 0.008 | 0.746 ± 0.102 | 0.180 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.031 ± 0.019 | 0.571 ± 0.205 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.568 ± 0.159 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.045 ± 0.009 | 0.753 ± 0.062 | 0.080 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.033 ± 0.009 | 0.629 ± 0.078 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.398 ± 0.097 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.045 ± 0.009 | 0.717 ± 0.058 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.045 ± 0.013 | 0.699 ± 0.091 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.409 ± 0.100 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.052 ± 0.011 | 0.769 ± 0.042 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.046 ± 0.013 | 0.710 ± 0.065 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.384 ± 0.100 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.147 ± 0.029 | 0.672 ± 0.053 | 0.110 ± 0.061 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.151 ± 0.025 | 0.684 ± 0.079 | 0.118 ± 0.091 |
| 0.05 | 128 | Spectral signature | 0.079 ± 0.048 | 0.534 ± 0.040 | 0.063 ± 0.056 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.199 ± 0.038 | 0.754 ± 0.065 | 0.180 ± 0.113 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.165 ± 0.032 | 0.697 ± 0.044 | 0.067 ± 0.072 |
| 0.05 | 1024 | Spectral signature | 0.057 ± 0.036 | 0.495 ± 0.045 | 0.047 ± 0.028 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.278 ± 0.083 | 0.847 ± 0.058 | 0.263 ± 0.242 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.181 ± 0.027 | 0.723 ± 0.029 | 0.145 ± 0.115 |
| 0.05 | 8192 | Spectral signature | 0.044 ± 0.038 | 0.468 ± 0.040 | 0.031 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.303 ± 0.082 | 0.869 ± 0.067 | 0.333 ± 0.248 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.185 ± 0.019 | 0.717 ± 0.046 | 0.098 ± 0.075 |
| 0.05 | None | Spectral signature | 0.035 ± 0.021 | 0.476 ± 0.038 | 0.020 ± 0.017 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.264 ± 0.053 | 0.656 ± 0.073 | 0.152 ± 0.040 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.221 ± 0.116 | 0.607 ± 0.187 | 0.113 ± 0.114 |
| 0.1 | 128 | Spectral signature | 0.153 ± 0.078 | 0.537 ± 0.058 | 0.089 ± 0.074 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.427 ± 0.038 | 0.854 ± 0.044 | 0.391 ± 0.159 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.407 ± 0.107 | 0.832 ± 0.103 | 0.370 ± 0.267 |
| 0.1 | 1024 | Spectral signature | 0.156 ± 0.057 | 0.526 ± 0.060 | 0.078 ± 0.055 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.601 ± 0.070 | 0.935 ± 0.025 | 0.661 ± 0.120 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.546 ± 0.151 | 0.898 ± 0.091 | 0.593 ± 0.179 |
| 0.1 | 8192 | Spectral signature | 0.191 ± 0.057 | 0.553 ± 0.052 | 0.124 ± 0.045 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.626 ± 0.068 | 0.934 ± 0.039 | 0.693 ± 0.097 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.584 ± 0.092 | 0.923 ± 0.035 | 0.643 ± 0.086 |
| 0.1 | None | Spectral signature | 0.204 ± 0.038 | 0.548 ± 0.046 | 0.133 ± 0.053 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.7853, CA drop=+0.0005 -> NOT VALID: fix the reproduction first

