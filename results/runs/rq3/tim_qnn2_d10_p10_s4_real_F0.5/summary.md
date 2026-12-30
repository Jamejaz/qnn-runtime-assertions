# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9950 | 1.0000 | 1.0000 | 0.508 (0.482–0.572) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.517 | 0.839 | 0.368 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.488 | 0.818 | 0.280 |
| Spectral signature | 128 | 0.402 | 0.699 | 0.210 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.964 | 0.999 | 0.994 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.894 | 0.994 | 0.968 |
| Spectral signature | 1024 | 0.758 | 0.979 | 0.900 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.986 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.800 | 1.000 | 1.000 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.987 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 1.000 | 1.000 | 1.000 |
| Spectral signature | exact | 0.800 | 1.000 | 1.000 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.046 ± 0.007 | 0.752 ± 0.103 | 0.160 ± 0.324 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.044 ± 0.019 | 0.670 ± 0.182 | 0.080 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.556 ± 0.199 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.073 ± 0.011 | 0.893 ± 0.040 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.072 ± 0.007 | 0.898 ± 0.046 | 0.200 ± 0.304 |
| 0.01 | 1024 | Spectral signature | 0.431 ± 0.342 | 0.952 ± 0.052 | 0.760 ± 0.324 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.098 ± 0.009 | 0.874 ± 0.015 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.096 ± 0.015 | 0.889 ± 0.030 | 0.080 ± 0.222 |
| 0.01 | 8192 | Spectral signature | 0.738 ± 0.085 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.652 ± 0.591 | 0.949 ± 0.087 | 0.600 ± 0.680 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.176 ± 0.041 | 0.721 ± 0.075 | 0.154 ± 0.143 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.163 ± 0.051 | 0.684 ± 0.125 | 0.123 ± 0.104 |
| 0.05 | 128 | Spectral signature | 0.142 ± 0.079 | 0.620 ± 0.078 | 0.154 ± 0.089 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.433 ± 0.146 | 0.974 ± 0.018 | 0.846 ± 0.151 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.421 ± 0.152 | 0.966 ± 0.028 | 0.769 ± 0.227 |
| 0.05 | 1024 | Spectral signature | 0.775 ± 0.032 | 0.994 ± 0.006 | 0.977 ± 0.026 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.368 ± 0.063 | 0.800 ± 0.055 | 0.275 ± 0.165 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.330 ± 0.054 | 0.768 ± 0.069 | 0.257 ± 0.081 |
| 0.1 | 128 | Spectral signature | 0.320 ± 0.098 | 0.662 ± 0.112 | 0.239 ± 0.084 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.900 ± 0.038 | 0.997 ± 0.003 | 0.989 ± 0.020 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.763 ± 0.120 | 0.986 ± 0.016 | 0.914 ± 0.140 |
| 0.1 | 1024 | Spectral signature | 0.771 ± 0.033 | 0.989 ± 0.009 | 0.957 ± 0.040 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0080 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.517, 1024 shots: 0.964, 8192 shots: 1.000, None shots: 1.000 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

