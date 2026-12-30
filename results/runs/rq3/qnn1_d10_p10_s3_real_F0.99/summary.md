# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9627 | 0.7753 | 0.0047 | 0.990 (0.989–0.991) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.472 | 0.636 | 0.100 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.432 | 0.575 | 0.105 |
| Spectral signature | 128 | 0.393 | 0.554 | 0.102 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.595 | 0.771 | 0.214 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 1024 | 0.510 | 0.654 | 0.153 |
| Spectral signature | 1024 | 0.470 | 0.646 | 0.218 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.641 | 0.812 | 0.429 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.547 | 0.692 | 0.211 |
| Spectral signature | 8192 | 0.495 | 0.672 | 0.256 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.603 | 0.771 | 0.231 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | exact | 0.545 | 0.690 | 0.199 |
| Spectral signature | exact | 0.498 | 0.679 | 0.272 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.034 ± 0.007 | 0.608 ± 0.064 | 0.040 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.033 ± 0.006 | 0.622 ± 0.090 | 0.060 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.557 ± 0.077 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.040 ± 0.011 | 0.664 ± 0.101 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.030 ± 0.011 | 0.561 ± 0.093 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.048 ± 0.054 | 0.542 ± 0.179 | 0.120 ± 0.162 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.044 ± 0.018 | 0.714 ± 0.146 | 0.120 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.031 ± 0.013 | 0.644 ± 0.132 | 0.100 ± 0.152 |
| 0.01 | 8192 | Spectral signature | 0.064 ± 0.083 | 0.585 ± 0.187 | 0.100 ± 0.088 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.040 ± 0.006 | 0.730 ± 0.079 | 0.200 ± 0.196 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.033 ± 0.009 | 0.646 ± 0.100 | 0.060 ± 0.111 |
| 0.01 | None | Spectral signature | 0.064 ± 0.083 | 0.574 ± 0.202 | 0.120 ± 0.136 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.138 ± 0.020 | 0.652 ± 0.069 | 0.129 ± 0.106 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.130 ± 0.018 | 0.611 ± 0.059 | 0.125 ± 0.090 |
| 0.05 | 128 | Spectral signature | 0.101 ± 0.033 | 0.554 ± 0.058 | 0.098 ± 0.017 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.150 ± 0.031 | 0.644 ± 0.062 | 0.122 ± 0.083 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.123 ± 0.013 | 0.577 ± 0.036 | 0.043 ± 0.020 |
| 0.05 | 1024 | Spectral signature | 0.180 ± 0.069 | 0.619 ± 0.078 | 0.196 ± 0.093 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.167 ± 0.037 | 0.687 ± 0.071 | 0.110 ± 0.108 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.123 ± 0.016 | 0.583 ± 0.046 | 0.086 ± 0.028 |
| 0.05 | 8192 | Spectral signature | 0.195 ± 0.047 | 0.644 ± 0.040 | 0.204 ± 0.037 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.156 ± 0.032 | 0.648 ± 0.071 | 0.055 ± 0.047 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.128 ± 0.008 | 0.605 ± 0.011 | 0.075 ± 0.061 |
| 0.05 | None | Spectral signature | 0.214 ± 0.033 | 0.656 ± 0.026 | 0.231 ± 0.044 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.249 ± 0.017 | 0.657 ± 0.031 | 0.107 ± 0.044 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.247 ± 0.045 | 0.645 ± 0.056 | 0.130 ± 0.048 |
| 0.1 | 128 | Spectral signature | 0.170 ± 0.015 | 0.560 ± 0.024 | 0.094 ± 0.030 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.310 ± 0.051 | 0.710 ± 0.040 | 0.191 ± 0.139 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.303 ± 0.084 | 0.688 ± 0.105 | 0.189 ± 0.219 |
| 0.1 | 1024 | Spectral signature | 0.236 ± 0.049 | 0.600 ± 0.058 | 0.156 ± 0.044 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.337 ± 0.067 | 0.741 ± 0.052 | 0.198 ± 0.218 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.419 ± 0.031 | 0.789 ± 0.026 | 0.469 ± 0.081 |
| 0.1 | 8192 | Spectral signature | 0.267 ± 0.026 | 0.636 ± 0.048 | 0.206 ± 0.048 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.487 ± 0.162 | 0.788 ± 0.050 | 0.430 ± 0.214 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.423 ± 0.034 | 0.792 ± 0.026 | 0.481 ± 0.047 |
| 0.1 | None | Spectral signature | 0.273 ± 0.047 | 0.643 ± 0.052 | 0.222 ± 0.065 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.7753, CA drop=+0.0245 -> NOT VALID: fix the reproduction first

