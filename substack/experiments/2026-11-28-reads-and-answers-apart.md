# The rule held with five parties and lists that don't line up: a platform binds only who it hears from and answers

*We stress-tested an earlier finding on a bigger platform, with its "who it listens to" and "who it answers"
lists overlapping in awkward places. All four predictions held.*

## The question

An earlier post found that a platform binds exactly the people it both listens to and answers
([post](2026-11-23-who-hears-back.md)). It left two gaps. The platform had four people, not more. And the
two lists were always "the first few people", so they were nested. What if the lists only partly overlap, or
don't overlap at all?

We measure how far a setup fails to split into independent parts with integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we ran

One platform and five people. The platform acts when all (or, in one case, any) of the people it listens to
say yes. The people it answers copy it; the others keep their own last answer. We tried nine list pairs:
overlapping in just one person, in three people, in two people at the far end, in
four people with one extra listened-to or one extra answered, in all five, and in none. Four predictions were
written down first.

## What we found

All four held.

- The whole group binds only when the platform listens to and answers all five people: Φ = 5.0, for both "all
  yes" and "any yes".
- Otherwise the strongest unit is the platform plus exactly the people on both lists. A loop of three gives
  3.0, a loop of four gives 4.0, and a loop of one or two gives 2.0.
- People the platform listens to but never answers, and people it answers but never listens to, never join
  the strongest unit. That held with one such person and with two.
- With no overlap at all, the platform is in no strongest unit. The strongest units are single people who keep
  their own answer (1.0).

## What it means

For this kind of platform, the earlier finding was not a quirk of four people or of tidy lists. Who is bound
is set by who is in a two-way relation with the platform, not by who is nearby or who is first in line. This is
nine of the 1,024 possible list pairs, so it is a spot check, not a full census.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/disjoint_read_answer/`](../../org_frontier/studies/disjoint_read_answer/), with the
predictions in `hypotheses.md` and every number in `results/results.json`.
