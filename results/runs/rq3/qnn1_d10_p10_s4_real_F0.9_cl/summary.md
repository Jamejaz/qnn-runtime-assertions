# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9875 | 0.0214 | 0.0494 | 0.900 (0.888–0.912) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 128 | 0.492 | 0.556 | 0.077 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 128 | 0.410 | 0.448 | 0.029 |
| Spectral signature | 128 | 0.498 | 0.494 | 0.033 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.522 | 0.692 | 0.141 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.343 | 0.382 | 0.013 |
| Spectral signature | 1024 | 0.507 | 0.500 | 0.035 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.541 | 0.722 | 0.169 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.340 | 0.384 | 0.005 |
| Spectral signature | 8192 | 0.497 | 0.488 | 0.028 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | exact | 0.563 | 0.717 | 0.192 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.340 | 0.382 | 0.005 |
| Spectral signature | exact | 0.496 | 0.486 | 0.025 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.008 | 0.629 ± 0.049 | 0.100 ± 0.088 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.006 | 0.606 ± 0.099 | 0.160 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.531 ± 0.167 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.043 ± 0.005 | 0.718 ± 0.066 | 0.100 ± 0.088 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.009 | 0.653 ± 0.041 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.518 ± 0.139 | 0.120 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.062 ± 0.013 | 0.830 ± 0.084 | 0.220 ± 0.204 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.013 | 0.683 ± 0.072 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.544 ± 0.087 | 0.080 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.069 ± 0.006 | 0.879 ± 0.035 | 0.320 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.037 ± 0.013 | 0.673 ± 0.109 | 0.040 ± 0.111 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.541 ± 0.087 | 0.100 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.146 ± 0.031 | 0.648 ± 0.080 | 0.137 ± 0.096 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.127 ± 0.024 | 0.598 ± 0.082 | 0.078 ± 0.091 |
| 0.05 | 128 | Spectral signature | 0.047 ± 0.020 | 0.485 ± 0.071 | 0.027 ± 0.033 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.226 ± 0.028 | 0.816 ± 0.054 | 0.271 ± 0.061 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.183 ± 0.012 | 0.736 ± 0.022 | 0.145 ± 0.085 |
| 0.05 | 1024 | Spectral signature | 0.047 ± 0.014 | 0.490 ± 0.019 | 0.031 ± 0.022 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.272 ± 0.060 | 0.858 ± 0.052 | 0.329 ± 0.102 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.224 ± 0.016 | 0.798 ± 0.019 | 0.161 ± 0.096 |
| 0.05 | 8192 | Spectral signature | 0.044 ± 0.009 | 0.477 ± 0.019 | 0.047 ± 0.013 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.329 ± 0.059 | 0.907 ± 0.025 | 0.463 ± 0.066 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.215 ± 0.006 | 0.784 ± 0.011 | 0.165 ± 0.066 |
| 0.05 | None | Spectral signature | 0.047 ± 0.014 | 0.488 ± 0.015 | 0.043 ± 0.027 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.168 ± 0.011 | 0.638 ± 0.031 | 0.112 ± 0.068 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.162 ± 0.021 | 0.638 ± 0.061 | 0.109 ± 0.071 |
| 0.1 | 128 | Spectral signature | 0.059 ± 0.031 | 0.476 ± 0.057 | 0.026 ± 0.020 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.316 ± 0.011 | 0.857 ± 0.014 | 0.359 ± 0.060 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.205 ± 0.067 | 0.692 ± 0.107 | 0.076 ± 0.065 |
| 0.1 | 1024 | Spectral signature | 0.068 ± 0.016 | 0.490 ± 0.019 | 0.047 ± 0.008 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.379 ± 0.069 | 0.891 ± 0.048 | 0.456 ± 0.106 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.266 ± 0.011 | 0.792 ± 0.012 | 0.182 ± 0.083 |
| 0.1 | 8192 | Spectral signature | 0.092 ± 0.016 | 0.493 ± 0.010 | 0.047 ± 0.024 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.419 ± 0.055 | 0.917 ± 0.025 | 0.524 ± 0.076 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.269 ± 0.002 | 0.796 ± 0.001 | 0.179 ± 0.008 |
| 0.1 | None | Spectral signature | 0.094 ± 0.000 | 0.504 ± 0.000 | 0.059 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0214, CA drop=-0.0017 -> NOT VALID: fix the reproduction first

