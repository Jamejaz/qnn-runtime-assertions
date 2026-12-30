# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9873 | 0.9860 | 0.9978 | 0.9962 | 0.090 (0.014–0.187) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 128 | 0.537 | 0.713 | 0.167 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.464 | 0.629 | 0.109 |
| Spectral signature | 128 | 0.383 | 0.531 | 0.065 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.721 | 0.895 | 0.528 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.653 | 0.848 | 0.388 |
| Spectral signature | 1024 | 0.454 | 0.630 | 0.206 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.791 | 0.937 | 0.703 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.733 | 0.908 | 0.530 |
| Spectral signature | 8192 | 0.484 | 0.662 | 0.242 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.796 | 0.941 | 0.669 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | exact | 0.749 | 0.919 | 0.559 |
| Spectral signature | exact | 0.489 | 0.669 | 0.247 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.035 ± 0.010 | 0.647 ± 0.092 | 0.100 ± 0.124 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.032 ± 0.012 | 0.556 ± 0.116 | 0.040 ± 0.068 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.555 ± 0.157 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.038 ± 0.011 | 0.685 ± 0.084 | 0.100 ± 0.124 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.040 ± 0.015 | 0.693 ± 0.192 | 0.120 ± 0.162 |
| 0.01 | 1024 | Spectral signature | 0.096 ± 0.163 | 0.602 ± 0.090 | 0.200 ± 0.263 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.045 ± 0.009 | 0.745 ± 0.112 | 0.180 ± 0.222 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.011 | 0.697 ± 0.123 | 0.140 ± 0.167 |
| 0.01 | 8192 | Spectral signature | 0.048 ± 0.089 | 0.573 ± 0.135 | 0.180 ± 0.184 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.049 ± 0.011 | 0.742 ± 0.109 | 0.140 ± 0.142 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.040 ± 0.009 | 0.704 ± 0.103 | 0.080 ± 0.136 |
| 0.01 | None | Spectral signature | 0.048 ± 0.089 | 0.591 ± 0.137 | 0.200 ± 0.263 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.133 ± 0.023 | 0.605 ± 0.045 | 0.098 ± 0.060 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.126 ± 0.016 | 0.596 ± 0.042 | 0.067 ± 0.056 |
| 0.05 | 128 | Spectral signature | 0.047 ± 0.020 | 0.507 ± 0.033 | 0.035 ± 0.011 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.192 ± 0.054 | 0.756 ± 0.094 | 0.153 ± 0.121 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.186 ± 0.068 | 0.741 ± 0.139 | 0.196 ± 0.146 |
| 0.05 | 1024 | Spectral signature | 0.227 ± 0.056 | 0.686 ± 0.038 | 0.259 ± 0.072 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.200 ± 0.031 | 0.771 ± 0.043 | 0.173 ± 0.120 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.204 ± 0.060 | 0.786 ± 0.090 | 0.165 ± 0.135 |
| 0.05 | 8192 | Spectral signature | 0.296 ± 0.102 | 0.735 ± 0.088 | 0.345 ± 0.158 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.208 ± 0.040 | 0.785 ± 0.054 | 0.176 ± 0.094 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.181 ± 0.026 | 0.758 ± 0.055 | 0.133 ± 0.121 |
| 0.05 | None | Spectral signature | 0.309 ± 0.094 | 0.744 ± 0.082 | 0.373 ± 0.130 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.241 ± 0.062 | 0.641 ± 0.105 | 0.131 ± 0.079 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.238 ± 0.057 | 0.612 ± 0.088 | 0.130 ± 0.070 |
| 0.1 | 128 | Spectral signature | 0.108 ± 0.056 | 0.482 ± 0.053 | 0.046 ± 0.020 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.376 ± 0.071 | 0.811 ± 0.067 | 0.291 ± 0.134 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.376 ± 0.065 | 0.824 ± 0.031 | 0.298 ± 0.146 |
| 0.1 | 1024 | Spectral signature | 0.341 ± 0.032 | 0.704 ± 0.028 | 0.261 ± 0.038 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.385 ± 0.097 | 0.820 ± 0.064 | 0.296 ± 0.228 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.410 ± 0.115 | 0.837 ± 0.095 | 0.359 ± 0.246 |
| 0.1 | 8192 | Spectral signature | 0.415 ± 0.021 | 0.785 ± 0.032 | 0.343 ± 0.056 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.380 ± 0.071 | 0.821 ± 0.067 | 0.278 ± 0.245 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.421 ± 0.041 | 0.861 ± 0.041 | 0.380 ± 0.145 |
| 0.1 | None | Spectral signature | 0.419 ± 0.019 | 0.789 ± 0.024 | 0.376 ± 0.047 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9978, CA drop=+0.0012 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.537, 1024 shots: 0.721, 8192 shots: 0.791, None shots: 0.796 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

