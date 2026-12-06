# Where the loose reading switches back on, and why it does not do so smoothly

*We looked at flip chances of 75%, 80% and 85%, between the 70% where the loose reading's score was zero and the 90% where it was back. The two rule pairs switch on at different points, and one of them is higher at 85% than at 90%.*

## The question

In the [last post](2026-11-28-a-view-that-is-usually-wrong.md), the loose reading's whole-group score was exactly zero at 55%, 60% and 70% flip chances, and positive again at 90%. We wanted to know where in between it comes back.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

The same setup: a coordinator, three people and the memory, two readings (strict and loose), two rule pairs, with the coordinator misreading 10% of the time. Flip chances of 75%, 80% and 85%: 12 cases. As a check, we first reproduced the 90% results.

## What we found

Whole-group Φ:

| reading | rule pair | 70% flip | 75% | 80% | 85% | 90% flip |
|---|---|---:|---:|---:|---:|---:|
| strict | (3,1) | 0.000805 | 0.000814 | 0.000820 | 0.000823 | 0.000825 |
| strict | (2,1) | 0.025461 | 0.025461 | 0.025461 | 0.025461 | 0.025461 |
| loose | (3,1) | 0 | 0 | 0.000561 | 0.000524 | 0.000489 |
| loose | (2,1) | 0 | 0 | 0 | 0.017006 | 0.010443 |

Four of six predictions held and two were refuted.

**Refuted.** We predicted the loose scores at 80% and 85% would be no higher than the 90% score. The (3,1) pair is 0.000561 at 80% against 0.000489 at 90%, and the (2,1) pair is 0.017006 at 85% against 0.010443 at 90%. We also predicted the memory alone would be the strongest group in at most 6 of the 12 cases; it is in 9.

**What held.** The loose score is still zero at 75% for both pairs and positive at 85% for both. The strict (2,1) score is the same 0.025461 at every flip chance in the table. The strict (3,1) score rises at every step.

**Seen afterward.** The (3,1) pair switches on between 75% and 80% and then falls steadily; the (2,1) pair switches on between 80% and 85% at a higher value than it has at 90%. We only know the points we tried. At 85% the strongest group is the coordinator with the three people in three of the four cases, and we did not test why. Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

In these models the loose reading's score does not return gradually as the view becomes more wrong: it switches on at a point that depends on the rule pair, and then falls back. This is about these models, not about real organisations.

## Limits

Independent flips for each person, three flip levels in a narrow range, one kind of memory, two rule pairs, three people, a 10% coordinator misreading. The exact switch-on points are not located.

## The code

- Study: [org_frontier/studies/noisy_readers_fine/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/noisy_readers_fine)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_fine/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_fine/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/noisy_readers_fine/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
