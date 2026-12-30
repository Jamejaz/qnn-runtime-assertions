# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9960 | 0.9830 | 1.0000 | 1.0000 | 0.904 (0.899–0.906) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 2} | 128 | 0.358 | 0.673 | 0.144 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 128 | 0.322 | 0.618 | 0.098 |
| Spectral signature | 128 | 0.163 | 0.470 | 0.032 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.644 | 0.889 | 0.632 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.645 | 0.893 | 0.650 |
| Spectral signature | 1024 | 0.450 | 0.737 | 0.332 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 8192 | 0.825 | 0.953 | 0.874 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.834 | 0.980 | 0.916 |
| Spectral signature | 8192 | 0.653 | 0.889 | 0.748 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | exact | 0.987 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.843 | 0.915 | 0.794 |
| Spectral signature | exact | 0.662 | 0.907 | 0.814 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.040 ± 0.007 | 0.691 ± 0.032 | 0.200 ± 0.176 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.037 ± 0.015 | 0.616 ± 0.172 | 0.120 ± 0.222 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.501 ± 0.070 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.048 ± 0.009 | 0.716 ± 0.106 | 0.200 ± 0.304 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.037 ± 0.014 | 0.691 ± 0.093 | 0.120 ± 0.222 |
| 0.01 | 1024 | Spectral signature | 0.062 ± 0.105 | 0.537 ± 0.154 | 0.080 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.072 ± 0.016 | 0.849 ± 0.063 | 0.120 ± 0.222 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.069 ± 0.018 | 0.815 ± 0.061 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.757 ± 0.117 | 0.160 ± 0.208 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.928 ± 0.137 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.045 ± 0.053 | 0.734 ± 0.116 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.824 ± 0.062 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.148 ± 0.030 | 0.644 ± 0.081 | 0.064 ± 0.044 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.122 ± 0.024 | 0.586 ± 0.075 | 0.072 ± 0.042 |
| 0.05 | 128 | Spectral signature | 0.032 ± 0.048 | 0.487 ± 0.019 | 0.040 ± 0.061 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.212 ± 0.059 | 0.797 ± 0.083 | 0.288 ± 0.259 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.179 ± 0.055 | 0.732 ± 0.105 | 0.160 ± 0.186 |
| 0.05 | 1024 | Spectral signature | 0.095 ± 0.097 | 0.538 ± 0.081 | 0.104 ± 0.120 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.880 ± 0.092 | 0.967 ± 0.046 | 0.928 ± 0.074 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.875 ± 0.083 | 0.977 ± 0.035 | 0.928 ± 0.065 |
| 0.05 | 8192 | Spectral signature | 0.324 ± 0.098 | 0.860 ± 0.056 | 0.376 ± 0.194 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.915 ± 0.070 | 0.996 ± 0.011 | 0.992 ± 0.022 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.596 ± 0.306 | 0.922 ± 0.096 | 0.512 ± 0.507 |
| 0.05 | None | Spectral signature | 0.394 ± 0.077 | 0.931 ± 0.034 | 0.480 ± 0.140 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.222 ± 0.066 | 0.597 ± 0.097 | 0.078 ± 0.088 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.209 ± 0.071 | 0.545 ± 0.109 | 0.059 ± 0.057 |
| 0.1 | 128 | Spectral signature | 0.092 ± 0.051 | 0.471 ± 0.038 | 0.022 ± 0.050 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.439 ± 0.057 | 0.856 ± 0.023 | 0.463 ± 0.144 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.427 ± 0.085 | 0.825 ± 0.080 | 0.459 ± 0.210 |
| 0.1 | 1024 | Spectral signature | 0.311 ± 0.135 | 0.700 ± 0.115 | 0.270 ± 0.189 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.840 ± 0.078 | 0.981 ± 0.014 | 0.911 ± 0.055 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.821 ± 0.086 | 0.961 ± 0.052 | 0.870 ± 0.129 |
| 0.1 | 8192 | Spectral signature | 0.622 ± 0.097 | 0.905 ± 0.054 | 0.719 ± 0.165 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.989 ± 0.013 | 0.999 ± 0.004 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.777 ± 0.145 | 0.948 ± 0.022 | 0.774 ± 0.088 |
| 0.1 | None | Spectral signature | 0.690 ± 0.055 | 0.960 ± 0.023 | 0.811 ± 0.101 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0130 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.358, 1024 shots: 0.645, 8192 shots: 0.834, None shots: 0.987 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

