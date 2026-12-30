# Findings — Triadic Mediation vs Direct Dyadic Coordination across Four Cooptation Modes (n = 6)

**Study path:** `org_frontier/studies/pyphi2_triadic_mediation_cooptation_n6/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Invariance Failures |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 320 SIA + 16 inv | 12.791 | 19.427 | 0 / 16 (`2.22e-16`) |
| PR #185 (`20f48af6`) | 320 SIA + 16 inv | 3.338 | 3.129 | 0 / 16 (`0.00e+00`) |

- **Cross-version parity:** 0 / 320 grid discrepancies above `1e-12` (`max |diff| = 2.22e-16`).
- **PR #185 efficiency:** 3.83x faster and 6.21x lower peak traced memory than `main`.

## Mean `phi_s` by Cooptation Mode and Mediation Weight `m` (8 Stratified States)

| Mode | `m = 0.0` (2023 / 2026) | `m = 0.25` (2023 / 2026) | `m = 0.50` (2023 / 2026) | `m = 0.75` (2023 / 2026) | `m = 1.0` (2023 / 2026) |
|---|---|---|---|---|---|
| `threat` | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| `blackmail` | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0091 / 0.0091 | 0.0272 / 0.0272 |
| `inspiration` | 0.0000 / 0.0000 | 0.0217 / 0.0217 | 0.0868 / 0.0868 | 0.2184 / 0.0738 | 0.2453 / 0.0098 |
| `reason` | 0.0000 / 0.0000 | 0.0110 / 0.0110 | 0.0418 / 0.0418 | 0.3700 / 0.3700 | 1.0257 / 0.7457 |

## Hypothesis Outcomes
- **H1 (Irreducible triadic emergence under mediation):** Confirmed. Whole-system `phi_s` is `0.0000` at `m = 0.0` across all four modes, and `reason` reaches `1.0257` (2023) and `0.7457` (2026) at `m = 1.0`.
- **H2 (Cooptation hierarchy under IIT 4.0 2026):** Confirmed. At `m = 1.0` under `IIT_4_0_2026`, `reason` (`0.7457`) exceeds `blackmail` (`0.0272`, 27.4x), `inspiration` (`0.0098`, 76.3x), and `threat` (`0.0000`).
- **H3 (2026 differentiation penalty on disjunctive inspiration):** Confirmed. Under `IIT_4_0_2026`, `inspiration` peaks at intermediate mediation `m = 0.50` (`0.0868`) and collapses to `0.0098` at `m = 1.0` (a 25.1x drop relative to `IIT_4_0_2023`'s `0.2453`), showing that fully mediated disjunctive amplification loses intrinsic differentiation.
- **H4 (Invariance, parity, and PR #185 efficiency):** Confirmed. 0 / 320 cross-version diffs (`max |diff| = 2.22e-16`), 0 / 16 invariance failures, 3.83x speedup, and 6.21x lower peak traced memory.
