# The mirror of every five-party veto vote gives the same numbers, in all 12 cases

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Hypotheses were committed first (`58841992`, `hypotheses.md`). The six
`veto_hybrids` rules were mirrored to their complement-quota rules (weights, W − q + 1) and run at η = 0.05 and 0.2
(12 six-node cases, no exploration runs); the comparison values are the stored `veto_hybrids` rows. Control gate
passed. Results: `results/results.json`.

**Scores: H1–H6 all supported.**

- **H1 SUPPORTED.** Whole Φ identical in 12 of 12 cases (largest relative difference 7.0e-14).
- **H2 SUPPORTED.** Top φ identical in 12 of 12 (same largest difference).
- **H3 SUPPORTED.** Tie sets identical in 12 of 12: {S,P1} for V1, V2, V3; {S,P1,P2} for D1, D2; all six nodes for AND5.
- **H4 SUPPORTED.** The generalized R of each mirror equals the original's: 15, 11, 5, 1, 7, 4 for V1, V2, V3, AND5, D1, D2.
- **H5 SUPPORTED.** The mirror of AND5 (any one of five) has ratio 1.000000 and the full group in its top tie set at both η.
- **H6 SUPPORTED.** Longest case 191.2 s of wall time (the cases ran in parallel).

| mirror | whole Φ, η = 0.05 | top φ, η = 0.05 | whole Φ, η = 0.2 | top φ, η = 0.2 |
|---|---:|---:|---:|---:|
| V1 (4,1,1,1,1) q4 | 0.003253 | 0.879694 | 0.006136 | 0.541590 |
| V2 (3,1,1,1,1) q3 | 0.000400 | 0.879276 | 0.003067 | 0.527703 |
| V3 (2,1,1,1,1) q2 | 0.017237 | 0.867367 | 0.028658 | 0.444381 |
| AND5 (1,1,1,1,1) q1 | 3.582603 | 3.582603 | 1.110953 | 1.110953 |
| D1 (3,3,1,1,1) q3 | 0.000209 | 1.671220 | 0.001592 | 0.860989 |
| D2 (2,2,1,1,1) q2 | 0.014224 | 1.659311 | 0.023439 | 0.777667 |

## Post-hoc (stored but not pre-registered)

In 12 of 12 cases the mirror's top state is the exact complement of the original's: the original's best state is all
six nodes "yes", the mirror's is all six "no". That is what the label swap predicts; it was not a pre-registered check.

## Limits

One model (parties copy S, probe 464 input noise), two η, six rules, five parties. The identity is checked, not
proven. It means the veto results already published (whole Φ varying 40-fold at η = 0.05 across V1, V2, V3) hold
equally for the "one loud voice or a quorum" rules.

## Reproduce

```sh
python org_frontier/studies/veto_mirror/run.py --quick   # CI, ~5 s (R of each rule and its mirror, no PyPhi)
python org_frontier/studies/veto_mirror/run.py --write   # about 4 minutes on 8 idle cores
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` or stored in `results/`. No human review is claimed.
