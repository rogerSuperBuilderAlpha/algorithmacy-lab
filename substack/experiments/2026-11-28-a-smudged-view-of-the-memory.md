# A smudged view of the memory only helps when the coordinator also makes mistakes

*We let each of the three people see the coordinator's memory with a chance of seeing it flipped. With no coordinator mistakes, the whole group still did not bind. With them, the stricter kind of reader went from exactly zero to a small positive score.*

## The question

In the [last post](2026-11-28-mixing-the-readers.md), every person read the coordinator's memory perfectly, and whole-group Φ depended only on whether anyone used the strict "yes only if the memory is on" reading. The open question was what changes if the reading is noisy.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

A coordinator, three people and the memory. All three people read the memory, each seeing it flipped with probability 10% or 20%, independently. Two readings: the strict one ("yes only if the coordinator said yes and the memory looks on") and the loose one ("yes if the coordinator said yes or the memory looks on"). Two rule pairs for the coordinator, with and without 10% misreading by the coordinator: sixteen cases, plus checks that zero noise gives the earlier numbers. Predictions with numbers were written down first.

## What we found

| reading | rule pair | coordinator misreading | no flip | 10% flip | 20% flip |
|---|---|---:|---:|---:|---:|
| strict | (3,1) | 0% | 0 | 0 | 0 |
| strict | (2,1) | 0% | 0 | 0 | 0 |
| strict | (3,1) | 10% | 0 | 0.000486 | 0.000554 |
| strict | (2,1) | 10% | 0 | 0.010431 | 0.015000 |
| loose | (3,1) | 0% | 0 | 0 | 0 |
| loose | (2,1) | 0% | 0 | 0 | 0 |
| loose | (3,1) | 10% | 0.005782 | 0.005782 | 0.005782 |
| loose | (2,1) | 10% | 0.022785 | 0.022762 | 0.022626 |

Numbers are the whole group's Φ. Two of five predictions held and three were refuted.

**Refuted.** We predicted the loose reading would bind the whole group with noise even when the coordinator makes no mistakes. It stays at exactly 0. We predicted the memory would be the strongest group by itself in at most four of the sixteen noisy cases; it is in six. We predicted that going from 10% to 20% flips would change the score by more than a millionth in every cell; it does not in the five cells that sit at 0 or do not move.

**What held.** The strict reading with coordinator mistakes is above zero for both rule pairs and both noise levels, and the loose (2,1) value with 10% flips, 0.022762, is below the noiseless 0.022785.

**Seen afterward.** Noise lifted the strict reading off zero only where the coordinator also made mistakes, so in these cases two sources of randomness were needed. We did not test why the loose (3,1) value does not move at all. Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

A noisy view of the memory does not by itself make the group bind in these models. This is about these models, not about real organisations.

## Limits

Independent flips for each person, two flip levels, one kind of memory, two rule pairs, three people.

## The code

- Study: [org_frontier/studies/noisy_readers/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/noisy_readers)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/noisy_readers/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/noisy_readers/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
