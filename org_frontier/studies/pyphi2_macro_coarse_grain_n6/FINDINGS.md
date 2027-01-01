# Findings — Micro-to-Macro Coarse-Graining Emergence across Cooptation Regimes (n = 6 micro to n = 3 macro)

**Study path:** `org_frontier/studies/pyphi2_macro_coarse_grain_n6/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) |
|---|---:|---:|---:|
| `main` (`bffcf18e`) | 192 micro/macro pairs | 17.549 | 23.208 |
| PR #185 (`20f48af6`) | 192 micro/macro pairs | 12.891 | 5.650 |

- **Cross-version parity:** 0 / 192 discrepancies above `1e-12` (`max micro diff = 8.88e-16`, `max macro diff = 2.22e-16`).
- **PR #185 efficiency:** 1.36x faster and 4.11x lower peak traced memory than `main`.

## Micro vs Macro Mean `phi_s` (`or_macro`, 12 Noise x State Grid Points per Regime)

| Regime | 2023 Micro | 2023 Macro | 2026 Micro | 2026 Macro | Emergence Rate (2026) |
|---|---:|---:|---:|---:|---:|
| `threat_and` | 0.0000 | 0.2279 | 0.0000 | 0.0279 | 25.0% |
| `blackmail_asym` | 0.0000 | 0.3102 | 0.0000 | 0.0856 | 50.0% |
| `inspiration_or` | 0.9527 | 0.2061 | 0.0140 | 0.0036 | 0.0% |
| `reason_parity` | 0.0094 | 0.0945 | 0.0093 | 0.0720 | 50.0% |

## Hypothesis Outcomes
- **H1 (Macro emergence under block-structured cooptation):** Confirmed. Under `or_macro` and `IIT_4_0_2026`, `threat_and` (`0.0000 -> 0.0279`), `blackmail_asym` (`0.0000 -> 0.0856`), and `reason_parity` (`0.0093 -> 0.0720`, 7.75x) all show strong macro emergence, while `inspiration_or` shows 0% emergence (micro remains higher).
- **H2 (2026 differentiation cap at the macro scale):** Confirmed across all four regimes (`threat_and`: `0.2279 -> 0.0279`, `blackmail_asym`: `0.3102 -> 0.0856`, `inspiration_or`: `0.2061 -> 0.0036`, `reason_parity`: `0.0945 -> 0.0720`).
- **H3 (Cross-version parity and PR #185 efficiency):** Confirmed. 0 / 192 cross-version diffs, 1.36x speedup, and 4.11x lower peak traced memory.
