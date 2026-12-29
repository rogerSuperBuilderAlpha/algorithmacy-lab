# Findings — Coalition Defection and Oversight Resilience (n = 6)

**Study path:** `org_frontier/studies/pyphi2_coalition_defection_resilience_n6/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Max Bit-Flip Diff |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 96 SIA + 16 inv | 2.505 | 16.833 | 0.00e+0 |
| PR #185 (`20f48af6`) | 96 SIA + 16 inv | 0.861 | 2.638 | 0.00e+0 |

- **Cross-version parity:** 0 / 96 discrepancies above `1e-12` (`max |diff| = 3.33e-16`).
- **PR #185 efficiency:** 2.91x faster and 6.38x lower peak traced memory than `main`.

## Mean `phi_s` Across Defection Count `d` and Oversight Strength `gamma` (4 States per Cell)

| Defectors `d` | 2023 `gamma=0.2` | 2023 `gamma=0.5` | 2023 `gamma=0.8` | 2026 `gamma=0.2` | 2026 `gamma=0.5` | 2026 `gamma=0.8` |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.0779 | 0.3072 | 0.7453 | 0.0779 | 0.3072 | 0.7228 |
| 1 | 0.0050 | 0.0129 | 0.0209 | 0.0050 | 0.0129 | 0.0209 |
| 2 | 0.0101 | 0.0238 | 0.0362 | 0.0101 | 0.0238 | 0.0362 |
| 3 | 0.0111 | 0.0267 | 0.0389 | 0.0111 | 0.0267 | 0.0389 |

## Hypothesis Outcomes
- **H1 (Defection collapse of integrated coordination):** Not confirmed (non-monotonic). Under `IIT_4_0_2026` at `gamma = 0.5`, mean `phi_s` across `d = 0, 1, 2, 3` is `0.3072 -> 0.0129 -> 0.0238 -> 0.0267`.
- **H2 (Oversight buffering under single-agent defection):** Confirmed. Under `IIT_4_0_2026` at `d = 1`, `gamma = 0.8` yields `0.0209` vs `0.0050` at `gamma = 0.2`.
- **H3 (Cross-version parity, invariance, and PR #185 efficiency):** Confirmed. 0 / 96 cross-version diffs, 0 / 16 bit-flip invariance failures, 2.91x speedup, and 6.38x lower peak traced memory.
