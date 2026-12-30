# Study 46 Findings: Auditor Resilience Against Platform Capture (n=7 Ising)

- PyPhi versions: main (2.0.0rc5.dev338+gbffcf18ea) vs PR #185 (2.0.0rc5.dev1306+g20f48af6b)
- Performance: PR #185 ran in 0.927s (peak 18.78 MB) vs main 2.281s (peak 32.634 MB): 2.46x faster, 1.74x less peak memory.
- Exact parity (24 n=7 Ising SIA evaluations): max diff phi_s=2.08e-17, normalized_phi=3.47e-18.
- Permutation invariance (2 checks): max diff main=0.00e+0, PR #185=0.00e+0 (0 failures).

## Mean phi_s Summary
- Symmetric oversight: J_aud=0.0 -> 0.007187, J_aud=0.4 -> 0.009790, J_aud=0.8 -> 0.008469 (overall mean 0.008482).
- Captured auditors (one-way J_aud_to_plat=0): overall mean 0.000000 (100.0% reduction relative to symmetric oversight).

## Hypothesis Verdicts
- H1 (monotonic increase with J_aud under symmetric oversight): REFUTED
- H2 (capture reduces mean phi_s by > 50%): CONFIRMED
- H3 (PR #185 parity <= 1e-12 and 2/2 invariance): CONFIRMED
