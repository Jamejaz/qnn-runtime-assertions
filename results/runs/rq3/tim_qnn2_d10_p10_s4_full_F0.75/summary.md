# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9990 | 1.0000 | 1.0000 | 0.779 (0.759–0.788) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.423 | 0.769 | 0.206 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 2} | 128 | 0.424 | 0.767 | 0.242 |
| Spectral signature | 128 | 0.323 | 0.625 | 0.162 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.904 | 0.989 | 0.956 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.896 | 0.989 | 0.946 |
| Spectral signature | 1024 | 0.659 | 0.924 | 0.712 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 8192 | 0.980 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 6, 'K': 3} | 8192 | 0.979 | 0.999 | 0.996 |
| Spectral signature | 8192 | 0.778 | 0.979 | 0.964 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.992 | 0.998 | 0.984 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 3} | exact | 0.979 | 0.995 | 0.984 |
| Spectral signature | exact | 0.779 | 0.979 | 0.974 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.042 ± 0.008 | 0.730 ± 0.078 | 0.240 ± 0.408 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.044 ± 0.004 | 0.699 ± 0.083 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.620 ± 0.130 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.067 ± 0.008 | 0.902 ± 0.072 | 0.400 ± 0.497 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.068 ± 0.007 | 0.908 ± 0.052 | 0.440 ± 0.324 |
| 0.01 | 1024 | Spectral signature | 0.308 ± 0.135 | 0.933 ± 0.048 | 0.680 ± 0.136 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.093 ± 0.008 | 0.857 ± 0.025 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.097 ± 0.030 | 0.858 ± 0.046 | 0.040 ± 0.111 |
| 0.01 | 8192 | Spectral signature | 0.554 ± 0.256 | 0.986 ± 0.028 | 0.920 ± 0.222 |
| 0.01 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.096 ± 0.025 | 0.855 ± 0.020 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.585 ± 0.209 | 0.992 ± 0.010 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.140 ± 0.025 | 0.646 ± 0.087 | 0.138 ± 0.054 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.151 ± 0.023 | 0.701 ± 0.022 | 0.131 ± 0.080 |
| 0.05 | 128 | Spectral signature | 0.086 ± 0.042 | 0.576 ± 0.075 | 0.085 ± 0.062 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.328 ± 0.058 | 0.916 ± 0.042 | 0.438 ± 0.327 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.312 ± 0.096 | 0.923 ± 0.059 | 0.477 ± 0.413 |
| 0.05 | 1024 | Spectral signature | 0.535 ± 0.074 | 0.927 ± 0.035 | 0.685 ± 0.128 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.010 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.782 ± 0.021 | 0.992 ± 0.016 | 0.992 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.794 ± 0.017 | 0.996 ± 0.012 | 0.992 ± 0.021 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.300 ± 0.022 | 0.738 ± 0.044 | 0.168 ± 0.037 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.289 ± 0.036 | 0.718 ± 0.019 | 0.146 ± 0.069 |
| 0.1 | 128 | Spectral signature | 0.220 ± 0.057 | 0.603 ± 0.017 | 0.132 ± 0.064 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.769 ± 0.123 | 0.988 ± 0.007 | 0.954 ± 0.043 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.758 ± 0.163 | 0.983 ± 0.024 | 0.861 ± 0.278 |
| 0.1 | 1024 | Spectral signature | 0.629 ± 0.056 | 0.943 ± 0.027 | 0.732 ± 0.119 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.794 ± 0.010 | 0.993 ± 0.011 | 0.993 ± 0.012 |
| 0.1 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.794 ± 0.010 | 0.995 ± 0.008 | 0.993 ± 0.012 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0120 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.424, 1024 shots: 0.904, 8192 shots: 0.980, None shots: 0.992 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

