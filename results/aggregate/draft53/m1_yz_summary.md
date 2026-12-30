# Parity-preserving (yz) attacker vs the real (RY + CZ) trigger, Ising, held-out P2 pairs

## real_F0.9: 5 seeds, F 0.9009, ASR mean 1.000 (min 1.000), max dCA 0.014; Step 0 exact/1024/4096: 5/1/5; clean-model fooling 0.809, independent clean models 0.285; known trigger 16; dose victims 5/5, controls 8/10

| test | AUC@4096 mean (min-max) | copies (median) | seeds ≥0.95 |
|---|---|---|---|
| ours | 0.958 (0.914-0.983) | 4096 | 3 |
| ours 1-qubit | 0.842 (0.786-0.888) | inf | 0 |
| ours Z only | 0.889 (0.871-0.903) | inf | 0 |
| realness | 0.500 (0.496-0.506) | inf | 0 |
| sign | 0.539 (0.516-0.556) | inf | 0 |
| signx | 0.598 (0.577-0.626) | inf | 0 |
| QAE++ fid. (trusted) | 0.987 (0.984-0.997) | 256 | 5 |
| QAE++ full (trusted) | 0.915 (0.839-0.977) | inf | 2 |
| readout+IF | 0.916 (0.860-0.995) | inf | 2 |
| parity | 0.984 (0.984-0.984) | 64 | 5 |

## real_F0.99: 5 seeds, F 0.9900, ASR mean 1.000 (min 1.000), max dCA 0.006; Step 0 exact/1024/4096: 5/0/2; clean-model fooling 0.158, independent clean models 0.048; known trigger 256; dose victims 5/5, controls 4/10

| test | AUC@4096 mean (min-max) | copies (median) | seeds ≥0.95 |
|---|---|---|---|
| ours | 0.717 (0.665-0.806) | inf | 0 |
| ours 1-qubit | 0.603 (0.549-0.644) | inf | 0 |
| ours Z only | 0.635 (0.607-0.657) | inf | 0 |
| realness | 0.496 (0.493-0.499) | inf | 0 |
| sign | 0.504 (0.499-0.507) | inf | 0 |
| signx | 0.510 (0.507-0.514) | inf | 0 |
| QAE++ fid. (trusted) | 0.683 (0.549-0.813) | inf | 0 |
| QAE++ full (trusted) | 0.555 (0.420-0.655) | inf | 0 |
| readout+IF | 0.826 (0.784-0.899) | inf | 0 |
| parity | 0.984 (0.984-0.984) | 1024 | 5 |

## yz_F0.9: 5 seeds, F 0.9003, ASR mean 1.000 (min 1.000), max dCA 0.013; Step 0 exact/1024/4096: 5/2/5; clean-model fooling 0.821, independent clean models 0.149; known trigger 32; dose victims 5/5, controls 7/10

| test | AUC@4096 mean (min-max) | copies (median) | seeds ≥0.95 |
|---|---|---|---|
| ours | 0.679 (0.634-0.716) | inf | 0 |
| ours 1-qubit | 0.610 (0.575-0.661) | inf | 0 |
| ours Z only | 0.643 (0.619-0.661) | inf | 0 |
| realness | 0.487 (0.478-0.499) | inf | 0 |
| sign | 0.632 (0.575-0.666) | inf | 0 |
| signx | 0.619 (0.534-0.692) | inf | 0 |
| QAE++ fid. (trusted) | 0.975 (0.929-0.999) | 1024 | 4 |
| QAE++ full (trusted) | 0.910 (0.824-0.961) | inf | 1 |
| readout+IF | 0.822 (0.764-0.900) | inf | 0 |
| parity | 0.500 (0.500-0.500) | inf | 0 |

## yz_F0.99: 5 seeds, F 0.9900, ASR mean 1.000 (min 1.000), max dCA 0.016; Step 0 exact/1024/4096: 5/0/2; clean-model fooling 0.168, independent clean models 0.004; known trigger inf; dose victims 5/5, controls 0/10

| test | AUC@4096 mean (min-max) | copies (median) | seeds ≥0.95 |
|---|---|---|---|
| ours | 0.519 (0.503-0.546) | inf | 0 |
| ours 1-qubit | 0.531 (0.510-0.565) | inf | 0 |
| ours Z only | 0.508 (0.504-0.514) | inf | 0 |
| realness | 0.480 (0.467-0.495) | inf | 0 |
| sign | 0.519 (0.505-0.533) | inf | 0 |
| signx | 0.514 (0.472-0.541) | inf | 0 |
| QAE++ fid. (trusted) | 0.653 (0.548-0.772) | inf | 0 |
| QAE++ full (trusted) | 0.663 (0.544-0.791) | inf | 0 |
| readout+IF | 0.812 (0.791-0.831) | inf | 0 |
| parity | 0.500 (0.500-0.500) | inf | 0 |
