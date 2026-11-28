# The tie between all splits is not just an AND thing, and the ring has a few tied splits of its own

*We checked whether the "every split costs the same" result from the last post holds for other rules and for the ring. All five predictions held.*

## The question

We found that in a fully connected group where everyone follows the same rule (everyone requires all the others to be yes), every
possible way of splitting the group has exactly the same adjusted cost, so the split the software reports is only the biggest of a
big tie. Is that a quirk of that one rule? We guessed that the "any yes will do" version would tie in exactly the same way, and that the
mismatched-rules group and the ring would not tie completely.

## What we ran

We scored every split on its own for three kinds of group, with three, four and five platforms each: the fully connected group
where everyone needs only one yes (everyone saying no), the fully connected group where platforms need all yes but the shared party
needs only one yes (everyone saying yes), and the ring (everyone needing all yes) where each platform watches only the shared party and its neighbour. That
is 150, 1061 and 7896 splits per group. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a
claim that anything is alive or aware. The predictions were written down first.

## What we found

All five predictions held.

| group | splits tying for the lowest adjusted cost | reported score | lowest raw cost of any split |
|---|---|---|---|
| fully connected, "any yes" rule, 3 / 4 / 5 platforms | all of them (150 / 1061 / 7896) | 12 / 20 / 30 | 3 / 4 / 5 |
| fully connected, mismatched rules, 3 / 4 / 5 platforms | exactly one (A against all the platforms) | 0.192645 / 0.093109 / 0.045804 | the same |
| ring, 3 / 4 / 5 platforms | 6 / 8 / 5 | 5 / 5 / 6 | 2 at every size |

In every one of the nine groups, the reported score is the largest raw cost among the tied splits.

## What it means

Where the fully connected group follows matching rules, the score k × (k + 1) is the biggest of a complete tie, not the price of a
cheapest break. The ring has a handful of tied splits, and the score we have been quoting, 5, 5, 6, is the biggest of those. But the
mismatched group's tiny scores are the real thing: one split is strictly cheapest, and its cost is the score. Added after the
fact: the ring's split shape we described earlier is one of several tied shapes, and the next study, [the ring's tied splits](2026-11-28-ring-tied-splits.md), lists them. We did not check
other rules or states.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/cut_ties/`](../../org_frontier/studies/cut_ties/), with the predictions in `hypotheses.md` and every number
in `results/results.json`.
