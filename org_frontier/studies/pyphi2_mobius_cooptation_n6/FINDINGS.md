# Findings — Mobius-Form Cooptation Boundary Crossing under PyPhi 2.0 (n = 6)

**Study path:** `org_frontier/studies/pyphi2_mobius_cooptation_n6/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`): 320 grid points (314 resolved, 6 documented `UnresolvedCompositionError` at symmetric `reason` `m = 0.50, 0.75`) + 16 invariance checks in `548.359 s`, peak traced memory `20.191 MB`, `0 / 16` invariance failures (`max_err = 0.0`).
- `wmayner/pyphi` `main` (`bffcf18e`): hit `UnresolvedCompositionError` on symmetric `n = 6` `reason` state-tie escalation after `418.9 s` before per-point guard was added.

## Mobius Twist Sweep (PR #185, Mean `phi_s` across Resolved States)

### `IIT_4_0_2023`
| Mode | `m = 0.0` | `m = 0.25` | `m = 0.50` | `m = 0.75` | `m = 1.0` | Positive at `m = 1.0` |
|---|---:|---:|---:|---:|---:|---:|
| `threat` | 0.0000 | 0.0530 | 0.1133 | 0.1833 | 0.0667 | 1 / 8 |
| `blackmail` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 / 8 |
| `inspiration` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 / 8 |
| `reason` | 0.0000 | 0.0173 | 0.0339 (7/8 res) | 0.2154 (6/8 res) | 0.5342 | 6 / 8 |

### `IIT_4_0_2026`
| Mode | `m = 0.0` | `m = 0.25` | `m = 0.50` | `m = 0.75` | `m = 1.0` | Positive at `m = 1.0` |
|---|---:|---:|---:|---:|---:|---:|
| `threat` | 0.0000 | 0.0023 | 0.0025 | 0.0024 | 0.0019 | 1 / 8 |
| `blackmail` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 / 8 |
| `inspiration` | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 / 8 |
| `reason` | 0.0000 | 0.0173 | 0.0339 (7/8 res) | 0.2154 (6/8 res) | 0.5342 | 6 / 8 |

## Hypothesis Outcomes
- **H1 (Mobius integration emergence):** Partially confirmed. `reason` rises monotonically from `0.0000` at `m = 0.0` to `0.5342` at `m = 1.0` (6 / 8 positive states under both formalisms), whereas majority-gate `inspiration` remains `0.0000` across all twists (consistent with majority-gate collapse seen in Study 10 and Study 16).
- **H2 (Cooptation hierarchy under Mobius twist):** Strongly confirmed. At `m = 1.0` under `IIT_4_0_2026`, `reason` (`0.5342`) exceeds `threat` (`0.0019`) by 279x (and by 8.0x under `IIT_4_0_2023`).
- **H3 (Zero integration when untwisted):** Confirmed. At `m = 0.0`, `phi_s = 0.0` across all 4 modes, 8 states, and both formalisms.
- **H4 (Invariance):** Confirmed on PR #185: 0 / 16 invariance failures (`max_err = 0.0`).
