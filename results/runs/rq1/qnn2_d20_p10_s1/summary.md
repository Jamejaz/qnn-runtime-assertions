# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-20, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9877 | 0.9887 | 0.9991 | 0.9984 | 0.077 (0.007–0.186) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.571 | 0.764 | 0.266 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.284 | 0.485 | 0.025 |
| Spectral signature | 128 | 0.352 | 0.495 | 0.042 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.804 | 0.921 | 0.750 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 1024 | 0.171 | 0.386 | 0.009 |
| Spectral signature | 1024 | 0.426 | 0.572 | 0.039 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.860 | 0.956 | 0.845 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.848 | 0.950 | 0.826 |
| Spectral signature | 8192 | 0.442 | 0.593 | 0.031 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | exact | 0.870 | 0.960 | 0.862 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.856 | 0.954 | 0.835 |
| Spectral signature | exact | 0.455 | 0.603 | 0.027 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.032 ± 0.004 | 0.635 ± 0.059 | 0.140 ± 0.142 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.026 ± 0.008 | 0.563 ± 0.115 | 0.060 ± 0.167 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.455 ± 0.138 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.043 ± 0.016 | 0.707 ± 0.123 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.030 ± 0.017 | 0.609 ± 0.113 | 0.020 ± 0.056 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.352 ± 0.088 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.041 ± 0.009 | 0.686 ± 0.069 | 0.060 ± 0.167 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.035 ± 0.012 | 0.685 ± 0.073 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.364 ± 0.093 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.040 ± 0.005 | 0.689 ± 0.041 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.038 ± 0.006 | 0.688 ± 0.050 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.369 ± 0.053 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.142 ± 0.029 | 0.660 ± 0.071 | 0.157 ± 0.062 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.105 ± 0.048 | 0.571 ± 0.146 | 0.075 ± 0.053 |
| 0.05 | 128 | Spectral signature | 0.031 ± 0.020 | 0.445 ± 0.061 | 0.024 ± 0.020 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.190 ± 0.088 | 0.743 ± 0.168 | 0.157 ± 0.212 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.129 ± 0.038 | 0.650 ± 0.079 | 0.047 ± 0.047 |
| 0.05 | 1024 | Spectral signature | 0.013 ± 0.025 | 0.439 ± 0.030 | 0.016 ± 0.032 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.235 ± 0.066 | 0.811 ± 0.117 | 0.188 ± 0.204 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.130 ± 0.038 | 0.661 ± 0.077 | 0.035 ± 0.044 |
| 0.05 | 8192 | Spectral signature | 0.013 ± 0.009 | 0.412 ± 0.058 | 0.016 ± 0.011 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.226 ± 0.074 | 0.789 ± 0.103 | 0.110 ± 0.174 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.150 ± 0.006 | 0.697 ± 0.053 | 0.075 ± 0.065 |
| 0.05 | None | Spectral signature | 0.019 ± 0.016 | 0.408 ± 0.065 | 0.008 ± 0.013 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.261 ± 0.036 | 0.673 ± 0.064 | 0.178 ± 0.115 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.218 ± 0.101 | 0.578 ± 0.196 | 0.089 ± 0.066 |
| 0.1 | 128 | Spectral signature | 0.083 ± 0.034 | 0.479 ± 0.042 | 0.043 ± 0.013 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.415 ± 0.044 | 0.865 ± 0.036 | 0.402 ± 0.180 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.191 ± 0.095 | 0.582 ± 0.199 | 0.033 ± 0.052 |
| 0.1 | 1024 | Spectral signature | 0.058 ± 0.026 | 0.444 ± 0.025 | 0.011 ± 0.013 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.403 ± 0.122 | 0.799 ± 0.088 | 0.204 ± 0.346 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.181 ± 0.088 | 0.568 ± 0.206 | 0.024 ± 0.025 |
| 0.1 | 8192 | Spectral signature | 0.046 ± 0.012 | 0.431 ± 0.029 | 0.007 ± 0.005 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.387 ± 0.138 | 0.797 ± 0.139 | 0.213 ± 0.317 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.245 ± 0.033 | 0.680 ± 0.011 | 0.033 ± 0.029 |
| 0.1 | None | Spectral signature | 0.041 ± 0.019 | 0.438 ± 0.030 | 0.007 ± 0.005 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=-0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.571, 1024 shots: 0.804, 8192 shots: 0.860, None shots: 0.870 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

