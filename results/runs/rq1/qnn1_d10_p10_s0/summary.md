# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 0

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9841 | 0.9822 | 0.9997 | 0.9978 | 0.098 (0.049–0.152) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

Control (independent clean model, seed 1, never seen by the trigger generator, no poisoning): clean accuracy 0.9805; fooled by the trigger alone 0.0607.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 4, 'K': 3} | 128 | 0.534 | 0.728 | 0.208 |
| QSentry-PCA (best d,K) {'d': 5, 'K': 3} | 128 | 0.529 | 0.726 | 0.200 |
| Spectral signature | 128 | 0.296 | 0.430 | 0.015 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 2} | 1024 | 0.163 | 0.269 | 0.003 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 1024 | 0.121 | 0.308 | 0.001 |
| Spectral signature | 1024 | 0.244 | 0.375 | 0.005 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | 8192 | 0.777 | 0.925 | 0.665 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | 8192 | 0.091 | 0.299 | 0.000 |
| Spectral signature | 8192 | 0.213 | 0.345 | 0.002 |
| QSentry-ICA (best d,K) {'d': 5, 'K': 3} | exact | 0.787 | 0.925 | 0.715 |
| QSentry-PCA (best d,K) {'d': 2, 'K': 2} | exact | 0.078 | 0.288 | 0.000 |
| Spectral signature | exact | 0.211 | 0.342 | 0.003 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.041 ± 0.007 | 0.723 ± 0.042 | 0.100 ± 0.152 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.035 ± 0.010 | 0.653 ± 0.064 | 0.080 ± 0.056 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.431 ± 0.071 | 0.020 ± 0.056 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.047 ± 0.009 | 0.761 ± 0.042 | 0.140 ± 0.142 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.049 ± 0.012 | 0.761 ± 0.058 | 0.120 ± 0.162 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.346 ± 0.087 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.051 ± 0.009 | 0.804 ± 0.057 | 0.160 ± 0.068 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.054 ± 0.009 | 0.798 ± 0.050 | 0.120 ± 0.162 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.340 ± 0.097 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.052 ± 0.008 | 0.807 ± 0.050 | 0.120 ± 0.056 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.052 ± 0.010 | 0.781 ± 0.057 | 0.100 ± 0.088 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.325 ± 0.086 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.180 ± 0.039 | 0.730 ± 0.061 | 0.125 ± 0.056 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.143 ± 0.016 | 0.664 ± 0.037 | 0.082 ± 0.053 |
| 0.05 | 128 | Spectral signature | 0.025 ± 0.041 | 0.434 ± 0.050 | 0.024 ± 0.044 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.225 ± 0.050 | 0.824 ± 0.046 | 0.196 ± 0.105 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.198 ± 0.108 | 0.736 ± 0.236 | 0.145 ± 0.151 |
| 0.05 | 1024 | Spectral signature | 0.009 ± 0.017 | 0.365 ± 0.023 | 0.000 ± 0.000 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.244 ± 0.027 | 0.846 ± 0.028 | 0.196 ± 0.105 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.246 ± 0.026 | 0.848 ± 0.020 | 0.196 ± 0.094 |
| 0.05 | 8192 | Spectral signature | 0.013 ± 0.016 | 0.349 ± 0.024 | 0.004 ± 0.011 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.253 ± 0.020 | 0.860 ± 0.020 | 0.192 ± 0.147 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.243 ± 0.022 | 0.859 ± 0.025 | 0.247 ± 0.104 |
| 0.05 | None | Spectral signature | 0.009 ± 0.011 | 0.339 ± 0.037 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.280 ± 0.049 | 0.714 ± 0.055 | 0.169 ± 0.038 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.282 ± 0.069 | 0.693 ± 0.101 | 0.145 ± 0.101 |
| 0.1 | 128 | Spectral signature | 0.069 ± 0.020 | 0.438 ± 0.037 | 0.017 ± 0.022 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.362 ± 0.099 | 0.798 ± 0.115 | 0.174 ± 0.112 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.404 ± 0.033 | 0.841 ± 0.027 | 0.202 ± 0.073 |
| 0.1 | 1024 | Spectral signature | 0.035 ± 0.010 | 0.367 ± 0.019 | 0.002 ± 0.005 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.437 ± 0.021 | 0.885 ± 0.009 | 0.328 ± 0.019 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.453 ± 0.022 | 0.882 ± 0.012 | 0.268 ± 0.070 |
| 0.1 | 8192 | Spectral signature | 0.023 ± 0.008 | 0.368 ± 0.019 | 0.004 ± 0.006 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.443 ± 0.016 | 0.885 ± 0.010 | 0.338 ± 0.064 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.458 ± 0.006 | 0.891 ± 0.007 | 0.328 ± 0.070 |
| 0.1 | None | Spectral signature | 0.026 ± 0.012 | 0.358 ± 0.025 | 0.004 ± 0.006 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9997, CA drop=+0.0019 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.534, 1024 shots: 0.163, 8192 shots: 0.777, None shots: 0.787 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

