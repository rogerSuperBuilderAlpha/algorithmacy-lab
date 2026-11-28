# If one person only acts once the memory is on, the whole group's Φ stays at 0

*We changed how some of the three people read the coordinator's memory: they only say yes when the coordinator said yes and the memory is on. With one, two or all three people reading it that way, the whole group's Φ was exactly 0 in every case.*

## The question

In [one reader is enough](2026-11-28-one-reader-is-enough.md), one person reading the memory with "yes if the coordinator said yes or the memory is on" gave the same numbers as all three. The earlier [post with all three](2026-11-28-people-who-read-the-learner.md) also tried the stricter version: a person says yes only if the coordinator said yes and the memory is on. The open question was whether one or two such people behave like all three.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

A coordinator, three people and the memory. One or two people use the stricter reading and the rest copy the coordinator. Two rule pairs for the coordinator, with and without 10% misreading: eight cases, plus eight checks that nobody reading and all three reading give the earlier numbers. Predictions with numbers were written down first.

## What we found

| rule pair | misreading | nobody reads | one reads | two read | all three read |
|---|---:|---:|---:|---:|---:|
| (3,1) | 0% | 0 | 0 | 0 | 0 |
| (2,1) | 0% | 0 | 0 | 0 | 0 |
| (3,1) | 10% | 0.000826 | 0 | 0 | 0 |
| (2,1) | 10% | 0.022626 | 0 | 0 | 0 |

Numbers are the whole group's Φ. Four of five predictions held and one was refuted.

**Refuted.** We predicted that for the second rule pair with 10% misreading, one or two people reading the memory this way would still leave a whole-group Φ above zero. It is exactly 0, as for all three readers, whereas nobody reading gives 0.022626.

**The strongest unit.** In all eight cases it is the coordinator plus the three people, with a Φ of 3.000000 without misreading and 1.854569 with it. The memory is never the strongest unit by itself. When all three people read the memory this way, the strongest unit sometimes changed; with one or two readers it did not.

**Seen afterward.** The number of readers did not matter in either version of the reading (this post and the last one); only the kind of reading did. That is eight cases each in one family of models, not a tested rule. Many individual states give negative values in PyPhi; we take the highest across states, which is 0, and we have not looked into why the negative ones appear.

## What it means

In these small models, a link that makes a person's output depend on the memory being on can remove whole-group Φ even if only one person has it. This is about these models, not about real organisations.

## Limits

One kind of memory, two rule pairs, two misreading levels, three people.

## The code

- Study: [org_frontier/studies/and_readers/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/and_readers)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/and_readers/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/and_readers/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/and_readers/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
