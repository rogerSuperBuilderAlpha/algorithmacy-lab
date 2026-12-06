# A memory that slips: noise inside the learner, not in how people see it

*Earlier we made each person's view of the coordinator's memory noisy. This time we made the memory itself unreliable, with a chance that it flips its own value on each step. The strict reading stays at exactly zero; the loose reading's score falls steadily; and the memory by itself becomes the strongest group in 23 of 24 cases.*

## The question

In the [noisy readers post](2026-11-28-a-smudged-view-of-the-memory.md), the noise was in what the three people saw. The open question was what happens if the noise is in the memory's own update instead.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

A coordinator, three people and the memory, as before. The memory's new value is flipped with probability 5%, 10% or 20%. The people read the memory exactly. Two readings (strict and loose), two rule pairs, with the coordinator misreading 0% or 10% of the time: 24 cases. As a check, we first reproduced the no-noise results.

## What we found

Whole-group Φ for the loose reading with the coordinator misreading 10% of the time (all other cases, including every strict case, are exactly 0):

| rule pair | no flip | 5% | 10% | 20% |
|---|---:|---:|---:|---:|
| (3,1) | 0.005782 | 0.005493 | 0.005204 | 0.004626 |
| (2,1) | 0.022785 | 0.021398 | 0.020038 | 0.016831 |

Four of six predictions held and two were refuted.

**Refuted.** We predicted the strict reading would rise above zero when the coordinator misreads 10% of the time, as it did with noisy views. It stays at exactly 0 in all six cases. We predicted the memory would be the strongest group by itself in at most 10 of the 24 cases; it is in 23.

**What held.** The strict reading is 0 whenever the coordinator never misreads. The loose (3,1) score moves away from its no-noise value, 0.005204 at 10%. The loose (2,1) score is below 0.022785 at 10% and lower at 20% than at 5%.

**Seen afterward.** When the memory is the strongest group by itself, its strength is the same in every case at a given noise level: 0.879699 at 5%, 0.763197 at 10% and 0.542458 at 20%. Two of those numbers equal the values we got in an earlier study for a noisy pair of units at noise 0.05 and 0.20; we did not test why. The one case where the memory was not alone is the strict (2,1) pair with no coordinator mistakes at 5%, where the coordinator and three people together are strongest (0.968416). Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

In these models, noise in the memory does not help the strict reading and slowly wears the loose reading's score down, while the memory becomes the strongest group on its own. This is about these models, not about real organisations.

## Limits

One kind of memory, three noise levels, exact reading by the people, two rule pairs, three people, coordinator misreading at 0% or 10%.

## The code

- Study: [org_frontier/studies/noisy_learner/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/noisy_learner)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_learner/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_learner/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/noisy_learner/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
