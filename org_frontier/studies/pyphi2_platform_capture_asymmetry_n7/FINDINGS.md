# Findings — Platform Capture and Regulatory Asymmetry (n = 7)

**Study path:** `org_frontier/studies/pyphi2_platform_capture_asymmetry_n7/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Max Bit-Flip Diff |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 36 SIA + 6 inv | 26.252 | 30.359 | 0.00e+0 |
| PR #185 (`20f48af6`) | 36 SIA + 6 inv | 23.228 | 20.475 | 0.00e+0 |

- **Cross-version parity:** 0 / 36 discrepancies above `1e-12` (`max |diff| = 2.78e-17`).
- **PR #185 efficiency:** 1.13x faster and 1.48x lower peak traced memory than `main`.

## Mean `phi_s` under `IIT_4_0_2026` (4 States per Cell)

| Governance Regime | `eps = 0.06` | `eps = 0.14` | `eps = 0.24` |
|---|---:|---:|---:|
| `symmetric_reason` | 0.1562 | 0.1197 | 0.0554 |
| `regulatory_capture` | 0.1562 | 0.1386 | 0.0589 |
| `coercive_lockin` | 0.0000 | 0.0000 | 0.0000 |

## Hypothesis Outcomes
- **H1 (Governance ordering under IIT 4.0 2026):** Not confirmed. While `coercive_lockin` collapses to `0.0000` at every noise level, `regulatory_capture` ties `symmetric_reason` at `eps = 0.06` (`0.1562` vs `0.1562`) and slightly exceeds it at `eps = 0.14` (`0.1386` vs `0.1197`) and `eps = 0.24` (`0.0589` vs `0.0554`).
- **H2 (Noise degradation of integrated governance):** Confirmed. Under `symmetric_reason`, mean `phi_s` drops monotonically across `eps = 0.06, 0.14, 0.24` (`0.1562 -> 0.1197 -> 0.0554`).
- **H3 (Cross-version parity, invariance, and PR #185 scaling at n = 7):** Confirmed. 0 / 36 cross-version diffs, 0 / 6 bit-flip invariance failures, 1.13x speedup, and 1.48x lower peak traced memory.
