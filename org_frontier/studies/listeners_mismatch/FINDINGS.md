# Findings: listeners on the mismatched-rule triangle

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ded70af6) before any φ of these systems was computed;
the first run of the full script is the one reported. All numbers from `run.py --write` (results/results.json), PyPhi
IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: m = 0 reproduces `platform_triangle`'s k = 3 whole Φ
(0.192645) and top φ (6.0) for both pairs.

## Hypotheses

- H1 (whole Φ at m = 1 at most the bare 0.192645): **SUPPORTED**, equal to it.
- H2 (top φ exactly 6.0 with P1P2P3 among the top units, m = 1, 2, 3, both pairs): **SUPPORTED**.
- H3 (AND/OR equals OR/AND at every m): **SUPPORTED**, identical.
- H4 (AND/OR whole Φ at m = 3 larger than at m = 2): **REFUTED**, both 0.192645.
- H5 (whole Φ above 1e-6 in all six systems): **SUPPORTED**.

## Whole Φ (top φ is 6.0 on P1P2P3 in every row)

| listeners m | AND/OR | OR/AND | reachable states |
|---|---:|---:|---:|
| 0 (bare) | 0.192645 | 0.192645 | 6 |
| 1 | 0.192645 | 0.192645 | 8 |
| 2 | 0.192645 | 0.192645 | 11 |
| 3 | 0.192645 | 0.192645 | 18 |

The positive state is all-ones for AND/OR and all-zeros for OR/AND, one state per system. The full group is not among
the top units in any m ≥ 1 system. The values agree to the last digit (0.19264507794239583).

## Post hoc (not pre-registered)

- With matching rules the listeners cut the whole from 12.0 to 2.0 (then 2.0, 3.0). With mismatched rules they leave
  it exactly where it was. So whatever sets the mismatched value does not involve the listeners at all, and the
  matching-rule drop is not a general effect of attaching a listener. Two rule-pair families and one triangle size
  only; no mechanism is claimed.

## Not tested

Listeners with rules of their own, OR/XOR with listeners beyond m = 3, k = 4 triangles with listeners.
