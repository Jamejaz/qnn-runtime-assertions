# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9839 | 0.9940 | 0.8505 | 0.750 (0.713–0.778) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.598 | 0.795 | 0.328 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.606 | 0.797 | 0.313 |
| Spectral signature | 128 | 0.443 | 0.613 | 0.154 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.802 | 0.929 | 0.741 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.743 | 0.909 | 0.611 |
| Spectral signature | 1024 | 0.532 | 0.722 | 0.352 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.846 | 0.950 | 0.833 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.784 | 0.934 | 0.695 |
| Spectral signature | 8192 | 0.550 | 0.743 | 0.434 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.850 | 0.956 | 0.844 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.775 | 0.930 | 0.693 |
| Spectral signature | exact | 0.545 | 0.743 | 0.451 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.006 | 0.706 ± 0.059 | 0.220 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.014 | 0.625 ± 0.123 | 0.100 ± 0.088 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.509 ± 0.062 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.008 | 0.739 ± 0.060 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.050 ± 0.012 | 0.790 ± 0.089 | 0.160 ± 0.188 |
| 0.01 | 1024 | Spectral signature | 0.080 ± 0.070 | 0.630 ± 0.187 | 0.180 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.052 ± 0.010 | 0.751 ± 0.054 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.044 ± 0.011 | 0.783 ± 0.047 | 0.100 ± 0.088 |
| 0.01 | 8192 | Spectral signature | 0.080 ± 0.070 | 0.658 ± 0.069 | 0.200 ± 0.088 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.050 ± 0.013 | 0.752 ± 0.088 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.005 | 0.767 ± 0.053 | 0.060 ± 0.068 |
| 0.01 | None | Spectral signature | 0.048 ± 0.054 | 0.664 ± 0.101 | 0.260 ± 0.111 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.156 ± 0.027 | 0.689 ± 0.056 | 0.118 ± 0.030 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.166 ± 0.044 | 0.695 ± 0.095 | 0.114 ± 0.108 |
| 0.05 | 128 | Spectral signature | 0.085 ± 0.017 | 0.546 ± 0.054 | 0.071 ± 0.028 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.230 ± 0.067 | 0.807 ± 0.071 | 0.286 ± 0.238 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.235 ± 0.057 | 0.828 ± 0.060 | 0.314 ± 0.199 |
| 0.05 | 1024 | Spectral signature | 0.287 ± 0.099 | 0.753 ± 0.052 | 0.333 ± 0.129 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.234 ± 0.055 | 0.811 ± 0.065 | 0.188 ± 0.132 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.269 ± 0.065 | 0.864 ± 0.056 | 0.306 ± 0.127 |
| 0.05 | 8192 | Spectral signature | 0.353 ± 0.066 | 0.771 ± 0.050 | 0.416 ± 0.101 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.248 ± 0.052 | 0.815 ± 0.056 | 0.137 ± 0.046 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.275 ± 0.065 | 0.868 ± 0.046 | 0.286 ± 0.050 |
| 0.05 | None | Spectral signature | 0.362 ± 0.079 | 0.777 ± 0.040 | 0.443 ± 0.110 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.293 ± 0.069 | 0.716 ± 0.078 | 0.219 ± 0.130 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.293 ± 0.063 | 0.730 ± 0.050 | 0.209 ± 0.076 |
| 0.1 | 128 | Spectral signature | 0.222 ± 0.079 | 0.604 ± 0.087 | 0.150 ± 0.099 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.454 ± 0.085 | 0.858 ± 0.070 | 0.536 ± 0.173 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.466 ± 0.053 | 0.886 ± 0.040 | 0.540 ± 0.066 |
| 0.1 | 1024 | Spectral signature | 0.500 ± 0.039 | 0.825 ± 0.036 | 0.531 ± 0.036 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.665 ± 0.177 | 0.917 ± 0.045 | 0.738 ± 0.138 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.672 ± 0.195 | 0.936 ± 0.040 | 0.736 ± 0.147 |
| 0.1 | 8192 | Spectral signature | 0.541 ± 0.031 | 0.854 ± 0.026 | 0.621 ± 0.052 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.746 ± 0.109 | 0.937 ± 0.038 | 0.811 ± 0.080 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.700 ± 0.208 | 0.943 ± 0.043 | 0.733 ± 0.180 |
| 0.1 | None | Spectral signature | 0.548 ± 0.034 | 0.859 ± 0.027 | 0.634 ± 0.055 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9940, CA drop=+0.0026 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.606, 1024 shots: 0.802, 8192 shots: 0.846, None shots: 0.850 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

