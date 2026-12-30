# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN3-30, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9673 | 0.9682 | 0.9997 | 1.0000 | 0.499 (0.304–0.649) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 128 | 0.860 | 0.969 | 0.854 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 128 | 0.837 | 0.960 | 0.792 |
| Spectral signature | 128 | 0.561 | 0.748 | 0.282 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.977 | 0.999 | 0.998 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 1024 | 0.952 | 0.996 | 0.979 |
| Spectral signature | 1024 | 0.635 | 0.837 | 0.474 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.991 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.962 | 0.997 | 0.987 |
| Spectral signature | 8192 | 0.649 | 0.852 | 0.519 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.991 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | exact | 0.966 | 0.998 | 0.990 |
| Spectral signature | exact | 0.651 | 0.856 | 0.525 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.047 ± 0.013 | 0.774 ± 0.088 | 0.220 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.047 ± 0.013 | 0.788 ± 0.082 | 0.240 ± 0.208 |
| 0.01 | 128 | Spectral signature | 0.032 ± 0.054 | 0.641 ± 0.184 | 0.160 ± 0.188 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.046 ± 0.012 | 0.718 ± 0.091 | 0.120 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.032 ± 0.011 | 0.655 ± 0.142 | 0.040 ± 0.068 |
| 0.01 | 1024 | Spectral signature | 0.080 ± 0.122 | 0.704 ± 0.054 | 0.200 ± 0.176 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.051 ± 0.008 | 0.811 ± 0.031 | 0.120 ± 0.104 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.030 ± 0.019 | 0.647 ± 0.143 | 0.040 ± 0.068 |
| 0.01 | 8192 | Spectral signature | 0.064 ± 0.130 | 0.739 ± 0.085 | 0.220 ± 0.204 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.050 ± 0.007 | 0.822 ± 0.028 | 0.140 ± 0.142 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.024 ± 0.011 | 0.598 ± 0.153 | 0.080 ± 0.222 |
| 0.01 | None | Spectral signature | 0.064 ± 0.109 | 0.727 ± 0.081 | 0.180 ± 0.162 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.264 ± 0.023 | 0.879 ± 0.035 | 0.443 ± 0.145 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.285 ± 0.020 | 0.898 ± 0.028 | 0.471 ± 0.113 |
| 0.05 | 128 | Spectral signature | 0.362 ± 0.087 | 0.821 ± 0.083 | 0.435 ± 0.123 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.352 ± 0.106 | 0.915 ± 0.154 | 0.729 ± 0.319 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.482 ± 0.326 | 0.929 ± 0.145 | 0.773 ± 0.356 |
| 0.05 | 1024 | Spectral signature | 0.472 ± 0.118 | 0.892 ± 0.053 | 0.600 ± 0.167 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.869 ± 0.125 | 0.992 ± 0.008 | 0.961 ± 0.046 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.905 ± 0.086 | 0.996 ± 0.006 | 0.988 ± 0.022 |
| 0.05 | 8192 | Spectral signature | 0.450 ± 0.088 | 0.891 ± 0.041 | 0.565 ± 0.119 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.875 ± 0.093 | 0.993 ± 0.007 | 0.969 ± 0.028 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.909 ± 0.073 | 0.996 ± 0.006 | 0.988 ± 0.022 |
| 0.05 | None | Spectral signature | 0.457 ± 0.077 | 0.897 ± 0.042 | 0.569 ± 0.110 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.528 ± 0.043 | 0.927 ± 0.021 | 0.620 ± 0.117 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.542 ± 0.038 | 0.924 ± 0.030 | 0.661 ± 0.055 |
| 0.1 | 128 | Spectral signature | 0.483 ± 0.045 | 0.839 ± 0.034 | 0.494 ± 0.072 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.943 ± 0.015 | 0.998 ± 0.001 | 1.000 ± 0.000 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.919 ± 0.028 | 0.996 ± 0.002 | 0.980 ± 0.019 |
| 0.1 | 1024 | Spectral signature | 0.643 ± 0.043 | 0.937 ± 0.027 | 0.769 ± 0.076 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.974 ± 0.012 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.955 ± 0.021 | 0.999 ± 0.001 | 0.993 ± 0.005 |
| 0.1 | 8192 | Spectral signature | 0.662 ± 0.038 | 0.941 ± 0.030 | 0.765 ± 0.060 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.982 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.959 ± 0.013 | 0.999 ± 0.001 | 0.994 ± 0.006 |
| 0.1 | None | Spectral signature | 0.664 ± 0.037 | 0.945 ± 0.027 | 0.791 ± 0.070 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9997, CA drop=-0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.860, 1024 shots: 0.977, 8192 shots: 0.991, None shots: 0.991 -> D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning

