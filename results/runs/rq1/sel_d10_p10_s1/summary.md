# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## SEL-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9858 | 0.9860 | 0.9991 | 0.9981 | 0.076 (0.020–0.152) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 128 | 0.593 | 0.785 | 0.294 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.601 | 0.799 | 0.333 |
| Spectral signature | 128 | 0.382 | 0.537 | 0.065 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.820 | 0.934 | 0.778 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.809 | 0.939 | 0.758 |
| Spectral signature | 1024 | 0.421 | 0.579 | 0.074 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.867 | 0.964 | 0.880 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.862 | 0.967 | 0.852 |
| Spectral signature | 8192 | 0.439 | 0.601 | 0.074 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 3} | exact | 0.876 | 0.964 | 0.884 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | exact | 0.868 | 0.970 | 0.870 |
| Spectral signature | exact | 0.435 | 0.607 | 0.077 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.008 | 0.730 ± 0.033 | 0.180 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.011 | 0.669 ± 0.087 | 0.080 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.496 ± 0.124 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.014 | 0.792 ± 0.082 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.039 ± 0.005 | 0.742 ± 0.048 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.016 ± 0.044 | 0.488 ± 0.051 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.058 ± 0.015 | 0.796 ± 0.096 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.041 ± 0.002 | 0.765 ± 0.047 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.497 ± 0.086 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.071 ± 0.008 | 0.840 ± 0.027 | 0.020 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.041 ± 0.003 | 0.784 ± 0.051 | 0.060 ± 0.068 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.490 ± 0.108 | 0.040 ± 0.068 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.160 ± 0.028 | 0.694 ± 0.064 | 0.180 ± 0.093 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.160 ± 0.036 | 0.686 ± 0.076 | 0.106 ± 0.089 |
| 0.05 | 128 | Spectral signature | 0.069 ± 0.022 | 0.515 ± 0.063 | 0.071 ± 0.037 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.219 ± 0.039 | 0.797 ± 0.050 | 0.149 ± 0.153 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.175 ± 0.017 | 0.752 ± 0.044 | 0.043 ± 0.056 |
| 0.05 | 1024 | Spectral signature | 0.028 ± 0.032 | 0.500 ± 0.045 | 0.016 ± 0.027 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.285 ± 0.049 | 0.858 ± 0.035 | 0.129 ± 0.092 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.182 ± 0.013 | 0.810 ± 0.021 | 0.133 ± 0.058 |
| 0.05 | 8192 | Spectral signature | 0.031 ± 0.020 | 0.552 ± 0.018 | 0.027 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.287 ± 0.018 | 0.865 ± 0.018 | 0.078 ± 0.067 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.182 ± 0.006 | 0.778 ± 0.029 | 0.059 ± 0.091 |
| 0.05 | None | Spectral signature | 0.035 ± 0.016 | 0.544 ± 0.033 | 0.027 ± 0.013 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.293 ± 0.029 | 0.723 ± 0.028 | 0.178 ± 0.065 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.304 ± 0.035 | 0.725 ± 0.042 | 0.163 ± 0.100 |
| 0.1 | 128 | Spectral signature | 0.130 ± 0.058 | 0.506 ± 0.060 | 0.059 ± 0.048 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.420 ± 0.056 | 0.859 ± 0.040 | 0.330 ± 0.184 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.382 ± 0.077 | 0.824 ± 0.069 | 0.185 ± 0.138 |
| 0.1 | 1024 | Spectral signature | 0.113 ± 0.034 | 0.527 ± 0.026 | 0.035 ± 0.024 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.514 ± 0.062 | 0.904 ± 0.031 | 0.365 ± 0.232 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.410 ± 0.115 | 0.844 ± 0.066 | 0.196 ± 0.216 |
| 0.1 | 8192 | Spectral signature | 0.123 ± 0.025 | 0.564 ± 0.019 | 0.052 ± 0.024 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.604 ± 0.181 | 0.929 ± 0.026 | 0.539 ± 0.252 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.395 ± 0.087 | 0.837 ± 0.054 | 0.174 ± 0.168 |
| 0.1 | None | Spectral signature | 0.121 ± 0.025 | 0.561 ± 0.009 | 0.039 ± 0.019 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=-0.0002 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.601, 1024 shots: 0.820, 8192 shots: 0.867, None shots: 0.876 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

