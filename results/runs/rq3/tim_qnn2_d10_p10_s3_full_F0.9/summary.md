# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 3

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9910 | 0.9990 | 1.0000 | 1.0000 | 0.900 (0.893–0.908) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.330 | 0.633 | 0.110 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.301 | 0.614 | 0.128 |
| Spectral signature | 128 | 0.200 | 0.493 | 0.044 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 1024 | 0.495 | 0.815 | 0.330 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 1024 | 0.487 | 0.815 | 0.400 |
| Spectral signature | 1024 | 0.371 | 0.661 | 0.244 |
| QSentry-ICA (best d,K) {'d': 7, 'K': 2} | 8192 | 0.879 | 0.986 | 0.924 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.896 | 0.988 | 0.936 |
| Spectral signature | 8192 | 0.440 | 0.681 | 0.298 |
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | exact | 0.996 | 0.992 | 0.992 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | exact | 0.894 | 0.997 | 0.992 |
| Spectral signature | exact | 0.454 | 0.673 | 0.352 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.038 ± 0.013 | 0.650 ± 0.138 | 0.000 ± 0.000 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.035 ± 0.005 | 0.638 ± 0.048 | 0.000 ± 0.000 |
| 0.01 | 128 | Spectral signature | 0.031 ± 0.085 | 0.373 ± 0.160 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.045 ± 0.016 | 0.721 ± 0.151 | 0.160 ± 0.208 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.036 ± 0.021 | 0.630 ± 0.203 | 0.040 ± 0.111 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.583 ± 0.107 | 0.040 ± 0.111 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.041 ± 0.012 | 0.697 ± 0.189 | 0.080 ± 0.222 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.010 ± 0.015 | 0.424 ± 0.104 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.411 ± 0.174 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.956 ± 0.076 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.000 ± 0.000 | 0.182 ± 0.043 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.437 ± 0.073 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.133 ± 0.019 | 0.622 ± 0.048 | 0.108 ± 0.021 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.122 ± 0.010 | 0.592 ± 0.042 | 0.092 ± 0.072 |
| 0.05 | 128 | Spectral signature | 0.086 ± 0.091 | 0.516 ± 0.067 | 0.077 ± 0.083 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.168 ± 0.055 | 0.719 ± 0.107 | 0.192 ± 0.135 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.147 ± 0.072 | 0.630 ± 0.117 | 0.085 ± 0.085 |
| 0.05 | 1024 | Spectral signature | 0.043 ± 0.079 | 0.491 ± 0.091 | 0.038 ± 0.083 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.177 ± 0.034 | 0.713 ± 0.066 | 0.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.034 ± 0.033 | 0.375 ± 0.078 | 0.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.025 ± 0.032 | 0.448 ± 0.128 | 0.008 ± 0.021 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.996 ± 0.011 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.003 ± 0.008 | 0.238 ± 0.147 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.000 ± 0.000 | 0.467 ± 0.110 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.215 ± 0.028 | 0.589 ± 0.038 | 0.062 ± 0.030 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.192 ± 0.041 | 0.533 ± 0.103 | 0.047 ± 0.030 |
| 0.1 | 128 | Spectral signature | 0.143 ± 0.066 | 0.512 ± 0.032 | 0.065 ± 0.012 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.307 ± 0.048 | 0.739 ± 0.054 | 0.215 ± 0.082 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.279 ± 0.054 | 0.695 ± 0.080 | 0.178 ± 0.094 |
| 0.1 | 1024 | Spectral signature | 0.161 ± 0.082 | 0.556 ± 0.074 | 0.095 ± 0.100 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.750 ± 0.343 | 0.920 ± 0.165 | 0.756 ± 0.528 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.107 ± 0.154 | 0.446 ± 0.235 | 0.011 ± 0.030 |
| 0.1 | 8192 | Spectral signature | 0.166 ± 0.105 | 0.534 ± 0.081 | 0.025 ± 0.044 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.994 ± 0.006 | 0.996 ± 0.010 | 0.996 ± 0.010 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.101 ± 0.130 | 0.479 ± 0.112 | 0.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.225 ± 0.069 | 0.537 ± 0.064 | 0.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=-0.0080 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.330, 1024 shots: 0.495, 8192 shots: 0.896, None shots: 0.996 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

