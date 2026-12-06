# A plateau that lasts until the memory becomes pure guesswork

*We looked for where the loose reading's score starts to fall between a 30% and 50% chance of seeing the memory flipped. It does not fall anywhere on the way: it stays exactly the same at 35%, 40% and 45%, and drops in one step at 50%.*

## The question

In the [last post](2026-11-28-when-the-view-is-mostly-static.md), the loose reading's whole-group score was flat up to a 30% flip chance and then fell to exactly one eighth or one half of that at 50%. We wanted to know where in between it falls, and whether it is a step or a slope.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

The same setup: a coordinator, three people and the memory, two readings (strict and loose), two rule pairs, with the coordinator misreading 10% of the time. Flip chances of 35%, 40% and 45%: 12 cases. As a check, we first reproduced the 30% results.

## What we found

Whole-group Φ:

| reading | rule pair | 30% flip | 35% | 40% | 45% | 50% flip |
|---|---|---:|---:|---:|---:|---:|
| strict | (3,1) | 0.000621 | 0.000654 | 0.000684 | 0.000712 | 0.000737 |
| strict | (2,1) | 0.016877 | 0.017778 | 0.018630 | 0.019418 | 0.020127 |
| loose | (3,1) | 0.0057823642 | 0.0057823642 | 0.0057823642 | 0.0057823642 | 0.000723 |
| loose | (2,1) | 0.0226255853 | 0.0226255853 | 0.0226255853 | 0.0226255853 | 0.011313 |

Four of six predictions held and two were refuted.

**Refuted.** We predicted the loose (3,1) value at 45% would already be below the plateau. It equals the plateau. We predicted the memory would be the strongest group by itself in at most 6 of the 12 cases; it is in 8.

**What held.** The loose values at 35%, 40% and 45% all sit exactly on the plateau, with none at the 50% level, so the fall is a step. The strict reading rises at every point for both rule pairs.

**Seen afterward.** The fall is a jump at the very end of the range. At 50% the people's view of the memory is independent of the memory, and we did not test whether the same drop happens just above 50%. Also, for the loose (3,1) case the strongest group switches from the coordinator, three people together to the memory alone between 40% and 45%, while the whole-group score does not change. The strict (2,1) case switches in the same interval while its score keeps rising smoothly. The score of the single state we use in the quick automated check (0.000826 for loose (3,1) at 45%) is a one-state value, not the whole-group score. Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

In these models the loose reader's score is a plateau that survives any noisy view and only changes once the view carries no information at all. This is about these models, not about real organisations.

## Limits

Independent flips for each person, three new flip levels, one kind of memory, two rule pairs, three people, a 10% coordinator misreading. We did not go above 50%.

## The code

- Study: [org_frontier/studies/noisy_readers_edge/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/noisy_readers_edge)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_edge/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_edge/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/noisy_readers_edge/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
