# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9858 | 0.0157 | 0.1108 | 0.900 (0.886–0.914) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 128 | 0.534 | 0.589 | 0.088 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 128 | 0.481 | 0.538 | 0.059 |
| Spectral signature | 128 | 0.508 | 0.509 | 0.059 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.412 | 0.587 | 0.096 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.397 | 0.562 | 0.082 |
| Spectral signature | 1024 | 0.451 | 0.425 | 0.023 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.406 | 0.611 | 0.101 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.380 | 0.565 | 0.075 |
| Spectral signature | 8192 | 0.457 | 0.425 | 0.019 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.399 | 0.599 | 0.097 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | exact | 0.408 | 0.518 | 0.074 |
| Spectral signature | exact | 0.465 | 0.426 | 0.016 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.006 | 0.644 ± 0.025 | 0.100 ± 0.088 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.011 | 0.568 ± 0.112 | 0.020 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.016 ± 0.044 | 0.493 ± 0.166 | 0.080 ± 0.104 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.044 ± 0.016 | 0.692 ± 0.101 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.020 | 0.670 ± 0.180 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.463 ± 0.101 | 0.040 ± 0.068 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.035 ± 0.005 | 0.657 ± 0.052 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.023 ± 0.013 | 0.510 ± 0.068 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.054 | 0.459 ± 0.103 | 0.140 ± 0.142 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.038 ± 0.005 | 0.672 ± 0.081 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.024 ± 0.010 | 0.502 ± 0.056 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.032 ± 0.054 | 0.449 ± 0.107 | 0.140 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.143 ± 0.026 | 0.657 ± 0.087 | 0.112 ± 0.089 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.142 ± 0.042 | 0.657 ± 0.093 | 0.096 ± 0.059 |
| 0.05 | 128 | Spectral signature | 0.061 ± 0.036 | 0.500 ± 0.068 | 0.052 ± 0.014 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.190 ± 0.023 | 0.734 ± 0.026 | 0.072 ± 0.057 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.141 ± 0.054 | 0.653 ± 0.174 | 0.052 ± 0.048 |
| 0.05 | 1024 | Spectral signature | 0.077 ± 0.026 | 0.501 ± 0.021 | 0.088 ± 0.033 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.156 ± 0.037 | 0.700 ± 0.074 | 0.032 ± 0.033 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.076 ± 0.020 | 0.470 ± 0.083 | 0.016 ± 0.011 |
| 0.05 | 8192 | Spectral signature | 0.099 ± 0.017 | 0.493 ± 0.016 | 0.108 ± 0.014 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.130 ± 0.043 | 0.636 ± 0.090 | 0.008 ± 0.014 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.076 ± 0.000 | 0.461 ± 0.002 | 0.016 ± 0.011 |
| 0.05 | None | Spectral signature | 0.112 ± 0.000 | 0.486 ± 0.000 | 0.120 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.143 ± 0.026 | 0.657 ± 0.087 | 0.112 ± 0.089 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.142 ± 0.042 | 0.657 ± 0.093 | 0.096 ± 0.059 |
| 0.1 | 128 | Spectral signature | 0.061 ± 0.036 | 0.500 ± 0.068 | 0.052 ± 0.014 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.190 ± 0.023 | 0.734 ± 0.026 | 0.072 ± 0.057 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.141 ± 0.054 | 0.653 ± 0.174 | 0.052 ± 0.048 |
| 0.1 | 1024 | Spectral signature | 0.077 ± 0.026 | 0.501 ± 0.021 | 0.088 ± 0.033 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.156 ± 0.037 | 0.700 ± 0.074 | 0.032 ± 0.033 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.076 ± 0.020 | 0.470 ± 0.083 | 0.016 ± 0.011 |
| 0.1 | 8192 | Spectral signature | 0.099 ± 0.017 | 0.493 ± 0.016 | 0.108 ± 0.014 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.130 ± 0.043 | 0.636 ± 0.090 | 0.008 ± 0.014 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.076 ± 0.000 | 0.461 ± 0.002 | 0.016 ± 0.011 |
| 0.1 | None | Spectral signature | 0.112 ± 0.000 | 0.486 ± 0.000 | 0.120 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.0157, CA drop=-0.0017 -> NOT VALID: fix the reproduction first

