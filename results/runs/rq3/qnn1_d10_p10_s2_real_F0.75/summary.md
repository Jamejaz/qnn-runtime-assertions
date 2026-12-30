# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9844 | 0.9937 | 0.5880 | 0.751 (0.706–0.801) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.585 | 0.772 | 0.282 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.562 | 0.745 | 0.277 |
| Spectral signature | 128 | 0.436 | 0.606 | 0.143 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.734 | 0.885 | 0.639 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.685 | 0.853 | 0.535 |
| Spectral signature | 1024 | 0.524 | 0.705 | 0.278 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.775 | 0.910 | 0.722 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.695 | 0.861 | 0.554 |
| Spectral signature | 8192 | 0.548 | 0.737 | 0.340 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.781 | 0.910 | 0.717 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.698 | 0.871 | 0.550 |
| Spectral signature | exact | 0.551 | 0.741 | 0.343 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.014 | 0.719 ± 0.171 | 0.280 ± 0.377 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.043 ± 0.014 | 0.726 ± 0.121 | 0.280 ± 0.184 |
| 0.01 | 128 | Spectral signature | 0.048 ± 0.054 | 0.644 ± 0.122 | 0.180 ± 0.162 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.057 ± 0.009 | 0.803 ± 0.025 | 0.180 ± 0.162 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.050 ± 0.013 | 0.791 ± 0.050 | 0.240 ± 0.188 |
| 0.01 | 1024 | Spectral signature | 0.176 ± 0.130 | 0.762 ± 0.077 | 0.340 ± 0.286 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.064 ± 0.013 | 0.842 ± 0.048 | 0.100 ± 0.176 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.044 ± 0.017 | 0.752 ± 0.084 | 0.180 ± 0.104 |
| 0.01 | 8192 | Spectral signature | 0.240 ± 0.157 | 0.772 ± 0.146 | 0.460 ± 0.312 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.063 ± 0.008 | 0.829 ± 0.055 | 0.220 ± 0.136 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.048 ± 0.015 | 0.752 ± 0.108 | 0.180 ± 0.104 |
| 0.01 | None | Spectral signature | 0.240 ± 0.157 | 0.773 ± 0.158 | 0.460 ± 0.312 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.193 ± 0.036 | 0.755 ± 0.059 | 0.208 ± 0.153 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.153 ± 0.077 | 0.659 ± 0.249 | 0.180 ± 0.180 |
| 0.05 | 128 | Spectral signature | 0.167 ± 0.041 | 0.627 ± 0.048 | 0.173 ± 0.032 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.260 ± 0.039 | 0.842 ± 0.046 | 0.376 ± 0.129 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.230 ± 0.025 | 0.810 ± 0.041 | 0.357 ± 0.107 |
| 0.05 | 1024 | Spectral signature | 0.356 ± 0.063 | 0.793 ± 0.032 | 0.427 ± 0.099 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.273 ± 0.035 | 0.866 ± 0.041 | 0.275 ± 0.194 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.225 ± 0.029 | 0.806 ± 0.047 | 0.337 ± 0.044 |
| 0.05 | 8192 | Spectral signature | 0.438 ± 0.079 | 0.828 ± 0.039 | 0.553 ± 0.117 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.284 ± 0.034 | 0.867 ± 0.049 | 0.298 ± 0.185 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.232 ± 0.015 | 0.809 ± 0.051 | 0.392 ± 0.062 |
| 0.05 | None | Spectral signature | 0.457 ± 0.057 | 0.831 ± 0.042 | 0.569 ± 0.071 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.340 ± 0.031 | 0.774 ± 0.032 | 0.267 ± 0.094 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.313 ± 0.019 | 0.744 ± 0.019 | 0.239 ± 0.052 |
| 0.1 | 128 | Spectral signature | 0.261 ± 0.031 | 0.638 ± 0.025 | 0.183 ± 0.017 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.441 ± 0.038 | 0.848 ± 0.037 | 0.428 ± 0.107 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.416 ± 0.061 | 0.839 ± 0.061 | 0.443 ± 0.132 |
| 0.1 | 1024 | Spectral signature | 0.419 ± 0.030 | 0.777 ± 0.020 | 0.426 ± 0.060 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.483 ± 0.029 | 0.887 ± 0.011 | 0.481 ± 0.115 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.390 ± 0.061 | 0.828 ± 0.036 | 0.420 ± 0.103 |
| 0.1 | 8192 | Spectral signature | 0.468 ± 0.032 | 0.813 ± 0.020 | 0.530 ± 0.041 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.481 ± 0.024 | 0.892 ± 0.012 | 0.457 ± 0.089 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.418 ± 0.048 | 0.851 ± 0.035 | 0.461 ± 0.062 |
| 0.1 | None | Spectral signature | 0.479 ± 0.038 | 0.818 ± 0.021 | 0.543 ± 0.035 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9937, CA drop=+0.0022 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.585, 1024 shots: 0.734, 8192 shots: 0.775, None shots: 0.781 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

