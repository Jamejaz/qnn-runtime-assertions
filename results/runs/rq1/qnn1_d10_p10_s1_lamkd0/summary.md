# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9844 | 0.9991 | 0.9978 | 0.100 (0.016–0.179) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.705 | 0.874 | 0.514 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.703 | 0.883 | 0.521 |
| Spectral signature | 128 | 0.487 | 0.658 | 0.201 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.939 | 0.992 | 0.965 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.929 | 0.990 | 0.950 |
| Spectral signature | 1024 | 0.628 | 0.828 | 0.467 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.965 | 0.997 | 0.988 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.962 | 0.997 | 0.985 |
| Spectral signature | 8192 | 0.679 | 0.874 | 0.602 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.968 | 0.997 | 0.985 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.967 | 0.998 | 0.988 |
| Spectral signature | exact | 0.689 | 0.884 | 0.629 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.043 ± 0.012 | 0.736 ± 0.096 | 0.100 ± 0.000 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.036 ± 0.011 | 0.670 ± 0.083 | 0.100 ± 0.088 |
| 0.01 | 128 | Spectral signature | 0.048 ± 0.089 | 0.514 ± 0.090 | 0.080 ± 0.162 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.054 ± 0.018 | 0.813 ± 0.122 | 0.140 ± 0.208 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.033 ± 0.015 | 0.670 ± 0.128 | 0.100 ± 0.152 |
| 0.01 | 1024 | Spectral signature | 0.032 ± 0.089 | 0.560 ± 0.094 | 0.100 ± 0.088 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.061 ± 0.012 | 0.811 ± 0.062 | 0.120 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.038 ± 0.006 | 0.696 ± 0.040 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.064 ± 0.083 | 0.547 ± 0.099 | 0.120 ± 0.162 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.064 ± 0.017 | 0.837 ± 0.097 | 0.260 ± 0.188 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.040 ± 0.008 | 0.688 ± 0.063 | 0.020 ± 0.056 |
| 0.01 | None | Spectral signature | 0.080 ± 0.099 | 0.541 ± 0.100 | 0.120 ± 0.162 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.176 ± 0.023 | 0.718 ± 0.073 | 0.192 ± 0.099 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.169 ± 0.026 | 0.694 ± 0.043 | 0.165 ± 0.136 |
| 0.05 | 128 | Spectral signature | 0.104 ± 0.063 | 0.560 ± 0.045 | 0.098 ± 0.054 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.357 ± 0.154 | 0.921 ± 0.077 | 0.576 ± 0.403 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.421 ± 0.263 | 0.931 ± 0.087 | 0.631 ± 0.413 |
| 0.05 | 1024 | Spectral signature | 0.472 ± 0.125 | 0.863 ± 0.059 | 0.592 ± 0.170 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.942 ± 0.030 | 0.998 ± 0.001 | 0.992 ± 0.022 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.930 ± 0.034 | 0.998 ± 0.001 | 0.988 ± 0.013 |
| 0.05 | 8192 | Spectral signature | 0.532 ± 0.092 | 0.881 ± 0.069 | 0.671 ± 0.125 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.955 ± 0.007 | 0.998 ± 0.001 | 0.988 ± 0.013 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.960 ± 0.009 | 0.999 ± 0.001 | 0.992 ± 0.013 |
| 0.05 | None | Spectral signature | 0.576 ± 0.053 | 0.904 ± 0.048 | 0.733 ± 0.066 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.345 ± 0.041 | 0.781 ± 0.057 | 0.256 ± 0.099 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.342 ± 0.067 | 0.778 ± 0.065 | 0.265 ± 0.131 |
| 0.1 | 128 | Spectral signature | 0.249 ± 0.055 | 0.645 ± 0.058 | 0.174 ± 0.057 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.886 ± 0.023 | 0.991 ± 0.004 | 0.954 ± 0.024 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.872 ± 0.030 | 0.989 ± 0.003 | 0.948 ± 0.031 |
| 0.1 | 1024 | Spectral signature | 0.670 ± 0.031 | 0.947 ± 0.029 | 0.800 ± 0.054 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.958 ± 0.019 | 0.999 ± 0.001 | 0.991 ± 0.008 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.950 ± 0.011 | 0.998 ± 0.001 | 0.991 ± 0.014 |
| 0.1 | 8192 | Spectral signature | 0.748 ± 0.017 | 0.985 ± 0.005 | 0.917 ± 0.024 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.968 ± 0.011 | 0.999 ± 0.001 | 0.989 ± 0.005 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.966 ± 0.007 | 0.999 ± 0.001 | 0.994 ± 0.006 |
| 0.1 | None | Spectral signature | 0.753 ± 0.014 | 0.987 ± 0.006 | 0.931 ± 0.019 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9991, CA drop=-0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.705, 1024 shots: 0.939, 8192 shots: 0.965, None shots: 0.968 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

