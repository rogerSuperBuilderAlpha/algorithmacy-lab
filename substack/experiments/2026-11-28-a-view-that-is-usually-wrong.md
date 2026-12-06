# When each person's view of the memory is usually wrong, the loose reading's score disappears

*We pushed the chance of seeing the memory flipped past 50%, so that each person's view is more often wrong than right. The loose reading's score, which sat on a plateau up to 45%, fell to exactly zero at 55%, 60% and 70%, and only came back at 90%.*

## The question

In the [last post](2026-11-28-a-plateau-that-ends-at-the-edge.md), the loose reading's whole-group score was flat up to a 45% flip chance and dropped in one step at 50%, where the view tells a person nothing. We wanted to know whether the plateau comes back once the view is wrong more often than right.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

The same setup: a coordinator, three people and the memory, two readings (strict and loose), two rule pairs, with the coordinator misreading 10% of the time. Flip chances of 55%, 60%, 70% and 90%: 16 cases. As a check, we first reproduced the 50% results.

## What we found

Whole-group Φ:

| reading | rule pair | 50% flip | 55% | 60% | 70% | 90% |
|---|---|---:|---:|---:|---:|---:|
| strict | (3,1) | 0.000737 | 0.000760 | 0.000778 | 0.000805 | 0.000825 |
| strict | (2,1) | 0.020127 | 0.022016 | 0.025461 | 0.025461 | 0.025461 |
| loose | (3,1) | 0.000723 | 0 | 0 | 0 | 0.000489 |
| loose | (2,1) | 0.011313 | 0 | 0 | 0 | 0.010443 |

Three of six predictions held and three were refuted.

**Refuted.** We predicted the loose plateau would be back at 55%, and at 70% and 90%. Instead the loose score is exactly 0 at 55%, 60% and 70% for both rule pairs, and at 90% it is a different small value, not the plateau. We also predicted the strict (2,1) score would keep rising at every step; it stops at 0.025461 from 60% onward, equal to every digit we compared.

**What held.** The strict (2,1) score at 55% is above its 50% value. The strict (3,1) score rises at every step. The memory alone is the strongest group in 13 of the 16 cases, above our floor of 8.

**Seen afterward.** The loose scores at 90% (0.000489 and 0.010443) are close to, but not equal to, the strict scores at 10% (0.000486 and 0.010431); we did not test why. At 90% the strongest group for three of the four cases is the coordinator and the three people together, with the same strength (1.351981) each time. The score of the single state used in the quick automated check (0.022035 for strict (2,1) at 70%) is a one-state value, not the whole-group score. Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

In these models the loose reader's plateau is specific to views that are right more often than wrong. A view that is usually wrong gives no whole-group score at all until it becomes almost always wrong. This is about these models, not about real organisations.

## Limits

Independent flips for each person, four flip levels above 50%, one kind of memory, two rule pairs, three people, a 10% coordinator misreading. We did not look between 70% and 90%.

## The code

- Study: [org_frontier/studies/noisy_readers_beyond/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/noisy_readers_beyond)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_beyond/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_beyond/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/noisy_readers_beyond/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
