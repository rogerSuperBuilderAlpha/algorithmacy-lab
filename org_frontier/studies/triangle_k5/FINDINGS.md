# Findings: triangle k = 5

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed before any six-node φ was computed (no earlier
quick run was looked at). All numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin
`b78d0e342`), PHI_EPS = 1e-9. Control passed: the k = 4 complete AND/AND system gives whole Φ 20.0 with this
study's code.

## Hypotheses

- H1 (complete, AND/AND, whole Φ = 30.0): **SUPPORTED**, 30.0.
- H2 (complete, OR/OR, whole Φ = 30.0): **SUPPORTED**, 30.0.
- H3 (full group among the top units in both): **SUPPORTED**, `full_bound` Y for both.
- H4 (ring, AND/AND, whole Φ = 5.0): **REFUTED**, 6.0.
- H5 (complete, AND/OR, 0 < whole Φ < 0.093109): **SUPPORTED**, 0.045804.
- H6 (complete, OR/XOR, whole Φ ≤ 1.0): **SUPPORTED**, 1.0.

## Whole Φ at k = 5 (top φ in brackets when different)

| wiring | AND/AND | OR/OR | AND/OR | OR/AND | OR/XOR |
|---|---:|---:|---:|---:|---:|
| complete | 30.0 | 30.0 | 0.045804 (20.0) | 0.045804 (20.0) | 1.0 (20.0) |
| ring | 6.0 | 6.0 | 0.045804 (2.0) | 0.045804 (2.0) | 3.0 |

Complete wiring across k, from `platform_triangle` and this study (matching rules): 6.0 (k = 2), 12.0 (k = 3),
20.0 (k = 4), 30.0 (k = 5), which is k(k + 1) at four points, the last one predicted in advance. Ring wiring
(matching rules): 5.0 (k = 3), 5.0 (k = 4), 6.0 (k = 5).

## Post hoc (not pre-registered)

- Mismatched AND/OR and OR/AND whole Φ: 0.192645 (k = 3), 0.093109 (k = 4), 0.045804 (k = 5); consecutive ratios
  0.483 and 0.492, so roughly halving per added platform (three points).
- In the mismatched complete cells the strongest unit is the platforms alone, with φ 6.0, 12.0, 20.0 at k = 3, 4,
  5, which equals the complete-wiring whole Φ at k − 1 (k(k − 1)).

## Limits

Binary, deterministic, synchronous; one shared party; n = 6 is the largest system run; complete and ring wirings
only; ties at 1e-9. k(k + 1) is an observed pattern at four points, not a derived law.
