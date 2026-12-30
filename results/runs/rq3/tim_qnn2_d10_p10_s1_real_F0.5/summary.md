# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9830 | 1.0000 | 1.0000 | 0.892 (0.882–0.912) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 128 | 0.318 | 0.632 | 0.124 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 128 | 0.330 | 0.634 | 0.100 |
| Spectral signature | 128 | 0.222 | 0.529 | 0.060 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.562 | 0.854 | 0.476 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.539 | 0.836 | 0.386 |
| Spectral signature | 1024 | 0.416 | 0.716 | 0.252 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.823 | 0.961 | 0.830 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 8192 | 0.812 | 0.968 | 0.858 |
| Spectral signature | 8192 | 0.598 | 0.844 | 0.688 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.987 | 0.991 | 0.974 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.987 | 0.999 | 1.000 |
| Spectral signature | exact | 0.621 | 0.845 | 0.766 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.003 | 0.735 ± 0.145 | 0.200 ± 0.248 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.039 ± 0.012 | 0.684 ± 0.137 | 0.160 ± 0.208 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.516 ± 0.114 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.048 ± 0.007 | 0.807 ± 0.123 | 0.240 ± 0.324 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.050 ± 0.017 | 0.757 ± 0.113 | 0.280 ± 0.333 |
| 0.01 | 1024 | Spectral signature | 0.031 ± 0.085 | 0.607 ± 0.154 | 0.120 ± 0.222 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.068 ± 0.012 | 0.815 ± 0.060 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.053 ± 0.012 | 0.787 ± 0.046 | 0.120 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.215 ± 0.105 | 0.861 ± 0.098 | 0.600 ± 0.248 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.856 ± 0.132 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.036 ± 0.021 | 0.707 ± 0.052 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.369 ± 0.256 | 0.892 ± 0.126 | 0.720 ± 0.283 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.138 ± 0.012 | 0.638 ± 0.045 | 0.088 ± 0.042 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.130 ± 0.026 | 0.621 ± 0.089 | 0.120 ± 0.061 |
| 0.05 | 128 | Spectral signature | 0.076 ± 0.045 | 0.505 ± 0.077 | 0.064 ± 0.067 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.194 ± 0.061 | 0.737 ± 0.134 | 0.160 ± 0.172 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.194 ± 0.032 | 0.767 ± 0.069 | 0.144 ± 0.090 |
| 0.05 | 1024 | Spectral signature | 0.210 ± 0.114 | 0.696 ± 0.028 | 0.240 ± 0.105 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.295 ± 0.039 | 0.857 ± 0.048 | 0.216 ± 0.083 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.257 ± 0.052 | 0.829 ± 0.065 | 0.128 ± 0.113 |
| 0.05 | 8192 | Spectral signature | 0.578 ± 0.076 | 0.866 ± 0.102 | 0.736 ± 0.103 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.943 ± 0.065 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.323 ± 0.338 | 0.818 ± 0.127 | 0.208 ± 0.550 |
| 0.05 | None | Spectral signature | 0.610 ± 0.058 | 0.880 ± 0.078 | 0.800 ± 0.093 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.231 ± 0.038 | 0.597 ± 0.063 | 0.070 ± 0.064 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.207 ± 0.031 | 0.595 ± 0.067 | 0.081 ± 0.053 |
| 0.1 | 128 | Spectral signature | 0.116 ± 0.060 | 0.502 ± 0.070 | 0.067 ± 0.035 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.339 ± 0.056 | 0.790 ± 0.057 | 0.326 ± 0.134 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.332 ± 0.049 | 0.786 ± 0.093 | 0.300 ± 0.186 |
| 0.1 | 1024 | Spectral signature | 0.356 ± 0.081 | 0.714 ± 0.045 | 0.285 ± 0.084 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.719 ± 0.213 | 0.918 ± 0.061 | 0.707 ± 0.217 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.718 ± 0.230 | 0.931 ± 0.076 | 0.670 ± 0.367 |
| 0.1 | 8192 | Spectral signature | 0.581 ± 0.099 | 0.856 ± 0.067 | 0.696 ± 0.146 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.991 ± 0.014 | 0.993 ± 0.012 | 0.981 ± 0.028 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.927 ± 0.152 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.622 ± 0.078 | 0.857 ± 0.069 | 0.756 ± 0.111 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0130 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.330, 1024 shots: 0.562, 8192 shots: 0.823, None shots: 0.987 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

