# Findings: cause_subset_cuts

Hypotheses and predictions were committed first (commit `54233e08`: `hypotheses.md`, `laws.py`, `predictions.json`). All 28 cells were then run with PyPhi pin `b78d0e342`: the cause value at the cut of every group of people (all 612 non-empty groups) and at the hub's cut, using the system state from `system_intrinsic_information`. Numbers are in `results/results.json`.

**Result: all six hypotheses held.**

| | Hypothesis | Held |
|---|---|---|
| H1 | group with at least one on person: value = π*·log2((1 − p)/λ), λ = ρ(1 − 2p) + p, ρ = P(Bin(s, ½) ≥ t) (derived) | 524/524 |
| H2 | group of only off people: value exactly 0 (derived) | 88/88 |
| H3 | hub's cut = π*·log2(a·2^m) (post-hoc fit from `cause_cut_repertoire`, new grid) | 28/28 |
| H4 | every group with an on person has a strictly positive value | 524/524 |
| H5 | adding an on person never lowers a group's value, adding an off person never raises it | 1348/1348 pairs |
| H6 | the largest group value is at the group of exactly the on people, value π*·log2((1 − p)/(2^−k(1 − 2p) + p)) | 28/28 |

Notation as in `hypotheses.md`. Largest difference from the closed form: 4.4e-16 (H1), 5.6e-16 (H3); largest value among off-only groups 2.1e-17. Smallest positive group value 0.002448.

Example, 4-of-2 at p = 0.08, q = 0.15: person 1 alone 0.076858; people 1 and 2 together 0.145518 (the largest); people 1, 3, 4 together 0.015275; person 3 or 4 alone, or both, exactly 0; all four people (Cut P) 0.042342; hub's cut 0.267532. Adding off person 3 to {1,2} lowers the value from 0.145518 to 0.076858 (the same as person 1 alone), which H5 allows.

## Post-hoc (observed after the run, not hypothesised)

The hub's cut value exceeded every people-group value in 23 of 28 cells (ratio of hub's cut to largest group from 0.60 to 4.52). Not tested as a hypothesis and the five exceptions were not examined.

## Limits

- 28 cells, rules with 4 or 5 people, all-ones state, two values each of p and q. Groups of people only, plus the hub alone; cuts that include the hub together with people are not covered.
- H3 does not explain the hub formula; it only shows the earlier fit was not an accident of the first grid.
- Cause side only. No run defects; no cell rerun or dropped. The quick check printed two cells (4-of-2 at p = 0.08, q = 0.15 and 5-of-3 at p = 0.20, q = 0.33) before the full run, all matching; nothing was changed afterwards.
- A first draft of the cut-matrix helper in `run.py` had the 0/1 convention reversed; I caught it by reading the code against `cause_cut_repertoire` before running anything, so no result came from the wrong version.
