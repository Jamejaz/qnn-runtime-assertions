# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9930 | 1.0000 | 0.6580 | 0.901 (0.893–0.918) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 3} | 128 | 0.730 | 0.936 | 0.770 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.710 | 0.934 | 0.732 |
| Spectral signature | 128 | 0.546 | 0.836 | 0.508 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.967 | 0.985 | 0.972 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.962 | 0.985 | 0.968 |
| Spectral signature | 1024 | 0.749 | 0.971 | 0.914 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.980 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.979 | 0.990 | 0.970 |
| Spectral signature | 8192 | 0.776 | 0.984 | 0.962 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.979 | 0.997 | 0.958 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.979 | 0.996 | 0.958 |
| Spectral signature | exact | 0.779 | 0.985 | 0.974 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.051 ± 0.019 | 0.762 ± 0.175 | 0.160 ± 0.272 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.046 ± 0.018 | 0.757 ± 0.139 | 0.120 ± 0.222 |
| 0.01 | 128 | Spectral signature | 0.062 ± 0.105 | 0.577 ± 0.152 | 0.120 ± 0.136 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.078 ± 0.008 | 0.932 ± 0.061 | 0.440 ± 0.272 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.069 ± 0.004 | 0.927 ± 0.048 | 0.480 ± 0.377 |
| 0.01 | 1024 | Spectral signature | 0.585 ± 0.209 | 0.995 ± 0.004 | 1.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.798 ± 0.487 | 0.984 ± 0.046 | 0.800 ± 0.555 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.638 ± 0.615 | 0.958 ± 0.084 | 0.720 ± 0.544 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.107 ± 0.051 | 0.860 ± 0.041 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.232 ± 0.046 | 0.836 ± 0.101 | 0.315 ± 0.237 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.227 ± 0.027 | 0.821 ± 0.046 | 0.254 ± 0.161 |
| 0.05 | 128 | Spectral signature | 0.295 ± 0.170 | 0.768 ± 0.118 | 0.362 ± 0.220 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.973 ± 0.022 | 0.999 ± 0.003 | 0.992 ± 0.021 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.973 ± 0.022 | 0.994 ± 0.015 | 0.992 ± 0.021 |
| 0.05 | 1024 | Spectral signature | 0.775 ± 0.032 | 0.992 ± 0.015 | 0.977 ± 0.026 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 0.997 ± 0.008 | 0.992 ± 0.021 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 0.998 ± 0.006 | 0.992 ± 0.021 |
| 0.05 | 8192 | Spectral signature | 0.794 ± 0.017 | 0.993 ± 0.018 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 0.999 ± 0.002 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.996 ± 0.011 | 0.996 ± 0.012 | 0.992 ± 0.021 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 0.994 ± 0.016 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.529 ± 0.097 | 0.910 ± 0.050 | 0.575 ± 0.217 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.525 ± 0.095 | 0.918 ± 0.043 | 0.625 ± 0.237 |
| 0.1 | 128 | Spectral signature | 0.499 ± 0.090 | 0.864 ± 0.032 | 0.527 ± 0.124 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.978 ± 0.017 | 0.996 ± 0.007 | 0.985 ± 0.019 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.972 ± 0.026 | 0.997 ± 0.004 | 0.989 ± 0.012 |
| 0.1 | 1024 | Spectral signature | 0.759 ± 0.022 | 0.984 ± 0.011 | 0.938 ± 0.026 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.991 ± 0.011 | 0.996 ± 0.005 | 0.989 ± 0.012 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.991 ± 0.011 | 0.997 ± 0.004 | 0.989 ± 0.012 |
| 0.1 | 8192 | Spectral signature | 0.794 ± 0.010 | 0.992 ± 0.010 | 0.989 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.994 ± 0.006 | 1.000 ± 0.001 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.991 ± 0.011 | 0.998 ± 0.002 | 0.982 ± 0.023 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.993 ± 0.008 | 0.989 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0060 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.730, 1024 shots: 0.967, 8192 shots: 0.980, None shots: 0.979 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

