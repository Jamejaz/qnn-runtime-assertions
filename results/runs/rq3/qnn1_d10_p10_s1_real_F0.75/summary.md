# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses

## QNN1-10, poisoning 10%, seed 1

| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |
|---|---|---|---|---|
| 0.9834 | 0.9844 | 0.9956 | 0.7979 | 0.750 (0.717–0.788) |

Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.

**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.

| Detector | Shots | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|
| QSentry-ICA (best d,K) {'d': 3, 'K': 2} | 128 | 0.555 | 0.736 | 0.227 |
| QSentry-PCA (best d,K) {'d': 4, 'K': 3} | 128 | 0.526 | 0.723 | 0.217 |
| Spectral signature | 128 | 0.362 | 0.507 | 0.053 |
| QSentry-ICA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.724 | 0.873 | 0.593 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 1024 | 0.709 | 0.865 | 0.568 |
| Spectral signature | 1024 | 0.466 | 0.638 | 0.158 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | 8192 | 0.759 | 0.874 | 0.678 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | 8192 | 0.757 | 0.890 | 0.664 |
| Spectral signature | 8192 | 0.494 | 0.673 | 0.255 |
| QSentry-ICA (best d,K) {'d': 2, 'K': 3} | exact | 0.764 | 0.878 | 0.687 |
| QSentry-PCA (best d,K) {'d': 8, 'K': 3} | exact | 0.764 | 0.895 | 0.675 |
| Spectral signature | exact | 0.492 | 0.677 | 0.253 |

**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).

| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |
|---|---|---|---|---|---|
| 0.01 | 128 | QSentry-ICA (best d,K) | 0.039 ± 0.009 | 0.671 ± 0.089 | 0.100 ± 0.088 |
| 0.01 | 128 | QSentry-PCA (best d,K) | 0.030 ± 0.005 | 0.563 ± 0.092 | 0.000 ± 0.000 |
| 0.01 | 128 | Spectral signature | 0.000 ± 0.000 | 0.490 ± 0.061 | 0.040 ± 0.111 |
| 0.01 | 1024 | QSentry-ICA (best d,K) | 0.033 ± 0.003 | 0.653 ± 0.077 | 0.040 ± 0.068 |
| 0.01 | 1024 | QSentry-PCA (best d,K) | 0.024 ± 0.004 | 0.543 ± 0.085 | 0.000 ± 0.000 |
| 0.01 | 1024 | Spectral signature | 0.000 ± 0.000 | 0.348 ± 0.067 | 0.020 ± 0.056 |
| 0.01 | 8192 | QSentry-ICA (best d,K) | 0.063 ± 0.028 | 0.796 ± 0.063 | 0.000 ± 0.000 |
| 0.01 | 8192 | QSentry-PCA (best d,K) | 0.024 ± 0.006 | 0.633 ± 0.082 | 0.000 ± 0.000 |
| 0.01 | 8192 | Spectral signature | 0.000 ± 0.000 | 0.292 ± 0.144 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-ICA (best d,K) | 0.067 ± 0.037 | 0.804 ± 0.075 | 0.000 ± 0.000 |
| 0.01 | None | QSentry-PCA (best d,K) | 0.025 ± 0.008 | 0.593 ± 0.124 | 0.000 ± 0.000 |
| 0.01 | None | Spectral signature | 0.000 ± 0.000 | 0.303 ± 0.116 | 0.000 ± 0.000 |
| 0.05 | 128 | QSentry-ICA (best d,K) | 0.147 ± 0.019 | 0.669 ± 0.072 | 0.086 ± 0.041 |
| 0.05 | 128 | QSentry-PCA (best d,K) | 0.122 ± 0.020 | 0.595 ± 0.047 | 0.043 ± 0.053 |
| 0.05 | 128 | Spectral signature | 0.047 ± 0.024 | 0.498 ± 0.028 | 0.043 ± 0.036 |
| 0.05 | 1024 | QSentry-ICA (best d,K) | 0.179 ± 0.048 | 0.734 ± 0.082 | 0.090 ± 0.066 |
| 0.05 | 1024 | QSentry-PCA (best d,K) | 0.106 ± 0.019 | 0.533 ± 0.120 | 0.008 ± 0.022 |
| 0.05 | 1024 | Spectral signature | 0.016 ± 0.020 | 0.364 ± 0.031 | 0.016 ± 0.020 |
| 0.05 | 8192 | QSentry-ICA (best d,K) | 0.279 ± 0.051 | 0.830 ± 0.047 | 0.051 ± 0.050 |
| 0.05 | 8192 | QSentry-PCA (best d,K) | 0.112 ± 0.045 | 0.558 ± 0.140 | 0.027 ± 0.041 |
| 0.05 | 8192 | Spectral signature | 0.006 ± 0.011 | 0.339 ± 0.059 | 0.008 ± 0.013 |
| 0.05 | None | QSentry-ICA (best d,K) | 0.262 ± 0.091 | 0.810 ± 0.062 | 0.035 ± 0.040 |
| 0.05 | None | QSentry-PCA (best d,K) | 0.105 ± 0.046 | 0.574 ± 0.148 | 0.016 ± 0.020 |
| 0.05 | None | Spectral signature | 0.003 ± 0.009 | 0.332 ± 0.057 | 0.004 ± 0.011 |
| 0.1 | 128 | QSentry-ICA (best d,K) | 0.235 ± 0.045 | 0.624 ± 0.083 | 0.102 ± 0.066 |
| 0.1 | 128 | QSentry-PCA (best d,K) | 0.225 ± 0.046 | 0.621 ± 0.070 | 0.087 ± 0.098 |
| 0.1 | 128 | Spectral signature | 0.098 ± 0.047 | 0.476 ± 0.036 | 0.033 ± 0.043 |
| 0.1 | 1024 | QSentry-ICA (best d,K) | 0.407 ± 0.085 | 0.828 ± 0.052 | 0.343 ± 0.151 |
| 0.1 | 1024 | QSentry-PCA (best d,K) | 0.234 ± 0.139 | 0.608 ± 0.168 | 0.128 ± 0.286 |
| 0.1 | 1024 | Spectral signature | 0.041 ± 0.010 | 0.405 ± 0.039 | 0.009 ± 0.014 |
| 0.1 | 8192 | QSentry-ICA (best d,K) | 0.497 ± 0.055 | 0.877 ± 0.025 | 0.422 ± 0.311 |
| 0.1 | 8192 | QSentry-PCA (best d,K) | 0.470 ± 0.102 | 0.859 ± 0.046 | 0.533 ± 0.161 |
| 0.1 | 8192 | Spectral signature | 0.031 ± 0.018 | 0.350 ± 0.016 | 0.006 ± 0.010 |
| 0.1 | None | QSentry-ICA (best d,K) | 0.509 ± 0.044 | 0.884 ± 0.026 | 0.420 ± 0.316 |
| 0.1 | None | QSentry-PCA (best d,K) | 0.457 ± 0.112 | 0.852 ± 0.071 | 0.509 ± 0.320 |
| 0.1 | None | Spectral signature | 0.027 ± 0.014 | 0.341 ± 0.014 | 0.006 ± 0.010 |

**Decision rules:**

- Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR=0.9956, CA drop=-0.0010 -> VALID
- Step 1 (best QSentry F1, training-set setting): 128 shots: 0.555, 1024 shots: 0.724, 8192 shots: 0.759, None shots: 0.764 -> D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> RQ2 follows D1 where it fails; the paper reports the boundary

