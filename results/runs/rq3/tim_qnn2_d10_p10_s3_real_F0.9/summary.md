# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9990 | 1.0000 | 1.0000 | 0.902 (0.896–0.910) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 128 | 0.302 | 0.576 | 0.058 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.307 | 0.589 | 0.060 |
| Spectral signature | 128 | 0.210 | 0.512 | 0.044 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 1024 | 0.487 | 0.793 | 0.374 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.478 | 0.777 | 0.378 |
| Spectral signature | 1024 | 0.392 | 0.693 | 0.224 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.842 | 0.946 | 0.832 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.834 | 0.954 | 0.844 |
| Spectral signature | 8192 | 0.525 | 0.792 | 0.560 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.874 | 0.991 | 0.990 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.871 | 0.995 | 0.990 |
| Spectral signature | exact | 0.536 | 0.780 | 0.606 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.019 | 0.679 ± 0.149 | 0.120 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.011 | 0.692 ± 0.119 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.515 ± 0.191 | 0.080 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.039 ± 0.015 | 0.705 ± 0.178 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.013 | 0.654 ± 0.161 | 0.080 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.370 ± 0.236 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.035 ± 0.014 | 0.674 ± 0.225 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.006 ± 0.012 | 0.429 ± 0.119 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.381 ± 0.055 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.928 ± 0.137 | 0.999 ± 0.002 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.261 ± 0.048 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.381 ± 0.089 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.135 ± 0.023 | 0.626 ± 0.052 | 0.077 ± 0.058 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.136 ± 0.029 | 0.573 ± 0.100 | 0.069 ± 0.085 |
| 0.05 | 128 | Spectral signature | 0.068 ± 0.057 | 0.534 ± 0.071 | 0.069 ± 0.071 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.147 ± 0.017 | 0.685 ± 0.054 | 0.115 ± 0.089 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.156 ± 0.031 | 0.667 ± 0.048 | 0.123 ± 0.040 |
| 0.05 | 1024 | Spectral signature | 0.092 ± 0.071 | 0.575 ± 0.078 | 0.100 ± 0.064 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.172 ± 0.068 | 0.703 ± 0.102 | 0.023 ± 0.043 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.021 ± 0.024 | 0.398 ± 0.120 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.068 ± 0.083 | 0.499 ± 0.158 | 0.054 ± 0.064 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.904 ± 0.092 | 0.994 ± 0.015 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.305 ± 0.025 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.006 ± 0.017 | 0.455 ± 0.126 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.226 ± 0.013 | 0.610 ± 0.026 | 0.116 ± 0.044 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.220 ± 0.024 | 0.599 ± 0.048 | 0.102 ± 0.057 |
| 0.1 | 128 | Spectral signature | 0.123 ± 0.042 | 0.526 ± 0.048 | 0.058 ± 0.040 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.305 ± 0.067 | 0.752 ± 0.093 | 0.218 ± 0.148 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.333 ± 0.060 | 0.732 ± 0.069 | 0.258 ± 0.196 |
| 0.1 | 1024 | Spectral signature | 0.274 ± 0.122 | 0.665 ± 0.133 | 0.204 ± 0.145 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.802 ± 0.140 | 0.951 ± 0.036 | 0.815 ± 0.077 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.771 ± 0.124 | 0.939 ± 0.037 | 0.782 ± 0.073 |
| 0.1 | 8192 | Spectral signature | 0.283 ± 0.114 | 0.631 ± 0.079 | 0.211 ± 0.169 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.981 ± 0.041 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.858 ± 0.048 | 0.997 ± 0.006 | 0.993 ± 0.012 |
| 0.1 | None | Spectral signature | 0.307 ± 0.071 | 0.555 ± 0.083 | 0.116 ± 0.141 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0080 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.307, 1024 shots: 0.487, 8192 shots: 0.842, None shots: 0.874 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

