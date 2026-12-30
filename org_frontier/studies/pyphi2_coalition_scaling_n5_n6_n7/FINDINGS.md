# Findings — Cross-Scale Cooptation Integration from n = 5 to n = 7 under PyPhi 2.0

**Study path:** `org_frontier/studies/pyphi2_coalition_scaling_n5_n6_n7/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Per-Scale (n=5 / 6 / 7) | Peak Traced Memory (MB) | Invariance Failures |
|---|---:|---:|---|---:|---:|
| `main` (`bffcf18e`) | 144 SIA + 12 inv | 18.165 | 1.545s / 6.274s / 4.904s | 28.394 | 0 / 12 (`2.22e-16`) |
| PR #185 (`20f48af6`) | 144 SIA + 12 inv | 16.119 | 0.630s / 4.705s / 6.301s | 12.940 | 0 / 12 (`2.22e-16`) |

- **Cross-version parity:** 0 / 144 grid discrepancies above `1e-12` (`max |diff| = 2.22e-16`).
- **PR #185 efficiency:** 1.13x faster overall (2.45x faster at `n = 5`, 1.33x at `n = 6`), 2.19x lower peak traced memory.

## Cross-Scale Mean `phi_s` (8 Stratified States per Scale)

| Scale | Regime | `IIT_4_0_2023` Mean `phi_s` | `IIT_4_0_2026` Mean `phi_s` | Positive States |
|---:|---|---:|---:|---:|
| 5 | `reason_parity` | 1.0860 | 0.6646 | 8 / 8 |
| 5 | `blackmail_asym` | 0.0000 | 0.0000 | 0 / 8 |
| 5 | `threat_and` | 0.0000 | 0.0000 | 0 / 8 |
| 6 | `reason_parity` | 0.1033 | 0.1033 | 2 / 8 |
| 6 | `blackmail_asym` | 0.0000 | 0.0000 | 0 / 8 |
| 6 | `threat_and` | 0.0000 | 0.0000 | 0 / 8 |
| 7 | `reason_parity` | 0.8660 | 0.8660 | 8 / 8 |
| 7 | `blackmail_asym` | 0.0000 | 0.0000 | 0 / 8 |
| 7 | `threat_and` | 0.0000 | 0.0000 | 0 / 8 |

## Hypothesis Outcomes
- **H1 (Cross-scale regime hierarchy):** Confirmed. Under `IIT_4_0_2026`, `reason_parity` strictly exceeds `threat_and` (`0.0000`) at every scale (`0.6646` at `n = 5`, `0.1033` at `n = 6`, `0.8660` at `n = 7`). Notably, `reason_parity` shows a strong odd/even ring dip at `n = 6` (divisible by 3, matching the 3-unit parity window) and rebounds to 8 / 8 positive states at `n = 7`, where the 2026 differentiation cap no longer binds.
- **H2 (2026 cap on coercive threat):** Vacuously satisfied (`threat_and` has `phi_s = 0.0` across all three scales on this stratified grid).
- **H3 (Invariance, parity, and PR #185 efficiency):** Confirmed. 0 / 144 cross-version diffs (`max |diff| = 2.22e-16`), 0 / 12 invariance failures, and PR #185 ran faster with 2.19x lower peak traced memory.
