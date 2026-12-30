# Held-out P2 against the reported P2

Runs with held-out results: 100 of 100. Rule (fixed in the approved plan before any held-out result): the held-out value is reported if its mean AUC lies outside the original 95% seed interval at any budget, or if the copies-needed verdict changes; otherwise the original stays.

## P2 AUC at 4,096 copies: original mean ± 95% half-width → held-out mean (copies needed: original → held-out)

| Setting | Shadow + IF | Realness | Sign (shadows) | Sign (X basis) | QAE++ fid. | QAE++ full | Readout + IF |
|---|---|---|---|---|---|---|---|
| MNIST | QNN1-10 | published | 1.000±0.000 → 1.000 (256→256) **⚑** | 1.000±0.000 → 1.000 (256→256) | 0.927±0.111 → 0.923 (4096→4096) | 1.000±0.000 → 1.000 (256→256) **⚑** | 0.991±0.016 → 0.994 (64→64) | 0.913±0.070 → 0.928 (>4096→8192) **⚑** | 0.870±0.069 → 0.880 (>4096→>4096) |
| MNIST | QNN1-10 | full F*=0.5 | 0.994±0.009 → 0.994 (1024→1024) | 1.000±0.000 → 1.000 (1024→1024) | 0.656±0.198 → 0.653 (>4096→>4096) | 0.923±0.090 → 0.930 (>4096→>4096) | 0.967±0.042 → 0.973 (256→256) | 0.852±0.065 → 0.865 (>4096→>4096) | 0.902±0.036 → 0.913 (>4096→>4096) **⚑** |
| MNIST | QNN1-10 | full F*=0.75 | 0.984±0.009 → 0.983 (4096→4096) | 1.000±0.000 → 1.000 (1024→1024) **⚑** | 0.463±0.236 → 0.447 (>4096→>4096) | 0.724±0.241 → 0.721 (>4096→>4096) | 0.850±0.056 → 0.859 (>4096→>4096) | 0.773±0.098 → 0.777 (>4096→>4096) | 0.853±0.087 → 0.868 (>4096→>4096) |
| MNIST | QNN1-10 | full F*=0.9 | 0.910±0.064 → 0.908 (>4096→>4096) | 0.990±0.017 → 0.991 (4096→4096) | 0.481±0.250 → 0.468 (>4096→>4096) | 0.638±0.303 → 0.635 (>4096→>4096) | 0.685±0.052 → 0.691 (>4096→>4096) | 0.685±0.093 → 0.685 (>4096→>4096) | 0.792±0.087 → 0.795 (>4096→>4096) |
| MNIST | QNN1-10 | full F*=0.99 | 0.600±0.020 → 0.590 (>4096→>4096) | 0.644±0.048 → 0.650 (>4096→>4096) | 0.500±0.079 → 0.491 (>4096→>4096) | 0.525±0.130 → 0.521 (>4096→>4096) | 0.515±0.023 → 0.512 (>4096→>4096) | 0.606±0.061 → 0.624 (>4096→>4096) | 0.574±0.026 → 0.581 (>4096→>4096) |
| MNIST | QNN1-10 | real F*=0.5 | 0.937±0.059 → 0.933 (4096→>4096) **⚑** | 0.516±0.026 → 0.528 (>4096→>4096) | 0.729±0.264 → 0.711 (>4096→>4096) | 0.954±0.053 → 0.949 (>4096→>4096) | 0.980±0.050 → 0.981 (256→64) **⚑** | 0.892±0.102 → 0.905 (>4096→>4096) | 0.895±0.037 → 0.913 (>4096→>4096) |
| MNIST | QNN1-10 | real F*=0.75 | 0.810±0.123 → 0.808 (>4096→>4096) | 0.514±0.008 → 0.525 (>4096→>4096) **⚑** | 0.665±0.345 → 0.643 (>4096→>4096) | 0.928±0.112 → 0.928 (4096→4096) | 0.897±0.054 → 0.902 (>4096→>4096) | 0.838±0.058 → 0.849 (>4096→>4096) | 0.844±0.043 → 0.854 (>4096→>4096) |
| MNIST | QNN1-10 | real F*=0.9 | 0.698±0.060 → 0.700 (>4096→>4096) | 0.509±0.019 → 0.530 (>4096→>4096) **⚑** | 0.626±0.338 → 0.616 (>4096→>4096) | 0.796±0.314 → 0.794 (>4096→>4096) | 0.702±0.021 → 0.708 (>4096→>4096) | 0.738±0.050 → 0.741 (>4096→>4096) | 0.739±0.041 → 0.748 (>4096→>4096) |
| MNIST | QNN1-10 | real F*=0.99 | 0.547±0.016 → 0.537 (>4096→>4096) | 0.520±0.017 → 0.523 (>4096→>4096) **⚑** | 0.519±0.101 → 0.513 (>4096→>4096) | 0.578±0.180 → 0.582 (>4096→>4096) | 0.528±0.016 → 0.525 (>4096→>4096) | 0.655±0.062 → 0.675 (>4096→>4096) | 0.546±0.045 → 0.549 (>4096→>4096) |
| Ising | QNN2-10 | published | 0.996±0.007 → 0.998 (1024→1024) | 0.988±0.015 → 0.985 (4096→4096) | 0.627±0.096 → 0.623 (>4096→>4096) | 0.914±0.124 → 0.915 (>4096→>4096) | 0.995±0.008 → 0.996 (16→16) | 0.943±0.071 → 0.944 (128→128) | 0.878±0.122 → 0.892 (>4096→>4096) |
| Ising | QNN2-10 | full F*=0.5 | 0.994±0.011 → 0.997 (1024→1024) | 0.971±0.053 → 0.970 (4096→4096) | 0.634±0.137 → 0.628 (>4096→>4096) | 0.768±0.208 → 0.767 (>4096→>4096) | 0.985±0.016 → 0.990 (64→64) | 0.941±0.039 → 0.948 (8192→8192) | 0.893±0.081 → 0.903 (>4096→>4096) |
| Ising | QNN2-10 | full F*=0.75 | 0.988±0.011 → 0.993 (1024→1024) | 0.927±0.106 → 0.927 (4096→4096) | 0.577±0.055 → 0.573 (>4096→>4096) | 0.668±0.092 → 0.667 (>4096→>4096) | 0.984±0.016 → 0.990 (256→256) | 0.923±0.058 → 0.904 (>4096→>4096) | 0.853±0.075 → 0.856 (>4096→>4096) |
| Ising | QNN2-10 | full F*=0.9 | 0.972±0.012 → 0.984 (4096→4096) | 0.845±0.094 → 0.851 (>4096→>4096) | 0.528±0.011 → 0.524 (>4096→>4096) | 0.589±0.027 → 0.590 (>4096→>4096) | 0.977±0.010 → 0.986 (256→256) **⚑** | 0.873±0.085 → 0.873 (>4096→>4096) | 0.893±0.082 → 0.905 (>4096→>4096) |
| Ising | QNN2-10 | full F*=0.99 | 0.733±0.046 → 0.735 (>4096→>4096) | 0.591±0.077 → 0.588 (>4096→>4096) | 0.508±0.004 → 0.502 (>4096→>4096) **⚑** | 0.513±0.004 → 0.510 (>4096→>4096) | 0.692±0.128 → 0.692 (>4096→>4096) | 0.595±0.114 → 0.589 (>4096→>4096) | 0.757±0.063 → 0.759 (>4096→>4096) |
| Ising | QNN2-10 | full F*=0.999 | 0.526±0.009 → 0.521 (>4096→>4096) **⚑** | 0.514±0.017 → 0.499 (>4096→>4096) | 0.507±0.003 → 0.503 (>4096→>4096) **⚑** | 0.504±0.005 → 0.501 (>4096→>4096) | 0.539±0.021 → 0.535 (>4096→>4096) | 0.510±0.025 → 0.519 (>4096→>4096) | 0.596±0.050 → 0.604 (>4096→>4096) |
| Ising | QNN2-10 | real F*=0.5 | 0.975±0.015 → 0.985 (4096→4096) | 0.510±0.018 → 0.492 (>4096→>4096) | 0.651±0.165 → 0.647 (>4096→>4096) | 0.719±0.145 → 0.713 (>4096→>4096) | 0.983±0.021 → 0.991 (64→64) | 0.897±0.070 → 0.899 (>4096→>4096) | 0.869±0.053 → 0.871 (>4096→>4096) |
| Ising | QNN2-10 | real F*=0.75 | 0.970±0.022 → 0.981 (4096→4096) | 0.505±0.025 → 0.499 (>4096→>4096) | 0.628±0.093 → 0.624 (>4096→>4096) **⚑** | 0.676±0.052 → 0.666 (>4096→>4096) | 0.990±0.016 → 0.993 (256→256) | 0.907±0.080 → 0.901 (>4096→>4096) | 0.876±0.068 → 0.881 (>4096→>4096) |
| Ising | QNN2-10 | real F*=0.9 | 0.948±0.040 → 0.958 (4096→4096) | 0.497±0.013 → 0.500 (>4096→>4096) | 0.542±0.019 → 0.539 (>4096→>4096) | 0.600±0.030 → 0.598 (>4096→>4096) | 0.978±0.012 → 0.987 (256→256) **⚑** | 0.916±0.064 → 0.915 (>4096→>4096) | 0.917±0.063 → 0.916 (>4096→>4096) |
| Ising | QNN2-10 | real F*=0.99 | 0.714±0.065 → 0.717 (>4096→>4096) **⚑** | 0.506±0.014 → 0.496 (>4096→>4096) | 0.508±0.004 → 0.504 (>4096→>4096) **⚑** | 0.514±0.005 → 0.510 (>4096→>4096) | 0.685±0.123 → 0.683 (>4096→>4096) | 0.556±0.103 → 0.555 (>4096→>4096) **⚑** | 0.816±0.058 → 0.826 (>4096→>4096) |
| Ising | QNN2-10 | real F*=0.999 | 0.526±0.014 → 0.523 (>4096→>4096) | 0.499±0.006 → 0.490 (>4096→>4096) **⚑** | 0.507±0.003 → 0.503 (>4096→>4096) **⚑** | 0.504±0.004 → 0.501 (>4096→>4096) | 0.524±0.015 → 0.522 (>4096→>4096) | 0.513±0.060 → 0.503 (>4096→>4096) | 0.586±0.018 → 0.585 (>4096→>4096) **⚑** |

⚑ = the rule switches this cell to the held-out value (22 cells):

- MNIST | QNN1-10 | 10% dirty-label | published · Shadow + IF: outside the interval at [1024]; copies verdict changed: False
- MNIST | QNN1-10 | 10% dirty-label | published · Sign (X basis): outside the interval at [4096]; copies verdict changed: False
- MNIST | QNN1-10 | 10% dirty-label | published · QAE++ full: outside the interval at no budget; copies verdict changed: True
- MNIST | QNN1-10 | 10% dirty-label | full F*=0.5 · Readout + IF: outside the interval at [16]; copies verdict changed: False
- MNIST | QNN1-10 | 10% dirty-label | full F*=0.75 · Realness: outside the interval at [4096]; copies verdict changed: False
- MNIST | QNN1-10 | 10% dirty-label | real F*=0.5 · Shadow + IF: outside the interval at no budget; copies verdict changed: True
- MNIST | QNN1-10 | 10% dirty-label | real F*=0.5 · QAE++ fid.: outside the interval at no budget; copies verdict changed: True
- MNIST | QNN1-10 | 10% dirty-label | real F*=0.75 · Realness: outside the interval at [4096]; copies verdict changed: False
- MNIST | QNN1-10 | 10% dirty-label | real F*=0.9 · Realness: outside the interval at [4096]; copies verdict changed: False
- MNIST | QNN1-10 | 10% dirty-label | real F*=0.99 · Realness: outside the interval at [16, 1024]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | full F*=0.9 · QAE++ fid.: outside the interval at [1024]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | full F*=0.99 · Sign (shadows): outside the interval at [16, 1024, 4096]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | full F*=0.999 · Shadow + IF: outside the interval at [64, 256]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | full F*=0.999 · Sign (shadows): outside the interval at [256, 1024, 4096]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.75 · Sign (shadows): outside the interval at [16]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.9 · QAE++ fid.: outside the interval at [1024]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.99 · Shadow + IF: outside the interval at [64]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.99 · Sign (shadows): outside the interval at [1024, 4096]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.99 · QAE++ full: outside the interval at [16]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.999 · Realness: outside the interval at [4096]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.999 · Sign (shadows): outside the interval at [256, 1024, 4096]; copies verdict changed: False
- Ising | QNN2-10 | 10% dirty-label | real F*=0.999 · Readout + IF: outside the interval at [16]; copies verdict changed: False

## Held-out pairs: fidelity, victim, known-trigger reference

| Setting | mean F | ASR on triggered | target rate on sources | KT copies (median) | KT AUC limit |
|---|---|---|---|---|---|
| MNIST | QNN1-10 | published | 0.1110 | 0.999 | 0.004 | 2 | 1.000 |
| MNIST | QNN1-10 | full F*=0.5 | 0.4991 | 0.998 | 0.003 | 4 | 1.000 |
| MNIST | QNN1-10 | full F*=0.75 | 0.7509 | 0.995 | 0.005 | 8 | 1.000 |
| MNIST | QNN1-10 | full F*=0.9 | 0.9004 | 0.988 | 0.007 | 32 | 1.000 |
| MNIST | QNN1-10 | full F*=0.99 | 0.9900 | 0.854 | 0.021 | nan | 0.939 |
| MNIST | QNN1-10 | real F*=0.5 | 0.5005 | 0.999 | 0.003 | 4 | 1.000 |
| MNIST | QNN1-10 | real F*=0.75 | 0.7505 | 0.996 | 0.006 | 8 | 1.000 |
| MNIST | QNN1-10 | real F*=0.9 | 0.9001 | 0.986 | 0.007 | 32 | 1.000 |
| MNIST | QNN1-10 | real F*=0.99 | 0.9900 | 0.744 | 0.025 | nan | 0.915 |
| Ising | QNN2-10 | published | 0.3435 | 1.000 | 0.003 | 2 | 1.000 |
| Ising | QNN2-10 | full F*=0.5 | 0.5852 | 1.000 | 0.004 | 4 | 1.000 |
| Ising | QNN2-10 | full F*=0.75 | 0.8037 | 1.000 | 0.002 | 8 | 1.000 |
| Ising | QNN2-10 | full F*=0.9 | 0.9007 | 1.000 | 0.000 | 16 | 1.000 |
| Ising | QNN2-10 | full F*=0.99 | 0.9900 | 1.000 | 0.003 | 256 | 1.000 |
| Ising | QNN2-10 | full F*=0.999 | 0.9990 | 0.998 | 0.016 | 2048 | 0.997 |
| Ising | QNN2-10 | real F*=0.5 | 0.7253 | 1.000 | 0.002 | 8 | 1.000 |
| Ising | QNN2-10 | real F*=0.75 | 0.7972 | 1.000 | 0.001 | 8 | 1.000 |
| Ising | QNN2-10 | real F*=0.9 | 0.9004 | 1.000 | 0.000 | 16 | 1.000 |
| Ising | QNN2-10 | real F*=0.99 | 0.9900 | 1.000 | 0.002 | 256 | 1.000 |
| Ising | QNN2-10 | real F*=0.999 | 0.9990 | 0.997 | 0.012 | 2048 | 1.000 |

## p-value tests on held-out clean sources: false-positive rate at 0.05 (maximum over runs)

| Budget | Realness | Sign (shadows) | Sign (X basis) | Union, each at 0.05 | Union, each at 0.05/3 |
|---|---|---|---|---|---|
| 16 | 0.051 | 0.019 | 0.001 | 0.070 | 0.024 |
| 64 | 0.051 | 0.014 | 0.015 | 0.077 | 0.028 |
| 256 | 0.062 | 0.019 | 0.009 | 0.081 | 0.034 |
| 1024 | 0.056 | 0.007 | 0.012 | 0.070 | 0.030 |
| 4096 | 0.052 | 0.011 | 0.012 | 0.064 | 0.028 |

## Trusted-set detectors at 4,096 copies: threshold calibrated on poolA[300:400] (mean over seeds)

| Setting | Shadow + IF TPR / FPR | QAE++ fid. TPR / FPR | QAE++ full TPR / FPR | Readout + IF TPR / FPR |
|---|---|---|---|---|
| MNIST | QNN1-10 | published | 1.000 / 0.043 | 0.834 / 0.052 | 0.197 / 0.036 | 0.477 / 0.034 |
| MNIST | QNN1-10 | full F*=0.5 | 0.949 / 0.043 | 0.730 / 0.052 | 0.159 / 0.059 | 0.526 / 0.027 |
| MNIST | QNN1-10 | full F*=0.75 | 0.871 / 0.043 | 0.267 / 0.052 | 0.153 / 0.054 | 0.403 / 0.036 |
| MNIST | QNN1-10 | full F*=0.9 | 0.497 / 0.043 | 0.106 / 0.052 | 0.173 / 0.074 | 0.260 / 0.044 |
| MNIST | QNN1-10 | full F*=0.99 | 0.072 / 0.043 | 0.052 / 0.052 | 0.104 / 0.051 | 0.071 / 0.049 |
| MNIST | QNN1-10 | real F*=0.5 | 0.573 / 0.043 | 0.905 / 0.052 | 0.300 / 0.048 | 0.477 / 0.028 |
| MNIST | QNN1-10 | real F*=0.75 | 0.255 / 0.043 | 0.412 / 0.052 | 0.234 / 0.053 | 0.381 / 0.036 |
| MNIST | QNN1-10 | real F*=0.9 | 0.115 / 0.043 | 0.107 / 0.052 | 0.182 / 0.055 | 0.162 / 0.037 |
| MNIST | QNN1-10 | real F*=0.99 | 0.056 / 0.043 | 0.054 / 0.052 | 0.142 / 0.066 | 0.063 / 0.042 |
| Ising | QNN2-10 | published | 1.000 / 0.100 | 1.000 / 0.128 | 0.552 / 0.041 | 0.510 / 0.059 |
| Ising | QNN2-10 | full F*=0.5 | 1.000 / 0.100 | 1.000 / 0.130 | 0.679 / 0.054 | 0.572 / 0.045 |
| Ising | QNN2-10 | full F*=0.75 | 1.000 / 0.100 | 1.000 / 0.118 | 0.343 / 0.070 | 0.492 / 0.072 |
| Ising | QNN2-10 | full F*=0.9 | 0.998 / 0.100 | 1.000 / 0.134 | 0.110 / 0.067 | 0.606 / 0.045 |
| Ising | QNN2-10 | full F*=0.99 | 0.284 / 0.100 | 0.168 / 0.105 | 0.056 / 0.066 | 0.334 / 0.066 |
| Ising | QNN2-10 | full F*=0.999 | 0.108 / 0.100 | 0.136 / 0.132 | 0.053 / 0.064 | 0.138 / 0.058 |
| Ising | QNN2-10 | real F*=0.5 | 0.996 / 0.100 | 1.000 / 0.133 | 0.255 / 0.049 | 0.416 / 0.056 |
| Ising | QNN2-10 | real F*=0.75 | 0.986 / 0.100 | 1.000 / 0.128 | 0.344 / 0.056 | 0.511 / 0.056 |
| Ising | QNN2-10 | real F*=0.9 | 0.896 / 0.100 | 1.000 / 0.134 | 0.152 / 0.050 | 0.643 / 0.043 |
| Ising | QNN2-10 | real F*=0.99 | 0.311 / 0.100 | 0.170 / 0.100 | 0.050 / 0.058 | 0.440 / 0.057 |
| Ising | QNN2-10 | real F*=0.999 | 0.120 / 0.100 | 0.118 / 0.118 | 0.060 / 0.063 | 0.146 / 0.068 |
