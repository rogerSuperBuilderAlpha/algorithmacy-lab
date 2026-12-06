# Findings: cause_effect_link_cuts

Hypotheses and predictions were committed first (commit `c26c18f5`: `hypotheses.md`, `laws.py`, `predictions.json`). All 20 cells were then run with PyPhi pin `b78d0e342`: cause and effect value, and PyPhi's partitioned forward probability, at every non-empty set of the 2m links hub→j and j→hub (2796 link sets). Numbers are in `results/results.json`.

**Result: all five hypotheses held.**

| | Hypothesis | Held |
|---|---|---|
| H1 | cause value = (P/D)·log2(P / cut likelihood), per-link rule | 2796/2796 |
| H2 | effect value = P·log2(P / cut likelihood) | 2796/2796 |
| H3 | PyPhi's partitioned probability equals the hand-computed cut likelihood, both sides | 5592/5592 |
| H4 | cutting one link hub→j gives the same value for every person j (also people off in the past); j→hub for an off person is 0 on the cause side | 92/92 |
| H5 | values add across the two link families (hub→people and people→hub) on both sides | 2388/2388 |

Largest difference from the rule: 1.3e-15 (cause), 4.0e-15 (effect), 6.7e-16 (probabilities). Notation and the rule are in `hypotheses.md`.

**What this adds.** The node cuts of the earlier studies are special cases: cutting all links of the hub is the m links hub→j together, cutting a person is that person's one link j→hub. The new part is that the two kinds of link behave differently: cutting hub→j hurts the likelihood of the present state whether person j was on or off in the specified past (person j copies the hub either way), while cutting j→hub changes nothing on the cause side for a person who is off in the past.

Examples (4-of-2, p = 0.07, q = 0.10; cause, effect): link hub→1 alone 0.074529, 0.517425; link hub→3 alone (person 3 is off in the past) 0.074529, 0.517425; link 1→hub alone 0.078687, 0.0; link 3→hub alone 0.0, 0.0; all four hub→j links 0.298116, 2.069699; all eight links 0.341360, 2.369926.

## Limits

- 20 cells, rules with 3 and 4 people, all-ones state, two values each of p and q; threshold hub only.
- Link sets are limited to hub↔person links; the people have no links to each other in this system.
- The system value PyPhi reports is a minimum over its own list of partitions and is not predicted here.
- No run defects; no cell rerun or dropped. The quick check printed two cells (3-of-2 at p = 0.07, q = 0.10 and 4-of-3 at p = 0.20, q = 0.35, one link set each) before the full run; nothing was changed afterwards.
