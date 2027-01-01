# Study 54 Findings: Noise Robustness Across Four Cooptation Modes (n=6, eps=0.02..0.40)

- Performance: PR #185 13.256s (peak 7.259 MB) vs main 22.766s (peak 24.535 MB): 1.72x faster, 3.38x less peak memory.
- Parity (112 SIA evals): max diff=2.22e-16 (0 diffs > 1e-12); invariance (4 checks): main=0.00e+0, PR #185=0.00e+0.
- IIT_4_0_2026 reason curve (eps=0.02..0.40): 0.0874, 0.1730, 0.1562, 0.1362, 0.1126, 0.0592, 0.0169.
- IIT_4_0_2026 inspiration curve (eps=0.02..0.40): 0.1749, 0.4440, 0.9013, 0.5774, 0.3555, 0.1142, 0.0245.

- H1: REFUTED
- H2: CONFIRMED
- H3: CONFIRMED
