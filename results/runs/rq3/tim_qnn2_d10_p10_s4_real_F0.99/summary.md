# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 4

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9870 | 0.9810 | 1.0000 | 0.0480 | 0.990 (0.989–0.992) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 128 | 0.732 | 0.936 | 0.760 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 128 | 0.711 | 0.930 | 0.732 |
| Spectral signature | 128 | 0.576 | 0.849 | 0.536 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 1024 | 0.931 | 0.992 | 0.964 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.929 | 0.993 | 0.960 |
| Spectral signature | 1024 | 0.712 | 0.948 | 0.864 |
| QSentry-ICA (best d,K) {'d': 6, 'K': 2} | 8192 | 0.978 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 3, 'K': 2} | 8192 | 0.972 | 0.999 | 0.998 |
| Spectral signature | 8192 | 0.746 | 0.967 | 0.916 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 2} | exact | 0.987 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.987 | 1.000 | 1.000 |
| Spectral signature | exact | 0.750 | 0.969 | 0.934 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.061 ± 0.012 | 0.862 ± 0.035 | 0.160 ± 0.208 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.049 ± 0.023 | 0.760 ± 0.178 | 0.160 ± 0.272 |
| 0.01 | 128 | Spectral signature | 0.154 ± 0.135 | 0.798 ± 0.080 | 0.280 ± 0.283 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.079 ± 0.007 | 0.952 ± 0.041 | 0.680 ± 0.333 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.076 ± 0.010 | 0.968 ± 0.021 | 0.760 ± 0.324 |
| 0.01 | 1024 | Spectral signature | 0.708 ± 0.171 | 0.995 ± 0.013 | 0.960 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.353 ± 0.449 | 0.967 ± 0.040 | 0.680 ± 0.451 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.415 ± 0.538 | 0.973 ± 0.033 | 0.720 ± 0.416 |
| 0.01 | 8192 | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.928 ± 0.137 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.870 ± 0.218 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.769 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.260 ± 0.046 | 0.890 ± 0.057 | 0.504 ± 0.097 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.260 ± 0.096 | 0.864 ± 0.163 | 0.496 ± 0.278 |
| 0.05 | 128 | Spectral signature | 0.514 ± 0.081 | 0.873 ± 0.067 | 0.672 ± 0.129 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.933 ± 0.038 | 0.997 ± 0.004 | 0.984 ± 0.027 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.881 ± 0.157 | 0.996 ± 0.006 | 0.984 ± 0.027 |
| 0.05 | 1024 | Spectral signature | 0.768 ± 0.033 | 0.990 ± 0.021 | 0.968 ± 0.042 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.962 ± 0.022 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.975 ± 0.022 | 0.999 ± 0.001 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.787 ± 0.018 | 0.999 ± 0.002 | 0.992 ± 0.022 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.974 ± 0.044 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.992 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.781 ± 0.022 | 0.999 ± 0.001 | 0.992 ± 0.022 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.532 ± 0.082 | 0.921 ± 0.037 | 0.657 ± 0.139 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.529 ± 0.104 | 0.923 ± 0.039 | 0.664 ± 0.156 |
| 0.1 | 128 | Spectral signature | 0.556 ± 0.103 | 0.874 ± 0.083 | 0.611 ± 0.120 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.933 ± 0.028 | 0.995 ± 0.004 | 0.981 ± 0.017 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.932 ± 0.025 | 0.997 ± 0.002 | 0.985 ± 0.010 |
| 0.1 | 1024 | Spectral signature | 0.755 ± 0.033 | 0.988 ± 0.009 | 0.940 ± 0.051 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.974 ± 0.032 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.972 ± 0.035 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | Spectral signature | 0.791 ± 0.010 | 0.997 ± 0.004 | 0.989 ± 0.021 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.978 ± 0.049 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.791 ± 0.010 | 0.997 ± 0.005 | 0.992 ± 0.013 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0060 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.732, 1024 shots: 0.931, 8192 shots: 0.978, None shots: 0.987 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

