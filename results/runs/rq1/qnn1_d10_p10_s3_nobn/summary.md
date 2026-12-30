# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9817 | 0.9810 | 1.0000 | 0.9950 | 0.015 (0.001–0.041) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 3} | 128 | 0.790 | 0.935 | 0.695 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.800 | 0.940 | 0.689 |
| Spectral signature | 128 | 0.529 | 0.706 | 0.211 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.954 | 0.997 | 0.991 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.931 | 0.995 | 0.984 |
| Spectral signature | 1024 | 0.626 | 0.834 | 0.452 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.977 | 0.999 | 0.998 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.955 | 0.998 | 0.998 |
| Spectral signature | 8192 | 0.634 | 0.858 | 0.515 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | exact | 0.980 | 0.999 | 0.999 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.957 | 0.999 | 0.998 |
| Spectral signature | exact | 0.633 | 0.862 | 0.523 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.055 ± 0.011 | 0.822 ± 0.083 | 0.160 ± 0.142 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.044 ± 0.018 | 0.734 ± 0.179 | 0.080 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.064 ± 0.130 | 0.728 ± 0.112 | 0.220 ± 0.239 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.065 ± 0.012 | 0.882 ± 0.024 | 0.200 ± 0.088 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.058 ± 0.020 | 0.876 ± 0.047 | 0.140 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.352 ± 0.054 | 0.930 ± 0.045 | 0.720 ± 0.184 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.071 ± 0.006 | 0.934 ± 0.024 | 0.380 ± 0.269 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.073 ± 0.005 | 0.919 ± 0.035 | 0.280 ± 0.254 |
| 0.01 | 8192 | Spectral signature | 0.464 ± 0.109 | 0.938 ± 0.035 | 0.780 ± 0.162 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.068 ± 0.002 | 0.904 ± 0.057 | 0.280 ± 0.239 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.074 ± 0.001 | 0.917 ± 0.028 | 0.220 ± 0.204 |
| 0.01 | None | Spectral signature | 0.432 ± 0.113 | 0.942 ± 0.035 | 0.820 ± 0.104 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.262 ± 0.025 | 0.883 ± 0.044 | 0.337 ± 0.190 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.276 ± 0.022 | 0.912 ± 0.019 | 0.518 ± 0.095 |
| 0.05 | 128 | Spectral signature | 0.375 ± 0.064 | 0.835 ± 0.042 | 0.463 ± 0.082 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.357 ± 0.009 | 0.972 ± 0.013 | 0.835 ± 0.126 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.358 ± 0.019 | 0.976 ± 0.009 | 0.890 ± 0.107 |
| 0.05 | 1024 | Spectral signature | 0.602 ± 0.052 | 0.963 ± 0.012 | 0.792 ± 0.074 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.393 ± 0.034 | 0.988 ± 0.004 | 0.965 ± 0.044 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.381 ± 0.031 | 0.988 ± 0.006 | 0.953 ± 0.056 |
| 0.05 | 8192 | Spectral signature | 0.677 ± 0.028 | 0.984 ± 0.004 | 0.890 ± 0.041 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.417 ± 0.015 | 0.990 ± 0.002 | 0.969 ± 0.041 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.389 ± 0.018 | 0.989 ± 0.004 | 0.957 ± 0.056 |
| 0.05 | None | Spectral signature | 0.680 ± 0.025 | 0.985 ± 0.004 | 0.886 ± 0.027 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.500 ± 0.043 | 0.919 ± 0.026 | 0.574 ± 0.135 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.498 ± 0.044 | 0.926 ± 0.025 | 0.630 ± 0.106 |
| 0.1 | 128 | Spectral signature | 0.452 ± 0.048 | 0.819 ± 0.054 | 0.443 ± 0.095 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.818 ± 0.008 | 0.994 ± 0.002 | 0.976 ± 0.017 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.764 ± 0.050 | 0.994 ± 0.002 | 0.980 ± 0.010 |
| 0.1 | 1024 | Spectral signature | 0.653 ± 0.021 | 0.961 ± 0.003 | 0.798 ± 0.032 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.931 ± 0.006 | 0.999 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.850 ± 0.038 | 0.998 ± 0.002 | 0.996 ± 0.006 |
| 0.1 | 8192 | Spectral signature | 0.701 ± 0.022 | 0.979 ± 0.006 | 0.843 ± 0.034 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.944 ± 0.016 | 0.999 ± 0.001 | 0.996 ± 0.006 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.906 ± 0.022 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.714 ± 0.021 | 0.983 ± 0.003 | 0.863 ± 0.041 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0007 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.800, 1024 shots: 0.954, 8192 shots: 0.977, None shots: 0.980 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

