# Findings: effect_group_cuts

Hypotheses and predictions were committed first (commit `ce4ea682`: `hypotheses.md`, `laws.py`, `predictions.json`). All 28 cells were then run with PyPhi pin `b78d0e342`: the effect value at every non-empty set of cut nodes (804 cuts: 388 without the hub, 28 hub alone, 388 hub plus people), PyPhi's partitioned effect probability at each cut, and the cause value at the hub's cut. Numbers are in `results/results.json`.

**Result: all five hypotheses held.**

| | Hypothesis | Held |
|---|---|---|
| H1 | effect value(C) = P·log2(P / P_C), written from the rules | 804/804 |
| H2 | no-hub cuts: exactly 0 when s ≤ m − k, positive otherwise | 388/388 (192 zeros, 196 positives) |
| H3 | effect state all-ones, and PyPhi's partitioned probability equals the hand-computed P_C | 832/832 (804 cuts + 28 uncut and state) |
| H4 | at the hub's cut, effect / cause = D | 28/28 |
| H5 | with the hub, adding people never lowers the value; unchanged exactly when s ≤ m − k | 388/388 |

Largest difference from the rule: 1.8e-14 (values), 2.7e-15 (probabilities). Definitions in `hypotheses.md`.

**What this adds.** The effect side is the same likelihood ratio as the cause side, weighted differently: P on the effect side, P/D on the cause side. Only the people's contribution differs: on the effect side the present people are all on, so cutting up to m − k of them changes nothing; on the cause side the past has only k people on. At the hub's cut the two log-ratios coincide, so effect / cause = D exactly. D < 1 in 5 of the 28 cells (all k = m, four of them with q = 0.30), where the cause side is the larger one at the hub's cut: for example 3-of-3, p = 0.18, q = 0.30: cause 0.532216, effect 0.409593, D = 0.7696.

Examples (4-of-2, p = 0.04, q = 0.08): hub alone effect 2.420026 (cause 0.313929, D = 7.708829); people 1, 2, 3 together 0.126601; people 1 and 2 together exactly 0 (two uncut people are still on and two are enough); all five nodes 2.773179.

## Limits

- 28 cells, rules with 3 to 5 people, all-ones state, two values each of p and q; threshold hub only.
- The rule was found by exploration in one cell (seven cuts; disclosed in `hypotheses.md`, 4-of-2 at p = 0.08, q = 0.15) and then tested on a grid that does not contain that cell.
- This study does not say which cut PyPhi reports for a whole-system value (that is the minimum over cuts and involves normalisation); only the value at a named cut.
- No run defects; no cell rerun or dropped. The quick check printed six values from two cells (4-of-2 at p = 0.04, q = 0.08 and 5-of-3 at p = 0.18, q = 0.30) before the full run; nothing was changed afterwards.
