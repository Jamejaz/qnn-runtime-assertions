# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9970 | 0.9610 | 1.0000 | 0.0280 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.520 | 0.833 | 0.430 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 128 | 0.430 | 0.790 | 0.256 |
| Spectral signature | 128 | 0.395 | 0.686 | 0.240 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.871 | 0.968 | 0.880 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.886 | 0.973 | 0.886 |
| Spectral signature | 1024 | 0.635 | 0.878 | 0.750 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.855 | 0.993 | 0.972 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 2} | 8192 | 0.889 | 0.995 | 0.976 |
| Spectral signature | 8192 | 0.672 | 0.889 | 0.824 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.822 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.996 | 1.000 | 1.000 |
| Spectral signature | exact | 0.693 | 0.887 | 0.866 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.036 ± 0.009 | 0.697 ± 0.088 | 0.080 ± 0.136 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.028 ± 0.010 | 0.631 ± 0.057 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.546 ± 0.135 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.051 ± 0.011 | 0.790 ± 0.130 | 0.080 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.045 ± 0.011 | 0.811 ± 0.099 | 0.240 ± 0.208 |
| 0.01 | 1024 | Spectral signature | 0.062 ± 0.105 | 0.711 ± 0.161 | 0.200 ± 0.176 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.557 ± 0.559 | 0.948 ± 0.078 | 0.680 ± 0.451 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.563 ± 0.555 | 0.957 ± 0.068 | 0.720 ± 0.377 |
| 0.01 | 8192 | Spectral signature | 0.277 ± 0.209 | 0.714 ± 0.182 | 0.480 ± 0.377 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.906 ± 0.128 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.820 ± 0.205 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.462 ± 0.135 | 0.770 ± 0.155 | 0.600 ± 0.176 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.201 ± 0.032 | 0.761 ± 0.067 | 0.238 ± 0.133 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.194 ± 0.039 | 0.766 ± 0.077 | 0.254 ± 0.193 |
| 0.05 | 128 | Spectral signature | 0.092 ± 0.076 | 0.541 ± 0.096 | 0.092 ± 0.120 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.629 ± 0.421 | 0.938 ± 0.062 | 0.700 ± 0.360 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.625 ± 0.398 | 0.941 ± 0.051 | 0.669 ± 0.334 |
| 0.05 | 1024 | Spectral signature | 0.529 ± 0.222 | 0.908 ± 0.096 | 0.685 ± 0.301 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.825 ± 0.094 | 0.982 ± 0.022 | 0.915 ± 0.040 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.870 ± 0.099 | 0.992 ± 0.006 | 0.946 ± 0.026 |
| 0.05 | 8192 | Spectral signature | 0.732 ± 0.017 | 0.985 ± 0.014 | 0.946 ± 0.026 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.910 ± 0.070 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.912 ± 0.097 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.788 ± 0.021 | 0.996 ± 0.009 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.352 ± 0.034 | 0.775 ± 0.029 | 0.307 ± 0.098 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.364 ± 0.034 | 0.788 ± 0.026 | 0.318 ± 0.065 |
| 0.1 | 128 | Spectral signature | 0.223 ± 0.110 | 0.613 ± 0.115 | 0.161 ± 0.151 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.827 ± 0.060 | 0.954 ± 0.039 | 0.843 ± 0.067 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.846 ± 0.065 | 0.964 ± 0.028 | 0.868 ± 0.081 |
| 0.1 | 1024 | Spectral signature | 0.646 ± 0.040 | 0.920 ± 0.029 | 0.800 ± 0.051 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.824 ± 0.075 | 0.992 ± 0.011 | 0.964 ± 0.041 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.881 ± 0.056 | 0.998 ± 0.002 | 0.986 ± 0.019 |
| 0.1 | 8192 | Spectral signature | 0.720 ± 0.027 | 0.973 ± 0.011 | 0.893 ± 0.038 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.909 ± 0.063 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.977 ± 0.052 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.766 ± 0.020 | 0.986 ± 0.005 | 0.957 ± 0.025 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0360 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.520, 1024 shots: 0.886, 8192 shots: 0.889, None shots: 0.996 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

