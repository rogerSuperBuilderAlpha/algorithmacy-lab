# One person reading the memory is enough

*We let only one or two of the three people read the coordinator's memory, instead of all three. The numbers came out the same as when all three read it, in all eight cases.*

## The question

In the last post, all three people read the learner, a memory that switches on once everyone has agreed and then changes the coordinator's rule ([people who read the learner](2026-11-28-people-who-read-the-learner.md)). The open question was whether it matters how many of the three read it.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

A coordinator, three people and the learner. One person, or two people, say yes if the coordinator said yes or the learner is on; the rest simply copy the coordinator. Two rule pairs for the coordinator, with and without 10% misreading: eight cases, plus eight checks that nobody reading and all three reading give the earlier numbers. Predictions with numbers were written down first.

## What we found

| rule pair | misreading | nobody reads | one reads | two read | all three read |
|---|---:|---:|---:|---:|---:|
| (3,1) | 0% | 0 | 0 | 0 | 0 |
| (2,1) | 0% | 0 | 0 | 0 | 0 |
| (3,1) | 10% | 0.000826 | 0.005782 | 0.005782 | 0.005782 |
| (2,1) | 10% | 0.022626 | 0.022785 | 0.022785 | 0.022785 |

The numbers are the whole group's Φ. Three of five predictions held and two were refuted.

**Refuted.** We predicted the strongest unit would be the coordinator plus all three people in at least three cases; it is in two. We also predicted the (3,1) value would rise with the number of readers and stay at or below 0.005782. It did not rise: one reader already gives 0.0057823642, the same as three. The bound we wrote down was the rounded 0.005782, so by the strict rule it came out a hair over it.

**One reader changes everything.** Once one person reads the memory, the whole group's Φ equals the value with all three reading, to six decimals, in every one of the eight cases. The same is true of which group is strongest: in six of eight cases the memory by itself is the strongest unit, as it was when all three read it.

## What it means

In these small models, one link out of the memory is enough to change what the numbers look like; more links add nothing. We saw this in eight cases of one family of models and have not tested it further.

## Limits

One kind of memory, two rule pairs, two misreading levels. Some individual states give negative values in PyPhi; we take the highest value across states, as in our other studies, and we have not looked into why the negative ones appear.

## The code

- Study: [org_frontier/studies/partial_readers/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/partial_readers)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/partial_readers/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/partial_readers/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/partial_readers/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
