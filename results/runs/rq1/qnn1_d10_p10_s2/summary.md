# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9865 | 0.9860 | 0.9978 | 0.9972 | 0.163 (0.080–0.239) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 128 | 0.527 | 0.726 | 0.206 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.535 | 0.733 | 0.218 |
| Spectral signature | 128 | 0.313 | 0.448 | 0.022 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.739 | 0.901 | 0.617 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.715 | 0.883 | 0.566 |
| Spectral signature | 1024 | 0.326 | 0.462 | 0.021 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.754 | 0.894 | 0.663 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.753 | 0.899 | 0.660 |
| Spectral signature | 8192 | 0.298 | 0.444 | 0.014 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.763 | 0.897 | 0.683 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.761 | 0.902 | 0.684 |
| Spectral signature | exact | 0.300 | 0.449 | 0.014 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.047 ± 0.011 | 0.734 ± 0.072 | 0.120 ± 0.104 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.007 | 0.663 ± 0.070 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.508 ± 0.051 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.040 ± 0.011 | 0.684 ± 0.046 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.048 ± 0.012 | 0.768 ± 0.125 | 0.220 ± 0.366 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.455 ± 0.110 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.050 ± 0.014 | 0.763 ± 0.134 | 0.240 ± 0.257 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.049 ± 0.009 | 0.799 ± 0.074 | 0.180 ± 0.184 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.407 ± 0.070 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.048 ± 0.021 | 0.757 ± 0.210 | 0.240 ± 0.379 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.056 ± 0.011 | 0.835 ± 0.082 | 0.340 ± 0.335 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.404 ± 0.060 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.149 ± 0.026 | 0.666 ± 0.047 | 0.114 ± 0.027 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.156 ± 0.042 | 0.689 ± 0.076 | 0.145 ± 0.089 |
| 0.05 | 128 | Spectral signature | 0.035 ± 0.032 | 0.459 ± 0.030 | 0.020 ± 0.017 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.198 ± 0.038 | 0.783 ± 0.071 | 0.275 ± 0.203 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.224 ± 0.036 | 0.798 ± 0.049 | 0.263 ± 0.120 |
| 0.05 | 1024 | Spectral signature | 0.016 ± 0.014 | 0.409 ± 0.044 | 0.012 ± 0.022 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.228 ± 0.013 | 0.823 ± 0.028 | 0.376 ± 0.083 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.243 ± 0.019 | 0.828 ± 0.026 | 0.322 ± 0.037 |
| 0.05 | 8192 | Spectral signature | 0.006 ± 0.011 | 0.395 ± 0.053 | 0.004 ± 0.011 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.244 ± 0.012 | 0.834 ± 0.020 | 0.314 ± 0.075 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.249 ± 0.014 | 0.842 ± 0.016 | 0.294 ± 0.038 |
| 0.05 | None | Spectral signature | 0.003 ± 0.009 | 0.405 ± 0.039 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.256 ± 0.057 | 0.660 ± 0.069 | 0.137 ± 0.058 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.287 ± 0.039 | 0.691 ± 0.049 | 0.146 ± 0.066 |
| 0.1 | 128 | Spectral signature | 0.077 ± 0.037 | 0.444 ± 0.047 | 0.026 ± 0.013 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.403 ± 0.042 | 0.822 ± 0.055 | 0.361 ± 0.118 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.412 ± 0.024 | 0.844 ± 0.013 | 0.378 ± 0.120 |
| 0.1 | 1024 | Spectral signature | 0.039 ± 0.020 | 0.419 ± 0.046 | 0.007 ± 0.010 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.458 ± 0.023 | 0.865 ± 0.021 | 0.493 ± 0.077 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.476 ± 0.042 | 0.872 ± 0.027 | 0.474 ± 0.071 |
| 0.1 | 8192 | Spectral signature | 0.016 ± 0.008 | 0.400 ± 0.041 | 0.000 ± 0.000 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.465 ± 0.034 | 0.868 ± 0.022 | 0.457 ± 0.098 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.466 ± 0.030 | 0.879 ± 0.010 | 0.469 ± 0.058 |
| 0.1 | None | Spectral signature | 0.016 ± 0.012 | 0.399 ± 0.034 | 0.004 ± 0.006 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9978, CA drop=+0.0005 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.535, 1024 shots: 0.739, 8192 shots: 0.754, None shots: 0.763 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

