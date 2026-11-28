# Findings: triangle with exclusive parties

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (6b8cbfbe) before any φ of these systems was
computed; the first run of the full script is the one reported. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: m = 0 reproduces
`platform_triangle`'s k = 3 whole Φ and top φ for all three rule pairs (12.0 / 12.0, 12.0 / 12.0, 1.0 / 6.0).

## Hypotheses

- H1 (m = 1 AND/AND whole Φ = 2.0): **SUPPORTED**, 2.0.
- H2 (m = 1 AND/AND top φ = 12.0 with P1P2P3A among the top units): **SUPPORTED**, 12.0, tie `P1P2P3A`.
- H3 (m = 2 AND/AND whole Φ = 2.0): **SUPPORTED**, 2.0.
- H4 (OR/OR equals AND/AND at m = 1, 2): **SUPPORTED**, identical (2.0 whole, 12.0 top).
- H5 (OR/XOR whole Φ 2.0 at m = 1, 3.0 at m = 2): **SUPPORTED**, 2.0 and 3.0.

## Whole Φ (top φ and top unit in brackets)

| exclusive parties m | AND/AND | OR/OR | OR/XOR |
|---|---:|---:|---:|
| 0 (bare triangle) | 12.0 | 12.0 | 1.0 (6.0, P1P2P3) |
| 1 | 2.0 (12.0, P1P2P3A) | 2.0 (12.0, P1P2P3A) | 2.0 (6.0, P1P2P3) |
| 2 | 2.0 (12.0, P1P2P3A) | 2.0 (12.0, P1P2P3A) | 3.0 (6.0, P1P2P3) |

In every m ≥ 1 system `full_bound` is false: the full group is no longer among the top units, the triangle inside
it is. The two-platform core shows the same shape (`mutual_core`: 6.0 → 2.0 with the core staying at 6.0).

## Post hoc (not pre-registered)

- The "2.0" after attaching exclusive parties equals the k = 2 value of the two-platform case, and does not depend on
  the number of platforms (three here, two there) or on whether one or two platforms get an exclusive party. Only
  three rule pairs and one triangle size were tested, so this is a pattern, not a law.
- The OR/XOR ladder (1.0, 2.0, 3.0) matches `mutual_core`'s, again with three platforms instead of two.

## Not tested

Exclusive parties on all three platforms (m = 3), exclusive parties that listen to something other than their own
platform, and k = 4 triangles.
