# Findings: cause_mixed_cuts

Hypotheses and predictions were committed first (commit `865cd028`: `hypotheses.md`, `laws.py`, `predictions.json`). All 28 cells were then run with PyPhi pin `b78d0e342`: the cause value at every non-empty set of cut nodes (932 cuts: 452 without the hub, 28 hub alone, 452 hub plus people), plus PyPhi's partitioned forward cause probability at each cut. Numbers are in `results/results.json`.

**Result: all five hypotheses held.**

| | Hypothesis | Held |
|---|---|---|
| H1 | cuts without the hub: π*·log2(uncut/cut likelihood), written from the rules | 452/452 |
| H2 | cuts with the hub plus at least one person (never predicted before) | 452/452 |
| H3 | PyPhi's partitioned forward probability of the present state at s* equals the hand-computed cut likelihood (uncut included) | 960/960 (932 cuts + 28 uncut) |
| H4 | adding the hub to any group of people adds exactly the hub-alone value | 452/452 |
| H5 | hub alone and all-nodes cut match the rule | 56/56 |

Largest difference from the rule: 4.4e-16 (values), 7.8e-16 (forward probabilities). The rule: value(C) = π*·log2(uncut / cut), with uncut = (1 − p)a, and cut = λ × (2^−m if the hub is in C, else a); definitions in `hypotheses.md`.

**What this explains.** The earlier fit π*·log2(a·2^m) for the hub's cut is the likelihood ratio: with the hub's links cut each of the m people becomes a fair coin (factor ½ each, 2^−m in all), while uncut each follows the hub with probability 1 − q (factor a). My failed derivation in `cause_cut_repertoire` normalised the cause repertoire for the cut; the number PyPhi uses is the forward probability, which is not renormalised. The person-group formula of `cause_subset_cuts` is the same ratio with the hub's factor averaged over the cut group (λ instead of 1 − p). Hub plus people multiplies the two ratios, so the values add.

Examples (4-of-2, p = 0.06, q = 0.12): hub alone 0.288111, person 1 alone 0.080432, hub plus person 1 0.368543 (the sum), all five nodes 0.332208. (3-of-3, p = 0.25, q = 0.12): hub alone 0.732161, hub plus all three people 1.110113.

## Limits

- 28 cells, rules with 3 to 5 people, all-ones state, two values each of p and q; cause side only; threshold hub only (parity and conjunctive hubs not covered here).
- The forward-probability reading was found by reading PyPhi's source and printing five numbers in one cell before the hypotheses were committed (disclosed in `hypotheses.md`). It is an account of how PyPhi's number is built, not a statement about why PyPhi uses it.
- No run defects; no cell rerun or dropped. The quick check printed six values from two cells (4-of-2 at p = 0.06, q = 0.12 and 5-of-4 at p = 0.25, q = 0.40) before the full run; nothing was changed afterwards.
