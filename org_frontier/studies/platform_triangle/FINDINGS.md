# Findings: platform triangle

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed before any φ of these systems was computed. A
two-system `--quick` run (k = 3, AND/AND and OR/XOR, both wirings) was seen before the full run. All numbers from
`run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: the
k = 2 complete wiring reproduces `mutual_core` core whole Φ and top φ for all six rule pairs.

## Hypotheses

- H1 (triangle k = 3 AND/AND whole Φ > 6.0): **SUPPORTED**, 12.0.
- H2 (OR/OR equals AND/AND at k = 3 and k = 4): **SUPPORTED**, 12.0 = 12.0 and 20.0 = 20.0.
- H3 (full group among the top units, k = 3, AND/AND and OR/OR): **SUPPORTED**, `full_bound` Y for both.
- H4 (ring k = 3 AND/AND below triangle k = 3 AND/AND): **SUPPORTED**, 5.0 < 12.0.
- H5 (triangle k = 3 non-zero in ≥ 4 of 6 rule pairs): **SUPPORTED**, 6 of 6.
- H6 (triangle k = 4 AND/AND ≥ k = 3): **SUPPORTED**, 20.0 ≥ 12.0.

## Whole Φ (top φ in brackets when different)

| wiring | k | AND/AND | OR/OR | AND/OR | OR/AND | AND/XOR | OR/XOR |
|---|---:|---:|---:|---:|---:|---:|---:|
| triangle | 3 | 12.0 | 12.0 | 0.192645 (6.0) | 0.192645 (6.0) | 1.0 (6.0) | 1.0 (6.0) |
| ring | 3 | 5.0 | 5.0 | 0.192645 (2.0) | 0.192645 (2.0) | 1.0 (2.0) | 1.0 (2.0) |
| triangle | 4 | 20.0 | 20.0 | 0.093109 (12.0) | 0.093109 (12.0) | 0.372438 (2.0) | 1.0 (12.0) |
| ring | 4 | 5.0 | 5.0 | 0.093109 (2.0) | 0.093109 (2.0) | 1.0 (2.0) | 3.0 |

In the matching-rule cells the whole group is the strongest unit. In the other triangle cells the strongest
unit is the platforms alone (P1P2P3 at k = 3, P1P2P3P4 at k = 4), except AND/XOR at k = 4 where four
platform-plus-party pairs tie at 2.0. For the ring at k = 4, OR/XOR is the one mismatched cell where the whole
group is the strongest unit (3.0).

## Post hoc (not pre-registered)

- Complete wiring with matching rules: 6.0 (k = 2, `mutual_core`), 12.0 (k = 3), 20.0 (k = 4). That is
  k(k + 1) at the three points we have; three points do not establish a law.
- The ring does not grow with k: 5.0 at both k = 3 and k = 4.
- The mismatched value falls as k grows (0.192645 at k = 3, 0.093109 at k = 4) for the AND/OR and OR/AND pairs
  in both wirings.

## Limits

Binary, deterministic, synchronous; one shared party; k ≤ 4 (n ≤ 5); complete and ring wirings only; ties at 1e-9.
