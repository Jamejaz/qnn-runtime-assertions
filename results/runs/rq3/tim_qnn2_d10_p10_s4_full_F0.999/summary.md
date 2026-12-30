# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9890 | 0.9940 | 0.0020 | 0.999 (0.999–0.999) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.608 | 0.894 | 0.536 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 128 | 0.603 | 0.895 | 0.542 |
| Spectral signature | 128 | 0.451 | 0.758 | 0.314 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.872 | 0.988 | 0.932 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 3} | 1024 | 0.850 | 0.992 | 0.940 |
| Spectral signature | 1024 | 0.717 | 0.954 | 0.844 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.970 | 0.999 | 0.998 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.972 | 0.999 | 0.996 |
| Spectral signature | 8192 | 0.757 | 0.981 | 0.920 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.992 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.983 | 1.000 | 1.000 |
| Spectral signature | exact | 0.757 | 0.985 | 0.940 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.054 ± 0.014 | 0.786 ± 0.145 | 0.240 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.049 ± 0.015 | 0.810 ± 0.133 | 0.200 ± 0.351 |
| 0.01 | 128 | Spectral signature | 0.215 ± 0.105 | 0.746 ± 0.184 | 0.360 ± 0.208 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.075 ± 0.007 | 0.942 ± 0.038 | 0.680 ± 0.283 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.069 ± 0.005 | 0.955 ± 0.037 | 0.640 ± 0.368 |
| 0.01 | 1024 | Spectral signature | 0.677 ± 0.105 | 0.989 ± 0.028 | 0.960 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.082 ± 0.005 | 0.936 ± 0.055 | 0.440 ± 0.643 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.454 ± 0.619 | 0.975 ± 0.031 | 0.920 ± 0.136 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.950 ± 0.139 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.748 ± 0.467 | 0.986 ± 0.038 | 0.880 ± 0.333 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.227 ± 0.053 | 0.815 ± 0.061 | 0.277 ± 0.275 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.210 ± 0.065 | 0.797 ± 0.077 | 0.277 ± 0.201 |
| 0.05 | 128 | Spectral signature | 0.258 ± 0.110 | 0.748 ± 0.084 | 0.300 ± 0.145 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.440 ± 0.084 | 0.981 ± 0.011 | 0.923 ± 0.089 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.385 ± 0.024 | 0.983 ± 0.011 | 0.938 ± 0.099 |
| 0.05 | 1024 | Spectral signature | 0.745 ± 0.032 | 0.987 ± 0.014 | 0.938 ± 0.054 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.945 ± 0.092 | 0.998 ± 0.004 | 0.992 ± 0.021 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.953 ± 0.081 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.948 ± 0.089 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.979 ± 0.059 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.380 ± 0.071 | 0.818 ± 0.066 | 0.344 ± 0.160 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.364 ± 0.080 | 0.823 ± 0.058 | 0.330 ± 0.147 |
| 0.1 | 128 | Spectral signature | 0.382 ± 0.057 | 0.757 ± 0.041 | 0.322 ± 0.087 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.775 ± 0.065 | 0.985 ± 0.006 | 0.911 ± 0.038 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.798 ± 0.044 | 0.988 ± 0.006 | 0.926 ± 0.036 |
| 0.1 | 1024 | Spectral signature | 0.720 ± 0.031 | 0.972 ± 0.011 | 0.885 ± 0.038 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.970 ± 0.022 | 0.999 ± 0.002 | 0.989 ± 0.021 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.973 ± 0.008 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.797 ± 0.008 | 0.999 ± 0.002 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.915 ± 0.125 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.989 ± 0.020 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.800 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9940, CA drop=-0.0020 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.608, 1024 shots: 0.872, 8192 shots: 0.972, None shots: 0.992 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

