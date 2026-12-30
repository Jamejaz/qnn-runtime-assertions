# Realness test under noise

300 inputs per set (seed-0 runs); noise on every qubit of every delivered copy (readout flip: on every measured bit). Rejection rate at α = 0.05 = false-positive rate on clean sets, true-positive rate on triggered sets. AUC = clean vs triggered of the same data set, by the realness score U. Theory: real Kraus channels and symmetric readout flips keep clean states' odd-Y expectations at 0 (false-positive rate stays near 0.05); a coherent Z over-rotation does not.

## 1024 copies

| Noise | strength | FPR mnist | FPR ising | TPR mnist published | TPR mnist full F*=0.9 | TPR ising published | AUC mnist published | AUC mnist full F*=0.9 | AUC ising published |
|---|---|---|---|---|---|---|---|---|---|
| none | 0.0 | 0.037 [0.021, 0.064] | 0.053 [0.033, 0.085] | 1.000 | 0.470 | 0.920 | 1.000 | 0.859 | 0.981 |
| depolarizing | 0.01 | 0.050 [0.031, 0.081] | 0.050 [0.031, 0.081] | 1.000 | 0.363 | 0.893 | 1.000 | 0.811 | 0.974 |
| depolarizing | 0.05 | 0.040 [0.023, 0.069] | 0.053 [0.033, 0.085] | 1.000 | 0.330 | 0.867 | 1.000 | 0.772 | 0.968 |
| amplitude damping | 0.01 | 0.070 [0.046, 0.105] | 0.043 [0.025, 0.073] | 1.000 | 0.403 | 0.883 | 1.000 | 0.818 | 0.974 |
| amplitude damping | 0.05 | 0.060 [0.038, 0.093] | 0.050 [0.031, 0.081] | 1.000 | 0.387 | 0.867 | 1.000 | 0.800 | 0.970 |
| dephasing | 0.01 | 0.057 [0.036, 0.089] | 0.043 [0.025, 0.073] | 1.000 | 0.390 | 0.890 | 1.000 | 0.805 | 0.973 |
| dephasing | 0.05 | 0.070 [0.046, 0.105] | 0.047 [0.028, 0.077] | 1.000 | 0.327 | 0.870 | 1.000 | 0.764 | 0.966 |
| readout flip | 0.01 | 0.043 [0.025, 0.073] | 0.060 [0.038, 0.093] | 1.000 | 0.353 | 0.897 | 1.000 | 0.811 | 0.976 |
| readout flip | 0.05 | 0.043 [0.025, 0.073] | 0.067 [0.044, 0.101] | 1.000 | 0.283 | 0.807 | 1.000 | 0.740 | 0.954 |
| coherent RZ (rad) | 0.01 | 0.033 [0.018, 0.060] | 0.037 [0.021, 0.064] | 1.000 | 0.453 | 0.927 | 1.000 | 0.851 | 0.981 |
| coherent RZ (rad) | 0.05 | 0.060 [0.038, 0.093] | 0.143 [0.108, 0.188] | 1.000 | 0.417 | 0.927 | 1.000 | 0.827 | 0.966 |
| coherent RZ (rad) | 0.1 | 0.110 [0.079, 0.150] | 0.537 [0.480, 0.592] | 1.000 | 0.450 | 0.947 | 1.000 | 0.772 | 0.885 |

## 4096 copies

| Noise | strength | FPR mnist | FPR ising | TPR mnist published | TPR mnist full F*=0.9 | TPR ising published | AUC mnist published | AUC mnist full F*=0.9 | AUC ising published |
|---|---|---|---|---|---|---|---|---|---|
| none | 0.0 | 0.040 [0.023, 0.069] | 0.043 [0.025, 0.073] | 1.000 | 0.973 | 1.000 | 1.000 | 0.993 | 1.000 |
| depolarizing | 0.01 | 0.060 [0.038, 0.093] | 0.060 [0.038, 0.093] | 1.000 | 0.967 | 1.000 | 1.000 | 0.994 | 1.000 |
| depolarizing | 0.05 | 0.067 [0.044, 0.101] | 0.070 [0.046, 0.105] | 1.000 | 0.967 | 1.000 | 1.000 | 0.989 | 1.000 |
| amplitude damping | 0.01 | 0.050 [0.031, 0.081] | 0.067 [0.044, 0.101] | 1.000 | 0.973 | 1.000 | 1.000 | 0.991 | 1.000 |
| amplitude damping | 0.05 | 0.047 [0.028, 0.077] | 0.043 [0.025, 0.073] | 1.000 | 0.953 | 1.000 | 1.000 | 0.987 | 1.000 |
| dephasing | 0.01 | 0.050 [0.031, 0.081] | 0.053 [0.033, 0.085] | 1.000 | 0.977 | 1.000 | 1.000 | 0.991 | 1.000 |
| dephasing | 0.05 | 0.057 [0.036, 0.089] | 0.063 [0.041, 0.097] | 1.000 | 0.933 | 1.000 | 1.000 | 0.982 | 1.000 |
| readout flip | 0.01 | 0.020 [0.009, 0.043] | 0.077 [0.052, 0.112] | 1.000 | 0.977 | 1.000 | 1.000 | 0.998 | 1.000 |
| readout flip | 0.05 | 0.040 [0.023, 0.069] | 0.073 [0.049, 0.109] | 1.000 | 0.923 | 1.000 | 1.000 | 0.984 | 1.000 |
| coherent RZ (rad) | 0.01 | 0.037 [0.021, 0.064] | 0.053 [0.033, 0.085] | 1.000 | 0.973 | 1.000 | 1.000 | 0.993 | 1.000 |
| coherent RZ (rad) | 0.05 | 0.130 [0.097, 0.173] | 0.513 [0.457, 0.569] | 1.000 | 0.977 | 1.000 | 1.000 | 0.988 | 0.999 |
| coherent RZ (rad) | 0.1 | 0.467 [0.411, 0.523] | 0.747 [0.695, 0.793] | 1.000 | 0.987 | 1.000 | 1.000 | 0.962 | 0.906 |

Null checks on clean sets, 4,096 copies: z = standardized statistic (about 0 and 1 when the null holds); KS = Kolmogorov-Smirnov test of the p-values against uniform (a small value = miscalibrated).

- none=0.0: clean mnist: z +0.04 ± 0.95, KS p = 0.18; clean ising: z -0.01 ± 0.99, KS p = 0.67
- depolarizing=0.01: clean mnist: z -0.07 ± 1.01, KS p = 0.44; clean ising: z +0.02 ± 1.00, KS p = 0.12
- depolarizing=0.05: clean mnist: z -0.06 ± 1.04, KS p = 0.26; clean ising: z +0.05 ± 1.05, KS p = 0.77
- amplitude damping=0.01: clean mnist: z +0.05 ± 1.04, KS p = 0.4; clean ising: z -0.07 ± 1.04, KS p = 0.34
- amplitude damping=0.05: clean mnist: z +0.05 ± 1.01, KS p = 0.56; clean ising: z -0.04 ± 0.99, KS p = 0.81
- dephasing=0.01: clean mnist: z +0.04 ± 1.01, KS p = 0.86; clean ising: z -0.05 ± 1.05, KS p = 0.11
- dephasing=0.05: clean mnist: z +0.02 ± 1.03, KS p = 0.62; clean ising: z -0.02 ± 1.05, KS p = 0.07
- readout flip=0.01: clean mnist: z -0.14 ± 0.91, KS p = 0.049; clean ising: z +0.12 ± 1.04, KS p = 0.19
- readout flip=0.05: clean mnist: z -0.14 ± 0.99, KS p = 0.046; clean ising: z +0.14 ± 1.07, KS p = 0.12
- coherent RZ (rad)=0.01: clean mnist: z +0.06 ± 0.96, KS p = 0.43; clean ising: z +0.08 ± 1.03, KS p = 0.39
- coherent RZ (rad)=0.05: clean mnist: z +0.51 ± 1.11, KS p = 9.9e-15; clean ising: z +2.15 ± 2.10, KS p = 3.7e-84
- coherent RZ (rad)=0.1: clean mnist: z +1.85 ± 1.47, KS p = 6.6e-98; clean ising: z +8.65 ± 6.36, KS p = 1.6e-157

## Larger-sample check of calibration (1,000 clean inputs per set, fresh snapshots, 4,096 copies)

Run because, with 300 inputs reused in every setting, clean Ising false-positive rates sat at 0.053–0.077 and the MNIST z-mean shifted by −0.14 under readout flips.

| Set | Noise | FPR at α = 0.05 [Wilson 95%] | z mean (SE) | z SD | KS p |
|---|---|---|---|---|---|
| mnist | none=0.0 | 0.055 [0.042, 0.071] | +0.055 (0.031) | 0.986 | 0.05 |
| mnist | readout flip=0.05 | 0.049 [0.037, 0.064] | +0.000 (0.031) | 0.990 | 0.92 |
| ising | none=0.0 | 0.050 [0.038, 0.065] | -0.002 (0.031) | 0.984 | 0.71 |
| ising | readout flip=0.05 | 0.043 [0.032, 0.057] | -0.016 (0.032) | 0.997 | 0.55 |

Both data sets are calibrated with and without 5% readout flips; the shifts seen with 300 reused inputs were sampling noise.
