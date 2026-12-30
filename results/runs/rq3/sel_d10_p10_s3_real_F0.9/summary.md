# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9793 | 0.9887 | 0.1564 | 0.901 (0.887–0.917) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.503 | 0.698 | 0.184 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.490 | 0.683 | 0.176 |
| Spectral signature | 128 | 0.364 | 0.519 | 0.061 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.626 | 0.789 | 0.104 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.585 | 0.778 | 0.426 |
| Spectral signature | 1024 | 0.449 | 0.613 | 0.160 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.660 | 0.833 | 0.546 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.617 | 0.818 | 0.495 |
| Spectral signature | 8192 | 0.466 | 0.644 | 0.234 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.646 | 0.824 | 0.535 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | exact | 0.616 | 0.835 | 0.501 |
| Spectral signature | exact | 0.468 | 0.646 | 0.248 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.010 | 0.625 ± 0.095 | 0.040 ± 0.111 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.038 ± 0.008 | 0.632 ± 0.083 | 0.040 ± 0.111 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.518 ± 0.122 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.057 ± 0.013 | 0.774 ± 0.050 | 0.060 ± 0.111 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.036 ± 0.009 | 0.667 ± 0.053 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.520 ± 0.082 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.048 ± 0.013 | 0.721 ± 0.055 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.045 ± 0.019 | 0.706 ± 0.125 | 0.020 ± 0.056 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.517 ± 0.130 | 0.060 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.051 ± 0.006 | 0.762 ± 0.068 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.037 ± 0.010 | 0.689 ± 0.047 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.530 ± 0.111 | 0.080 ± 0.104 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.159 ± 0.020 | 0.708 ± 0.053 | 0.122 ± 0.056 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.159 ± 0.019 | 0.696 ± 0.056 | 0.102 ± 0.032 |
| 0.05 | 128 | Spectral signature | 0.057 ± 0.053 | 0.509 ± 0.076 | 0.031 ± 0.037 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.202 ± 0.032 | 0.771 ± 0.060 | 0.188 ± 0.153 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.188 ± 0.042 | 0.732 ± 0.062 | 0.141 ± 0.221 |
| 0.05 | 1024 | Spectral signature | 0.101 ± 0.060 | 0.567 ± 0.076 | 0.098 ± 0.091 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.229 ± 0.058 | 0.788 ± 0.074 | 0.216 ± 0.346 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.243 ± 0.068 | 0.798 ± 0.102 | 0.212 ± 0.269 |
| 0.05 | 8192 | Spectral signature | 0.098 ± 0.072 | 0.588 ± 0.080 | 0.090 ± 0.056 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.233 ± 0.071 | 0.802 ± 0.059 | 0.047 ± 0.044 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.217 ± 0.059 | 0.772 ± 0.098 | 0.133 ± 0.216 |
| 0.05 | None | Spectral signature | 0.101 ± 0.076 | 0.589 ± 0.064 | 0.078 ± 0.069 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.268 ± 0.032 | 0.688 ± 0.037 | 0.137 ± 0.091 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.266 ± 0.014 | 0.687 ± 0.039 | 0.119 ± 0.054 |
| 0.1 | 128 | Spectral signature | 0.116 ± 0.050 | 0.496 ± 0.067 | 0.048 ± 0.036 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.380 ± 0.070 | 0.808 ± 0.068 | 0.248 ± 0.246 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.348 ± 0.082 | 0.786 ± 0.078 | 0.209 ± 0.230 |
| 0.1 | 1024 | Spectral signature | 0.219 ± 0.070 | 0.603 ± 0.053 | 0.115 ± 0.061 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.396 ± 0.095 | 0.807 ± 0.078 | 0.239 ± 0.232 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.426 ± 0.089 | 0.823 ± 0.057 | 0.339 ± 0.248 |
| 0.1 | 8192 | Spectral signature | 0.237 ± 0.068 | 0.621 ± 0.068 | 0.131 ± 0.068 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.415 ± 0.057 | 0.809 ± 0.035 | 0.343 ± 0.240 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.455 ± 0.038 | 0.861 ± 0.027 | 0.352 ± 0.111 |
| 0.1 | None | Spectral signature | 0.230 ± 0.069 | 0.627 ± 0.071 | 0.152 ± 0.082 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9887, CA drop=+0.0077 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.503, 1024 shots: 0.626, 8192 shots: 0.660, None shots: 0.646 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

