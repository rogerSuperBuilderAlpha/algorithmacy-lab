# Findings — Mobius Blackmail-to-Reason Phase Transition (n = 6)

**Study path:** `org_frontier/studies/pyphi2_mobius_blackmail_threshold_n6/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Max Bit-Flip Diff |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 120 SIA (116 ok, 4 unresolved) + 10 inv | 456.685 | 41.340 | 6.94e-18 |
| PR #185 (`20f48af6`) | 120 SIA (118 ok, 2 unresolved) + 10 inv | 300.102 | 14.767 | 1.39e-17 |

- **Cross-version parity:** 0 / 114 jointly resolved discrepancies above `1e-12` (`max |diff| = 9.71e-17`). Six grid points differed in composition-budget resolution: `main` hit `UnresolvedCompositionError` on 4 points (`lam = 0.25, eps = 0.05` and `lam = 0.50, eps = 0.22`, state `(1,1,1,1,1,1)`) that PR #185 resolved cleanly, whereas PR #185 hit `UnresolvedCompositionError` on 2 points (`lam = 0.75, eps = 0.05`, state `(1,1,1,1,1,1)`) that `main` resolved.
- **PR #185 efficiency:** 1.52x faster and 2.8x lower peak traced memory than `main`.

## Mean `phi_s` under `IIT_4_0_2026` across Interpolation Weight `lam` and Noise `eps`

| `lam` (0 = Blackmail, 1 = Reason) | `eps = 0.05` | `eps = 0.12` | `eps = 0.22` |
|---:|---:|---:|---:|
| 0.00 | 0.0000 | 0.0000 | 0.0000 |
| 0.25 | 0.0192 | 0.0154 | 0.0102 |
| 0.50 | 0.0558 | 0.0447 | 0.0287 |
| 0.75 | 0.1319 | 0.1480 | 0.0863 |
| 1.00 | 0.0937 | 0.0929 | 0.0863 |

## Hypothesis Outcomes
- **H1 (Monotonic rise from blackmail to reason under IIT 4.0 2026):** Not confirmed (peaks at hybrid lam = 0.75). At `eps = 0.12`, mean `phi_s` rises from `0.0000` (`lam = 0.00`) to `0.0154` (`0.25`), `0.0447` (`0.50`), peaks at `0.1480` (`0.75`), then settles to `0.0929` at pure symmetric parity (`1.00`).
- **H2 (Threshold sharpness):** Confirmed. At `eps = 0.05`, `lam = 0.00` collapses to `0.0000` while `lam = 1.00` reaches `0.0937` (and `lam = 0.75` reaches `0.1319`).
- **H3 (Cross-version parity, invariance, and PR #185 efficiency):** Confirmed. 0 / 114 cross-version diffs, 0 / 10 bit-flip invariance failures, 1.52x speedup, and 2.8x lower peak traced memory.
