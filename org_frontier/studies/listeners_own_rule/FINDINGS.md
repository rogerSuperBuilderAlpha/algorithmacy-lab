# Findings: listeners with a rule of their own

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ec261a80) before any φ of these systems was computed. All
numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: the
copy-listener m = 1 AND/OR system reproduces whole Φ 0.192645 and top φ 6.0.

Disclosure: the first full run crashed in the print helper (a missing field) after the computation and before any output was
seen; I fixed the field and reran. No result was seen before the rerun.

## Hypotheses

- H1 (whole Φ differs from 0.192645 in at least one system): **REFUTED**, all six equal it.
- H2 (top φ exactly 6.0 with P1P2P3 among top units, all six): **SUPPORTED**.
- H3 (whole Φ above 1e-6 in all six): **SUPPORTED**.
- H4 (AND-rule and OR-rule families equal at each m): **SUPPORTED**, identical.
- H5 (whole Φ at m = 3 at most 12.0): **SUPPORTED**, 0.192645.

| listeners m | AND(Pi, A) listener | OR(Pi, A) listener | reachable states (AND / OR) |
|---|---:|---:|---|
| 1 | 0.192645 | 0.192645 | 8 / 9 |
| 2 | 0.192645 | 0.192645 | 10 / 12 |
| 3 | 0.192645 | 0.192645 | 19 / 16 |

All values equal 0.19264507794239583; top φ is 6.0 on P1P2P3 in every system. The own-rule listeners do change which states are
reachable (copy listeners gave 8, 11, 18 states at m = 1, 2, 3), but not the whole Φ.

## Post hoc (not pre-registered)

- Across copy listeners (k = 3, 4) and two kinds of own-rule listeners (k = 3), the mismatched triangle's whole Φ has never moved
  with listeners. Whatever sets that value does not depend on what the listeners do. Rule pair AND/OR only for the own-rule case.

## Not tested

OR/AND with own-rule listeners, listeners that read other listeners, XOR listener rules, matching-rule triangles with own-rule
listeners, k = 4.
