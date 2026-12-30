# Study 48 Findings: 2D Cooptation Blend Simplex (n=6)

- PyPhi versions: main (2.0.0rc5.dev338+gbffcf18ea) vs PR #185 (2.0.0rc5.dev1306+g20f48af6b)
- Performance: PR #185 ran in 3.754s (peak 5.895 MB) vs main 8.065s (peak 22.993 MB): 2.15x faster, 3.90x less peak memory.
- Parity (144 SIA evals): max diff phi_s=2.08e-16.
- Permutation invariance (6 checks): max diff main=3.17e-17, PR #185=6.94e-18 (0 failures).
- IIT_4_0_2026 omega=0.0 curve (lambda=0.0..1.0): 0.00000, 0.01003, 0.02328, 0.03220, 0.03207, 0.07810.
- Opacity drop at lambda >= 0.6: 0.04746 (omega=0) -> 0.00000 (omega=1), 100.0% reduction.

- H1: REFUTED
- H2: CONFIRMED
- H3: CONFIRMED
