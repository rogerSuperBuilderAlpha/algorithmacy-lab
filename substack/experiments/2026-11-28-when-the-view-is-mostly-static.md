# When each person's view of the memory is mostly static, the loose reading drops by exactly half, or an eighth

*We raised the chance that each person sees the coordinator's memory flipped to 30% and then 50%, which is pure guessing. Up to 30% the loose reading's score did not move at all. At 50% it fell to exactly one half or one eighth of that value, depending on the rule pair.*

## The question

In the [last post on noisy readers](2026-11-28-a-smudged-view-of-the-memory.md), each person saw the coordinator's memory flipped with probability 10% or 20%. The open question was what happens at higher flip rates, where at 50% the memory tells a person nothing at all.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

The same setup as before: a coordinator, three people and the memory, two readings (strict: "yes only if the coordinator said yes and the memory looks on"; loose: "yes if the coordinator said yes or the memory looks on"), two rule pairs, with and without 10% misreading by the coordinator. Flip chances of 30% and 50%: 16 cases. As a check, we first reproduced the earlier 10% results.

## What we found

Whole-group Φ, with 10% coordinator misreading:

| reading | rule pair | 20% flip | 30% flip | 50% flip |
|---|---|---:|---:|---:|
| strict | (3,1) | 0.000554 | 0.000621 | 0.000737 |
| strict | (2,1) | 0.014999566 | 0.016877 | 0.020127 |
| loose | (3,1) | 0.0057823642 | 0.0057823642 | 0.000723 |
| loose | (2,1) | 0.0226255853 | 0.0226255853 | 0.011313 |

With no coordinator misreading, the whole group's Φ was exactly 0 in all eight cases, as before. Five of six predictions held and one was refuted.

**Refuted.** We predicted the loose (3,1) value would stay at 0.0057823642 at both new flip rates. It does at 30%, but at 50% it is 0.000723.

**What held.** The strict reading rises with flip rate, as predicted: 0.020127 at 50% against 0.016877 at 30% for the (2,1) pair, and 0.000737 at 50% for (3,1). The loose (2,1) value at 50% is below its 30% value. The memory alone was the strongest group in 8 of 16 cases, exactly at our limit of 8.

**A caveat on one prediction.** We wrote the bound for the loose (2,1) case as the rounded 0.022626. The 30% value is 0.02262558526713, identical to the 20% value to full precision. So it counts as held as worded, but the score did not actually fall between 20% and 30%; it only falls at 50%.

**Seen afterward.** At 50% the loose scores are the plateau value divided by 8 for the (3,1) pair (0.0057823642 / 8 = 0.00072279553) and divided by 2 for the (2,1) pair (0.0226255853 / 2 = 0.0113127926). That is two cases, not a rule. Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

In these models, a loose reader's score is unaffected by flips up to 30% and then drops sharply when the view becomes pure guessing, while the strict reader's score keeps rising. This is about these models, not about real organisations.

## Limits

Independent flips for each person, two new flip levels, one kind of memory, two rule pairs, three people. We did not look between 30% and 50%.

## The code

- Study: [org_frontier/studies/noisy_readers_wide/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/noisy_readers_wide)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_wide/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers_wide/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/noisy_readers_wide/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
