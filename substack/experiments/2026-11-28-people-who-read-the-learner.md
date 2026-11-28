# When the people also read the learner, the learner ends up standing alone

*We gave the coordinator a memory that, once switched on, stays on. Then we let the three people read that memory too. At perfect reading the group still did not bind. The memory showed up as the strongest unit in half the cases, but always by itself.*

## The question

Two earlier posts added a "learner" to the coordinator: a memory that switches on once all three people have agreed with the coordinator, and then changes the coordinator's rule ([a coordinator that learns](2026-11-28-a-coordinator-that-learns.md), [a learner that forgets](2026-11-28-a-learner-that-forgets.md)). In both, only the coordinator read the learner, and the learner never joined the strongest group. The open question was whether it would join if the people read it as well.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Five parts: the coordinator, three people, and the learner. We tried two ways for people to read the learner. In "and", a person says yes only if the coordinator said yes and the learner is on. In "or", a person says yes if the coordinator said yes or the learner is on. Two rule pairs for the coordinator (a strict rule before the learner is on and a loose "any yes" after, in two strengths), with and without 10% misreading. Eight cases, plus four checks that the old setup gave the earlier numbers. Predictions were written down before the run.

## What we found

| coordinator rules | misreading | old setup | "and" | "or" |
|---|---:|---:|---:|---:|
| strict then "any yes" (3,1) | 0% | 0 | 0 | 0 |
| majority then "any yes" (2,1) | 0% | 0 | 0 | 0 |
| (3,1) | 10% | 0.000826 | 0 | 0.005782 |
| (2,1) | 10% | 0.022626 | 0 | 0.022785 |

Numbers are the whole group's Φ. Four of five predictions held and one was refuted.

**Refuted.** We predicted that with "or" the whole group would bind even with no misreading. It did not: both are exactly 0.

**The learner stands alone.** The learner is part of the strongest unit in 4 of the 8 cases, but in each of those it is the learner by itself, with a Φ of 1.000000, not the learner with the coordinator and the people. The other four cases have the coordinator and people as the strongest unit, as before.

**Not predicted, seen afterward.** With "or" and 10% misreading, the whole group's Φ rose against the old setup: 0.005782 against 0.000826 for the first pair (about seven times), and 0.022785 against 0.022626 for the second. That is two cases and not a rule. We also did not test why the learner stands alone; one guess is that once it is on, the people are fixed at yes and nothing can switch it off, but this is untested.

## What it means

Having the people read a memory did not make the whole group one tight unit when nobody misreads. In these small models the memory either sits outside the group's core or forms its own core. This is about these models, not about real organisations.

## Limits

One kind of learner (it stays on once on), two rule pairs, two misreading levels, three people.

## The code

- Study: [org_frontier/studies/learner_readers/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/learner_readers)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/learner_readers/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/learner_readers/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/learner_readers/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
