# Findings — Mixed-Arity Ternary Platform Cooptation under PyPhi 2.0 (n = 4, alphabet (3, 2, 2, 2))

**Study path:** `org_frontier/studies/pyphi2_multivalued_cooptation_n4/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`)
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`)

## Runtime, Memory, and Parity

| Target | Evaluations | Runtime (s) | Peak Traced Memory (MB) | Invariance Failures |
|---|---:|---:|---:|---:|
| `main` (`bffcf18e`) | 480 SIA + 16 inv | 22.569 | 21.987 | 0 / 16 (`max_err = 0.0`) |
| PR #185 (`20f48af6`) | 480 SIA + 16 inv | 8.038 | 3.883 | 0 / 16 (`max_err = 0.0`) |

- **Cross-version parity:** 0 / 480 grid discrepancies above `1e-12` (`max |diff| = 6.66e-16`).
- **PR #185 speedup and memory:** 2.81x faster runtime, 5.66x lower peak traced memory.

## Coupling Sweep (Mean `phi_s` and Positive States out of 24)

### `IIT_4_0_2023`
| Regime | `c = 0.0` | `c = 0.25` | `c = 0.50` | `c = 0.75` | `c = 1.0` | Positive at `c = 1.0` |
|---|---:|---:|---:|---:|---:|---:|
| `reciprocal_reason` | 0.0000 | 0.0000 | 0.0093 | 0.1985 | 0.7717 | 19 / 24 |
| `coercive_threat` | 0.0000 | 0.0000 | 0.0000 | 0.0067 | 0.0328 | 2 / 24 |

### `IIT_4_0_2026`
| Regime | `c = 0.0` | `c = 0.25` | `c = 0.50` | `c = 0.75` | `c = 1.0` | Positive at `c = 1.0` |
|---|---:|---:|---:|---:|---:|---:|
| `reciprocal_reason` | 0.0000 | 0.0000 | 0.0093 | 0.1939 | 0.3614 | 19 / 24 |
| `coercive_threat` | 0.0000 | 0.0000 | 0.0000 | 0.0067 | 0.0223 | 2 / 24 |

## Hypothesis Outcomes
- **H1 (Coupling-driven integration):** Confirmed. Under `reciprocal_reason`, mean `phi_s` rises from `0.0000` at `c = 0.0` to `0.7717` (`IIT_4_0_2023`) and `0.3614` (`IIT_4_0_2026`) at `c = 1.0`, with a sharp onset between `c = 0.50` (1 / 24 positive states) and `c = 0.75` (19 / 24 positive states).
- **H2 (Regime asymmetry):** Confirmed. At `c = 1.0` under `IIT_4_0_2026`, `reciprocal_reason` (`0.3614`, 19 / 24 positive states) exceeds `coercive_threat` (`0.0223`, 2 / 24 positive states) by 16.2x (and by 23.5x under `IIT_4_0_2023`).
- **H3 (Zero integration when decoupled):** Confirmed. At `c = 0.0`, `phi_s = 0.0` across all 24 states under both regimes and both formalisms.
- **H4 (Mixed-arity invariance and parity):** Confirmed. 0 / 480 cross-version diffs (`max |diff| = 6.66e-16`), 0 / 16 unit-permutation and mixed-arity state-relabeling invariance failures on both `main` and PR #185.
