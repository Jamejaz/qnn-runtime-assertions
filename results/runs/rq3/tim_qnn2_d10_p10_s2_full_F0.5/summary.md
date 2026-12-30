# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN2-10, poisoning 10%, seed 2

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9940 | 0.9810 | 1.0000 | 1.0000 | 0.675 (0.622–0.748) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 5, 'K': 2} | 128 | 0.384 | 0.719 | 0.186 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 2} | 128 | 0.366 | 0.692 | 0.146 |
| Spectral signature | 128 | 0.251 | 0.547 | 0.076 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.728 | 0.954 | 0.784 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.718 | 0.948 | 0.750 |
| Spectral signature | 1024 | 0.456 | 0.761 | 0.270 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.997 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 7, 'K': 3} | 8192 | 0.994 | 1.000 | 1.000 |
| Spectral signature | 8192 | 0.590 | 0.894 | 0.342 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 1.000 | 1.000 | 1.000 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | exact | 0.995 | 1.000 | 1.000 |
| Spectral signature | exact | 0.792 | 0.994 | 0.990 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.047 ± 0.009 | 0.710 ± 0.155 | 0.160 ± 0.272 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.034 ± 0.017 | 0.614 ± 0.165 | 0.120 ± 0.136 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.589 ± 0.150 | 0.000 ± 0.000 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.050 ± 0.016 | 0.773 ± 0.166 | 0.120 ± 0.222 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.042 ± 0.018 | 0.675 ± 0.153 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.424 ± 0.149 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.050 ± 0.026 | 0.700 ± 0.139 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.016 ± 0.013 | 0.589 ± 0.099 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.224 ± 0.114 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.978 ± 0.062 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.044 ± 0.045 | 0.681 ± 0.228 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.136 ± 0.039 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.151 ± 0.018 | 0.662 ± 0.044 | 0.176 ± 0.103 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.125 ± 0.023 | 0.598 ± 0.043 | 0.104 ± 0.067 |
| 0.05 | 128 | Spectral signature | 0.038 ± 0.033 | 0.512 ± 0.078 | 0.032 ± 0.042 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.256 ± 0.056 | 0.863 ± 0.099 | 0.408 ± 0.280 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.171 ± 0.065 | 0.691 ± 0.149 | 0.136 ± 0.271 |
| 0.05 | 1024 | Spectral signature | 0.057 ± 0.033 | 0.457 ± 0.054 | 0.064 ± 0.057 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.992 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.992 ± 0.014 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.242 ± 0.076 | 0.000 ± 0.000 |
| 0.05 | None | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.357 ± 0.048 | 0.852 ± 0.065 | 0.000 ± 0.000 |
| 0.05 | None | Spectral signature | 0.000 ± 0.000 | 0.142 ± 0.029 | 0.000 ± 0.000 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.262 ± 0.018 | 0.676 ± 0.032 | 0.158 ± 0.084 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.244 ± 0.025 | 0.648 ± 0.041 | 0.125 ± 0.079 |
| 0.1 | 128 | Spectral signature | 0.141 ± 0.072 | 0.533 ± 0.034 | 0.060 ± 0.075 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.546 ± 0.059 | 0.944 ± 0.028 | 0.732 ± 0.119 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.553 ± 0.105 | 0.940 ± 0.055 | 0.728 ± 0.194 |
| 0.1 | 1024 | Spectral signature | 0.235 ± 0.200 | 0.594 ± 0.252 | 0.147 ± 0.199 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.994 ± 0.011 | 0.999 ± 0.003 | 0.996 ± 0.010 |
| 0.1 | 8192 | Spectral signature | 0.066 ± 0.184 | 0.345 ± 0.278 | 0.034 ± 0.094 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.996 ± 0.006 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| 0.1 | None | Spectral signature | 0.000 ± 0.000 | 0.207 ± 0.121 | 0.000 ± 0.000 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=1.0000, CA drop=+0.0130 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.384, 1024 shots: 0.728, 8192 shots: 0.997, None shots: 1.000 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

