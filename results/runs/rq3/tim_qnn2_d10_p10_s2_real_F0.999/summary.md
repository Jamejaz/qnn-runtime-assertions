# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9820 | 1.0000 | 0.0200 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.395 | 0.709 | 0.162 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.445 | 0.762 | 0.264 |
| Spectral signature | 128 | 0.320 | 0.615 | 0.170 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.853 | 0.979 | 0.902 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.856 | 0.975 | 0.894 |
| Spectral signature | 1024 | 0.648 | 0.908 | 0.726 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.948 | 0.999 | 0.998 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 8192 | 0.951 | 0.998 | 0.992 |
| Spectral signature | 8192 | 0.749 | 0.974 | 0.898 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.778 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.995 | 1.000 | 1.000 |
| Spectral signature | exact | 0.771 | 0.987 | 0.958 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.008 | 0.721 ± 0.049 | 0.120 ± 0.222 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.035 ± 0.008 | 0.633 ± 0.155 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.501 ± 0.157 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.061 ± 0.014 | 0.828 ± 0.073 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.066 ± 0.015 | 0.903 ± 0.062 | 0.400 ± 0.393 |
| 0.01 | 1024 | Spectral signature | 0.308 ± 0.302 | 0.896 ± 0.177 | 0.640 ± 0.368 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.246 ± 0.447 | 0.908 ± 0.089 | 0.520 ± 0.544 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.602 ± 0.553 | 0.980 ± 0.041 | 0.880 ± 0.333 |
| 0.01 | 8192 | Spectral signature | 0.646 ± 0.160 | 0.995 ± 0.008 | 0.960 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.806 ± 0.094 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.870 ± 0.218 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.168 ± 0.022 | 0.727 ± 0.065 | 0.200 ± 0.050 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.028 | 0.665 ± 0.090 | 0.128 ± 0.042 |
| 0.05 | 128 | Spectral signature | 0.095 ± 0.068 | 0.544 ± 0.097 | 0.088 ± 0.065 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.402 ± 0.156 | 0.940 ± 0.089 | 0.736 ± 0.419 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.441 ± 0.089 | 0.972 ± 0.029 | 0.880 ± 0.136 |
| 0.05 | 1024 | Spectral signature | 0.648 ± 0.060 | 0.968 ± 0.021 | 0.832 ± 0.082 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.925 ± 0.073 | 0.999 ± 0.003 | 0.992 ± 0.022 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.938 ± 0.074 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.781 ± 0.022 | 0.998 ± 0.003 | 0.992 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.804 ± 0.112 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.974 ± 0.048 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.336 ± 0.058 | 0.760 ± 0.065 | 0.174 ± 0.087 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.330 ± 0.065 | 0.769 ± 0.060 | 0.204 ± 0.081 |
| 0.1 | 128 | Spectral signature | 0.216 ± 0.105 | 0.575 ± 0.107 | 0.126 ± 0.080 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.759 ± 0.108 | 0.970 ± 0.011 | 0.863 ± 0.060 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.762 ± 0.066 | 0.977 ± 0.013 | 0.896 ± 0.066 |
| 0.1 | 1024 | Spectral signature | 0.670 ± 0.064 | 0.942 ± 0.030 | 0.811 ± 0.088 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.940 ± 0.044 | 0.998 ± 0.002 | 0.989 ± 0.021 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.961 ± 0.043 | 0.999 ± 0.002 | 0.989 ± 0.021 |
| 0.1 | 8192 | Spectral signature | 0.782 ± 0.024 | 0.993 ± 0.011 | 0.974 ± 0.038 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.829 ± 0.109 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.992 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.791 ± 0.016 | 0.994 ± 0.011 | 0.989 ± 0.021 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0120 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.445, 1024 shots: 0.856, 8192 shots: 0.951, None shots: 0.995 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

