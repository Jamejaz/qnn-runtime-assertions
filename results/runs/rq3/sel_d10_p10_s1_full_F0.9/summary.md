# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9803 | 0.9896 | 0.3774 | 0.900 (0.884–0.917) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.542 | 0.729 | 0.242 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 128 | 0.536 | 0.727 | 0.260 |
| Spectral signature | 128 | 0.438 | 0.604 | 0.139 |
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 1024 | 0.620 | 0.788 | 0.372 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.665 | 0.833 | 0.527 |
| Spectral signature | 1024 | 0.507 | 0.705 | 0.328 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.610 | 0.773 | 0.282 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.720 | 0.867 | 0.621 |
| Spectral signature | 8192 | 0.527 | 0.729 | 0.407 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.610 | 0.774 | 0.270 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.732 | 0.876 | 0.625 |
| Spectral signature | exact | 0.535 | 0.732 | 0.411 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.035 ± 0.004 | 0.659 ± 0.055 | 0.040 ± 0.068 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.006 | 0.600 ± 0.116 | 0.100 ± 0.152 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.537 ± 0.115 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.049 ± 0.011 | 0.730 ± 0.115 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.041 ± 0.010 | 0.689 ± 0.093 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.459 ± 0.103 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.053 ± 0.014 | 0.732 ± 0.116 | 0.200 ± 0.196 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.047 ± 0.009 | 0.693 ± 0.065 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.548 ± 0.090 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.057 ± 0.017 | 0.746 ± 0.119 | 0.140 ± 0.188 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.046 ± 0.008 | 0.689 ± 0.095 | 0.040 ± 0.068 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.557 ± 0.103 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.157 ± 0.016 | 0.695 ± 0.056 | 0.129 ± 0.078 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.151 ± 0.049 | 0.648 ± 0.116 | 0.090 ± 0.050 |
| 0.05 | 128 | Spectral signature | 0.091 ± 0.040 | 0.547 ± 0.086 | 0.078 ± 0.038 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.209 ± 0.018 | 0.761 ± 0.032 | 0.235 ± 0.083 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.200 ± 0.018 | 0.750 ± 0.028 | 0.204 ± 0.050 |
| 0.05 | 1024 | Spectral signature | 0.117 ± 0.078 | 0.651 ± 0.098 | 0.122 ± 0.081 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.252 ± 0.039 | 0.769 ± 0.046 | 0.220 ± 0.119 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.221 ± 0.024 | 0.780 ± 0.046 | 0.173 ± 0.209 |
| 0.05 | 8192 | Spectral signature | 0.132 ± 0.069 | 0.686 ± 0.061 | 0.098 ± 0.046 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.270 ± 0.050 | 0.815 ± 0.039 | 0.302 ± 0.270 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.225 ± 0.027 | 0.777 ± 0.045 | 0.157 ± 0.093 |
| 0.05 | None | Spectral signature | 0.113 ± 0.056 | 0.683 ± 0.055 | 0.098 ± 0.030 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.264 ± 0.025 | 0.674 ± 0.040 | 0.133 ± 0.096 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.257 ± 0.055 | 0.669 ± 0.070 | 0.141 ± 0.083 |
| 0.1 | 128 | Spectral signature | 0.172 ± 0.068 | 0.550 ± 0.056 | 0.091 ± 0.063 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.410 ± 0.049 | 0.805 ± 0.027 | 0.430 ± 0.126 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.401 ± 0.049 | 0.804 ± 0.028 | 0.409 ± 0.139 |
| 0.1 | 1024 | Spectral signature | 0.359 ± 0.043 | 0.726 ± 0.042 | 0.306 ± 0.066 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.545 ± 0.063 | 0.860 ± 0.033 | 0.643 ± 0.049 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.553 ± 0.106 | 0.866 ± 0.040 | 0.611 ± 0.054 |
| 0.1 | 8192 | Spectral signature | 0.401 ± 0.054 | 0.756 ± 0.035 | 0.354 ± 0.093 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.577 ± 0.069 | 0.872 ± 0.037 | 0.659 ± 0.033 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.583 ± 0.073 | 0.880 ± 0.028 | 0.646 ± 0.036 |
| 0.1 | None | Spectral signature | 0.400 ± 0.041 | 0.760 ± 0.020 | 0.350 ± 0.075 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9896, CA drop=+0.0055 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.542, 1024 shots: 0.665, 8192 shots: 0.720, None shots: 0.732 -> D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget

