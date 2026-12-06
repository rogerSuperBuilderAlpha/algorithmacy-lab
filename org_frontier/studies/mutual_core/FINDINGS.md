# Findings: the mutual-read core

Hypotheses fixed in [hypotheses.md](hypotheses.md) before computing. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Controls passed: conjunctive triad
whole Φ 2.000000; the `full` variant reproduces `platforms_read_each_other` (whole Φ and top φ) for all six rule
pairs.

## Whole Φ and top φ by variant (mutual reads)

`core` = P1, P2, A2 only; `noA1` = P1, P2, A2, A3; `noA3` = P1, P2, A1, A2; `full` = all five.

| platform rule, shared rule | core whole / top | noA1 whole / top | noA3 whole / top | full whole / top |
|---|---|---|---|---|
| AND, AND | **6.0** / 6.0 | 2.0 / 6.0 | 2.0 / 6.0 | 2.0 / 6.0 |
| OR, OR | **6.0** / 6.0 | 2.0 / 6.0 | 2.0 / 6.0 | 2.0 / 6.0 |
| AND, OR | 0.830075 / 2.0 | 0.415037 / 2.0 | 0.415037 / 2.0 | 0.415037 / 2.0 |
| OR, AND | 0.830075 / 2.0 | 0.415037 / 2.0 | 0.415037 / 2.0 | 0.415037 / 2.0 |
| AND, XOR | 0.830075 / 2.0 | 0 / 2.0 | 0 / 2.0 | 0 / 2.0 |
| OR, XOR | 1.0 / 2.0 | 2.0 / 2.0 | 2.0 / 2.0 | 3.0 / 3.0 |

Reachable states: 5 (core), 6 to 8 (one exclusive party), 9 (full).

## Hypotheses

- H1 (core, AND/AND: whole Φ exactly 6.0): **SUPPORTED**.
- H2 (core, OR/OR equals AND/AND): **SUPPORTED** (both 6.0).
- H3 (noA1, AND/AND: top φ 6.0 with P1P2A2 among the ties): **SUPPORTED** (the one top tie is P1P2A2).
- H4 (noA1 and noA3 agree on whole Φ and top φ in all six rule pairs): **SUPPORTED**.
- H5 (core, OR/XOR: whole Φ > 0): **SUPPORTED** (1.0).

## Post hoc (not pre-registered)

- In the matching forms the three-node core is fully bound by itself (6.0) and each exclusive party that is
  attached lowers the whole to 2.0 while leaving the core's 6.0 unchanged as the strongest unit.
- For OR/XOR the whole grows with the exclusive parties: 1.0 (none), 2.0 (one), 3.0 (both). That is three
  points, not a tested rule.
- Mismatched forms and AND/XOR: the bare core has whole Φ 0.830075, which is exactly twice 0.415037, the
  five-node value for the mismatched forms. This was noticed in the table, not predicted. AND/XOR's whole Φ is
  0.830075 on the core and 0 with either exclusive party.

## Limits

Binary, deterministic, synchronous; three to five nodes; one wiring of the mutual read; ties at 1e-9. The
ratio observation rests on two numbers.

## Reproduce

```sh
python org_frontier/studies/mutual_core/run.py --quick
python org_frontier/studies/mutual_core/run.py --write   # rewrites results/results.json
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every
number is printed by `run.py` or stored in `results/results.json`. No human review is claimed.
