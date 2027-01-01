# Pre-registered Hypotheses — Two-Sided Bipartite Platform under PyPhi 2.0 (IIT 4.0 2023 vs 2026, n = 4)

**Study path:** `org_frontier/studies/pyphi2_bipartite_platform_2026_n4/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18ead745db4f426e7589983766f750c9760` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`).

## Model
Nodes `(B, S, M, P)` = Buyer, Seller, Algorithmic Matcher, Market Price (same TPM and CM equations as `org_frontier/studies/bipartite_two_sided_platform_n4/`).
- Main grid: `d in {0.0, 0.25, 0.50, 0.75, 1.0}`, `p in {0.0, 0.50, 1.0}`, `rule in {AND, XOR, MAJ}`, `eps = 0.05` (45 networks).
- Corner noise sweep: `(d, p) in {(0,0), (0,1), (1,0), (1,1)}`, `rule in {AND, XOR, MAJ}`, `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` (72 networks, 60 new beyond main grid; 105 unique networks total).

## Hypotheses
- **H1 (2023 parity with legacy archive):** Under `IIT_4_0_2023` on PyPhi 2.0 (`bffcf18e`), grand-mean `Phi_4` across the 45 main-grid cells preserves the ordering `XOR > AND > MAJ` and reproduces the legacy clamped `Phi_4` figures to within `1e-6`.
- **H2 (2026 deterministic collapse):** Under `IIT_4_0_2026`, all 12 corner cells at `eps = 0.0` have `mean Phi_4 == 0.0` (intrinsic-information requirement caps deterministic gates at `phi_s = 0`).
- **H3 (2026 interior noise peak):** Under `IIT_4_0_2026`, at least 9 of the 12 corner noise-sweep curves peak strictly inside `eps in {0.01, 0.05, 0.15, 0.30}` (neither at `0.0` nor at `0.50`).
- **H4 (2026 compression of `Phi_4` relative to 2023):** Across all 105 unique networks, `mean Phi_4(IIT_4_0_2026) <= mean Phi_4(IIT_4_0_2023) + 1e-9`, with strict inequality in low-noise regimes (`eps <= 0.05`).
- **H5 (Invariance controls C2 and C3):** Across all positive-`phi_s` states in the corner grid, clamped `phi_s` is invariant (max `|delta| < 1e-6`) under (C2) twin swap `B <-> S` and unit reversal `(P, M, S, B)`, and (C3) binary state relabeling `0 <-> 1` on `B`. Any discrepancy is logged as a PyPhi issue.
