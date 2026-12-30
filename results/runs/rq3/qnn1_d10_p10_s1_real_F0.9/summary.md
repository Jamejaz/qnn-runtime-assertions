# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9805 | 0.9915 | 0.1149 | 0.900 (0.886–0.914) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.551 | 0.725 | 0.165 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.496 | 0.710 | 0.202 |
| Spectral signature | 128 | 0.371 | 0.525 | 0.074 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 1024 | 0.684 | 0.863 | 0.385 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 1024 | 0.441 | 0.639 | 0.246 |
| Spectral signature | 1024 | 0.385 | 0.550 | 0.150 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.707 | 0.884 | 0.555 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.447 | 0.722 | 0.318 |
| Spectral signature | 8192 | 0.380 | 0.548 | 0.188 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.710 | 0.892 | 0.570 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.444 | 0.718 | 0.321 |
| Spectral signature | exact | 0.377 | 0.547 | 0.194 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.007 | 0.709 ± 0.067 | 0.100 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.007 | 0.658 ± 0.074 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.485 ± 0.096 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.014 | 0.773 ± 0.062 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.039 ± 0.018 | 0.688 ± 0.134 | 0.080 ± 0.136 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.544 ± 0.187 | 0.100 ± 0.088 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.065 ± 0.014 | 0.840 ± 0.059 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.054 ± 0.017 | 0.776 ± 0.102 | 0.060 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.032 ± 0.089 | 0.499 ± 0.139 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.053 ± 0.012 | 0.762 ± 0.106 | 0.080 ± 0.104 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.055 ± 0.015 | 0.792 ± 0.067 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.032 ± 0.089 | 0.509 ± 0.151 | 0.080 ± 0.136 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.139 ± 0.018 | 0.628 ± 0.046 | 0.106 ± 0.068 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.129 ± 0.033 | 0.595 ± 0.075 | 0.090 ± 0.090 |
| 0.05 | 128 | Spectral signature | 0.050 ± 0.009 | 0.533 ± 0.066 | 0.039 ± 0.017 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.170 ± 0.030 | 0.730 ± 0.069 | 0.114 ± 0.090 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.168 ± 0.046 | 0.692 ± 0.126 | 0.106 ± 0.070 |
| 0.05 | 1024 | Spectral signature | 0.101 ± 0.030 | 0.537 ± 0.068 | 0.090 ± 0.028 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.230 ± 0.053 | 0.804 ± 0.069 | 0.125 ± 0.047 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.218 ± 0.076 | 0.764 ± 0.092 | 0.055 ± 0.044 |
| 0.05 | 8192 | Spectral signature | 0.104 ± 0.053 | 0.530 ± 0.021 | 0.110 ± 0.053 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.259 ± 0.041 | 0.838 ± 0.045 | 0.133 ± 0.040 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.239 ± 0.037 | 0.794 ± 0.046 | 0.063 ± 0.050 |
| 0.05 | None | Spectral signature | 0.107 ± 0.038 | 0.535 ± 0.029 | 0.118 ± 0.046 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.271 ± 0.061 | 0.671 ± 0.050 | 0.160 ± 0.080 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.240 ± 0.094 | 0.614 ± 0.127 | 0.114 ± 0.082 |
| 0.1 | 128 | Spectral signature | 0.148 ± 0.012 | 0.532 ± 0.024 | 0.072 ± 0.023 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.399 ± 0.038 | 0.823 ± 0.045 | 0.316 ± 0.116 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.386 ± 0.038 | 0.805 ± 0.045 | 0.261 ± 0.061 |
| 0.1 | 1024 | Spectral signature | 0.141 ± 0.040 | 0.531 ± 0.018 | 0.066 ± 0.037 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.498 ± 0.065 | 0.880 ± 0.034 | 0.406 ± 0.227 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.447 ± 0.070 | 0.857 ± 0.036 | 0.240 ± 0.189 |
| 0.1 | 8192 | Spectral signature | 0.141 ± 0.034 | 0.523 ± 0.028 | 0.092 ± 0.062 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.516 ± 0.053 | 0.886 ± 0.025 | 0.528 ± 0.115 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.447 ± 0.080 | 0.856 ± 0.040 | 0.310 ± 0.115 |
| 0.1 | None | Spectral signature | 0.149 ± 0.040 | 0.527 ± 0.034 | 0.101 ± 0.043 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9915, CA drop=+0.0029 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.551, 1024 shots: 0.684, 8192 shots: 0.707, None shots: 0.710 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

