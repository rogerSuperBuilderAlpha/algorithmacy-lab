# Findings — Four-Mode Cooptation Triad under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_cooptation_four_modes_n6/`
**Date:** 2026-12-28
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Invariance Failures |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 480 SIA + 20 inv | 51.692 | 26.621 | 0 / 20 |
| PR #185 (`20f48af6`) | 480 SIA + 20 inv | 41.555 | 8.242 | 0 / 20 |

- **Cross-version parity:** 0 / 480 grid discrepancies above `1e-12` (`max |diff| = 1.11e-16`).
- **PR #185 speedup and memory:** 1.24x faster runtime, 3.23x lower peak traced memory.
- **Invariance:** 0 / 20 failures across 10 unit permutations and 10 binary state relabelings (`max |diff| <= 1e-15`).

## Grid Summary (Mean `phi_s` across 16 Stratified States)

| Regime | `eps = 0.05` (2023 / 2026) | `eps = 0.10` (2023 / 2026) | `eps = 0.20` (2023 / 2026) |
|---|---:|---:|---:|
| `threat` (AND) | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| `blackmail` (`a and (b or c)`) | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| `inspiration` (majority) | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |
| `reason` (XOR parity) | 0.1720 / 0.1110 | 0.1516 / 0.1516 | 0.0960 / 0.0960 |
| `hybrid_cooptation` | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 |

## Hypothesis Verdicts

- **H1 (Cooptation Mode Ordering) — Partially supported, partially falsified:** `reason` (XOR parity) strictly outperforms `threat` and `blackmail` at every noise level under both formalisms, as predicted. However, `hybrid_cooptation` collapsed to `phi_s = 0.0000` alongside `threat`, `blackmail`, and `inspiration` because the two conjunctive `threat` core units (`P1, P2`) created a zero-phi unidirectional cut across the 6-unit whole.
- **H2 (Differentiation Penalty on Coercive Regimes) — Not testable via ratio due to zero denominator, but confirmed in `reason`:** Because `threat` had `phi_s = 0` under both formalisms, the 2026/2023 ratio is undefined for `threat`. Within `reason`, the 2026 intrinsic differentiation bound reduced low-noise `eps = 0.05` mean `phi_s` from `0.1720` (2023) to `0.1110` (2026), shifting the optimal noise level under `IIT_4_0_2026` from `eps = 0.05` to `eps = 0.10` (`0.1516`).
- **H3 (Cross-Version Parity and Invariance) — Confirmed:** 0 / 480 grid diffs (`max |diff| = 1.11e-16`), PR #185 is 1.24x faster with 3.23x lower peak memory, and 0 / 20 invariance checks failed.
