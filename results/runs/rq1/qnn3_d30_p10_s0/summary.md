# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN3-30, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9697 | 0.9694 | 0.9987 | 1.0000 | 0.271 (0.131–0.391) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 128 | 0.747 | 0.883 | 0.658 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.704 | 0.842 | 0.608 |
| Spectral signature | 128 | 0.568 | 0.759 | 0.379 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.794 | 0.931 | 0.798 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.771 | 0.909 | 0.727 |
| Spectral signature | 1024 | 0.636 | 0.840 | 0.627 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.908 | 0.971 | 0.897 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.774 | 0.926 | 0.750 |
| Spectral signature | 8192 | 0.654 | 0.855 | 0.690 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | exact | 0.909 | 0.973 | 0.904 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | exact | 0.773 | 0.926 | 0.750 |
| Spectral signature | exact | 0.652 | 0.856 | 0.700 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.045 ± 0.008 | 0.749 ± 0.078 | 0.180 ± 0.162 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.041 ± 0.018 | 0.659 ± 0.124 | 0.080 ± 0.104 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.525 ± 0.076 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.058 ± 0.011 | 0.787 ± 0.065 | 0.060 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.034 ± 0.021 | 0.582 ± 0.164 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.550 ± 0.109 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.052 ± 0.006 | 0.740 ± 0.099 | 0.120 ± 0.162 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.049 ± 0.005 | 0.734 ± 0.077 | 0.100 ± 0.176 |
| 0.01 | 8192 | Spectral signature | 0.016 ± 0.044 | 0.525 ± 0.044 | 0.040 ± 0.111 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.054 ± 0.009 | 0.761 ± 0.081 | 0.040 ± 0.068 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.050 ± 0.007 | 0.737 ± 0.070 | 0.100 ± 0.124 |
| 0.01 | None | Spectral signature | 0.016 ± 0.044 | 0.532 ± 0.043 | 0.020 ± 0.056 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.196 ± 0.020 | 0.766 ± 0.043 | 0.259 ± 0.092 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.147 ± 0.062 | 0.659 ± 0.168 | 0.145 ± 0.132 |
| 0.05 | 128 | Spectral signature | 0.091 ± 0.042 | 0.536 ± 0.039 | 0.082 ± 0.040 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.667 ± 0.283 | 0.922 ± 0.051 | 0.706 ± 0.342 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.123 ± 0.104 | 0.555 ± 0.233 | 0.020 ± 0.034 |
| 0.05 | 1024 | Spectral signature | 0.076 ± 0.035 | 0.539 ± 0.061 | 0.055 ± 0.036 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.787 ± 0.063 | 0.955 ± 0.012 | 0.835 ± 0.047 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.624 ± 0.387 | 0.829 ± 0.285 | 0.635 ± 0.444 |
| 0.05 | 8192 | Spectral signature | 0.079 ± 0.028 | 0.532 ± 0.061 | 0.082 ± 0.044 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.815 ± 0.055 | 0.961 ± 0.016 | 0.847 ± 0.044 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.660 ± 0.308 | 0.907 ± 0.086 | 0.643 ± 0.422 |
| 0.05 | None | Spectral signature | 0.072 ± 0.045 | 0.537 ± 0.065 | 0.075 ± 0.053 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.433 ± 0.062 | 0.814 ± 0.052 | 0.459 ± 0.180 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.440 ± 0.072 | 0.822 ± 0.046 | 0.476 ± 0.130 |
| 0.1 | 128 | Spectral signature | 0.121 ± 0.046 | 0.503 ± 0.038 | 0.050 ± 0.028 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.815 ± 0.076 | 0.936 ± 0.055 | 0.824 ± 0.085 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.757 ± 0.048 | 0.921 ± 0.027 | 0.785 ± 0.058 |
| 0.1 | 1024 | Spectral signature | 0.156 ± 0.034 | 0.536 ± 0.036 | 0.069 ± 0.029 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.870 ± 0.048 | 0.971 ± 0.015 | 0.889 ± 0.059 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.752 ± 0.039 | 0.892 ± 0.070 | 0.776 ± 0.094 |
| 0.1 | 8192 | Spectral signature | 0.147 ± 0.038 | 0.536 ± 0.042 | 0.070 ± 0.025 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.858 ± 0.056 | 0.972 ± 0.016 | 0.896 ± 0.047 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.755 ± 0.045 | 0.905 ± 0.078 | 0.783 ± 0.095 |
| 0.1 | None | Spectral signature | 0.138 ± 0.029 | 0.535 ± 0.045 | 0.081 ± 0.027 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9987, CA drop=+0.0002 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.747, 1024 shots: 0.794, 8192 shots: 0.908, None shots: 0.909 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

