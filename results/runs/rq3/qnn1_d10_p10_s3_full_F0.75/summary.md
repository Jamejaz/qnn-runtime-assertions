# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9786 | 0.9962 | 0.8237 | 0.750 (0.709–0.779) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.607 | 0.788 | 0.333 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.591 | 0.775 | 0.208 |
| Spectral signature | 128 | 0.410 | 0.570 | 0.104 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.809 | 0.946 | 0.757 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.795 | 0.942 | 0.726 |
| Spectral signature | 1024 | 0.524 | 0.713 | 0.272 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.879 | 0.975 | 0.877 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.834 | 0.966 | 0.826 |
| Spectral signature | 8192 | 0.552 | 0.742 | 0.341 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | exact | 0.851 | 0.970 | 0.862 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | exact | 0.845 | 0.970 | 0.844 |
| Spectral signature | exact | 0.557 | 0.748 | 0.358 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.044 ± 0.013 | 0.742 ± 0.116 | 0.220 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.009 | 0.698 ± 0.085 | 0.100 ± 0.124 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.596 ± 0.209 | 0.100 ± 0.152 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.008 | 0.747 ± 0.067 | 0.120 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.048 ± 0.009 | 0.784 ± 0.064 | 0.160 ± 0.226 |
| 0.01 | 1024 | Spectral signature | 0.048 ± 0.054 | 0.586 ± 0.163 | 0.100 ± 0.152 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.068 ± 0.014 | 0.895 ± 0.041 | 0.240 ± 0.142 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.067 ± 0.005 | 0.885 ± 0.026 | 0.320 ± 0.269 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.603 ± 0.136 | 0.100 ± 0.124 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.074 ± 0.006 | 0.896 ± 0.042 | 0.380 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.074 ± 0.003 | 0.882 ± 0.035 | 0.240 ± 0.142 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.578 ± 0.112 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.161 ± 0.014 | 0.695 ± 0.027 | 0.188 ± 0.070 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.146 ± 0.015 | 0.690 ± 0.050 | 0.145 ± 0.037 |
| 0.05 | 128 | Spectral signature | 0.107 ± 0.009 | 0.581 ± 0.081 | 0.102 ± 0.032 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.271 ± 0.045 | 0.886 ± 0.044 | 0.369 ± 0.144 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.280 ± 0.050 | 0.886 ± 0.052 | 0.396 ± 0.216 |
| 0.05 | 1024 | Spectral signature | 0.233 ± 0.070 | 0.727 ± 0.058 | 0.239 ± 0.078 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.319 ± 0.016 | 0.935 ± 0.017 | 0.569 ± 0.218 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.314 ± 0.018 | 0.938 ± 0.015 | 0.612 ± 0.117 |
| 0.05 | 8192 | Spectral signature | 0.274 ± 0.030 | 0.744 ± 0.036 | 0.302 ± 0.041 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.317 ± 0.018 | 0.919 ± 0.018 | 0.400 ± 0.151 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.310 ± 0.013 | 0.942 ± 0.019 | 0.604 ± 0.200 |
| 0.05 | None | Spectral signature | 0.274 ± 0.056 | 0.749 ± 0.028 | 0.286 ± 0.074 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.294 ± 0.055 | 0.717 ± 0.088 | 0.172 ± 0.087 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.277 ± 0.012 | 0.713 ± 0.043 | 0.137 ± 0.048 |
| 0.1 | 128 | Spectral signature | 0.209 ± 0.054 | 0.613 ± 0.038 | 0.109 ± 0.072 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.523 ± 0.041 | 0.926 ± 0.017 | 0.646 ± 0.082 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.524 ± 0.041 | 0.931 ± 0.016 | 0.656 ± 0.075 |
| 0.1 | 1024 | Spectral signature | 0.437 ± 0.022 | 0.798 ± 0.011 | 0.413 ± 0.069 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.675 ± 0.088 | 0.960 ± 0.013 | 0.783 ± 0.051 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.617 ± 0.023 | 0.966 ± 0.009 | 0.806 ± 0.045 |
| 0.1 | 8192 | Spectral signature | 0.495 ± 0.025 | 0.830 ± 0.026 | 0.526 ± 0.057 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.726 ± 0.111 | 0.965 ± 0.011 | 0.796 ± 0.052 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.650 ± 0.019 | 0.969 ± 0.006 | 0.844 ± 0.026 |
| 0.1 | None | Spectral signature | 0.502 ± 0.018 | 0.839 ± 0.026 | 0.563 ± 0.057 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9962, CA drop=+0.0087 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.607, 1024 shots: 0.809, 8192 shots: 0.879, None shots: 0.851 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

