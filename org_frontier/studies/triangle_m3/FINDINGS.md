# Findings: an exclusive party on every platform

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (6857b51c) before any φ of a seven-node system was
computed; the first run of the full script is the one reported. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: m = 0 reproduces
`platform_triangle`'s k = 3 whole Φ and top φ for all three rule pairs.

## Hypotheses

- H1 (AND/AND whole Φ = 2.0): **REFUTED**, whole Φ is 3.0.
- H2 (AND/AND top φ = 12.0 with P1P2P3A among the top units): **SUPPORTED**, 12.0, tie `P1P2P3A`.
- H3 (OR/OR equals AND/AND): **SUPPORTED**, identical (3.0 whole, 12.0 top).
- H4 (OR/XOR whole Φ = 4.0): **SUPPORTED**, 4.0.
- H5 (OR/XOR top φ = 6.0 with P1P2P3 among the top units): **SUPPORTED**, 6.0, tie `P1P2P3`.
- H6 (full group not among the top units in any system): **SUPPORTED**, `full_bound` is N in all three.

## Whole Φ (top φ and top unit in brackets), with the earlier m values from triangle_exclusive

| exclusive parties m | AND/AND | OR/OR | OR/XOR |
|---|---:|---:|---:|
| 0 (bare triangle) | 12.0 | 12.0 | 1.0 (6.0, P1P2P3) |
| 1 | 2.0 (12.0, P1P2P3A) | 2.0 (12.0, P1P2P3A) | 2.0 (6.0, P1P2P3) |
| 2 | 2.0 (12.0, P1P2P3A) | 2.0 (12.0, P1P2P3A) | 3.0 (6.0, P1P2P3) |
| 3 | **3.0** (12.0, P1P2P3A) | **3.0** (12.0, P1P2P3A) | 4.0 (6.0, P1P2P3) |

Each m = 3 system reaches 18 states. The 3.0 (AND/AND) is reached in the all-ones state, the 3.0 (OR/OR) and the
4.0 (OR/XOR) in the all-zeros state.

## Post hoc (not pre-registered)

- The "2.0 whatever m" pattern from `triangle_exclusive` does not extend: it held at m = 1 and m = 2 and broke at
  m = 3 (3.0). The matching-rule systems now go 12.0, 2.0, 2.0, 3.0 and OR/XOR goes 1.0, 2.0, 3.0, 4.0. With one
  value per m and one triangle size, no formula is justified.
- The triangle with A still scores 12.0 inside every m = 3 system, so the drop to 3.0 is about what the exclusive
  parties do to the whole, not a change in the core.

## Not tested

Exclusive parties on only some platforms at m = 3 with different rule pairs, exclusive parties with their own rule,
k = 4 triangles with exclusive parties (n = 8).
