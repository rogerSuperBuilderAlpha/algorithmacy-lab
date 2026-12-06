# Letting the coordinator's memory forget does not help: the group still does not bind, and the memory still stays outside

*Last time a coordinator with a permanent memory left the whole group unbound. My guess was that the one-way memory was the problem. I let the memory fade and was wrong on four of five predictions.*

## The question

In [the last experiment](2026-11-28-a-coordinator-that-learns.md), a learner that remembers "everyone once agreed" never turned off. The whole group came out at zero when the coordinator read its people perfectly. After the run I suggested that a memory that can only turn on is why. This study tests that by letting the memory fade.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

The same setup: a coordinator, three people who copy it, and a learner. The learner turns on once everyone has said yes together, and now each step it can fall back off with probability 10% or 50%. Two rule pairs (majority then any-yes, and all-yes then any-yes), with a perfect coordinator or 10% misreading. Eight cases of five parts each, plus a check that a forgetting rate of zero gives the old numbers. Predictions were committed first.

## What we found

| rule pair | coordinator mistakes | never forgets | forgets 10% | forgets 50% |
|---|---|---:|---:|---:|
| all yes → any yes | none | 0 | 0 | 0 |
| majority → any yes | none | 0 | 0 | 0 |
| all yes → any yes | 10% | 0.000826 | 0.000814 | 0.000771 |
| majority → any yes | 10% | 0.022626 | 0.019801 | 0.009894 |

**Forgetting did not make the whole group bind.** I predicted a positive value for both rule pairs with a perfect coordinator. It is zero in all four. Refuted.

**More forgetting cost less than I predicted.** I predicted that 50% forgetting would be lower than 10% in at least three of the four cases. It was lower in the two cases with misreading, and tied at zero in the other two. Refuted as written.

**It did not beat the plain majority.** I predicted all yes → any yes with 10% misreading and 10% forgetting would beat the plain majority's 0.026981. It came out at 0.000814. Refuted.

**The memory stays out.** I predicted the learner would join the strongest unit in at least three of eight cases. It never did (0 of 8). The strongest unit is the coordinator and the three people, without the memory, as before. Refuted.

**One thing held.** Every value was below 1.0, as predicted (the largest is 0.019801).

**After the run.** With misreading, the whole Φ falls steadily as the forgetting rate goes up in both pairs. So forgetting hurts a little, and the one-way memory is not the reason the memory stays out. That is two pairs and three values, not a tested rule, and I do not have an explanation yet for why the memory stays outside the bound group.

## What it means

In these small models, giving the coordinator a memory, even one that fades, does not draw the memory into the tightly bound group. This is about these models, not about real platforms.

## Limits

One learning event (everyone said yes), two rule pairs, two forgetting rates, 0% and 10% misreading. The memory only feeds the coordinator, not the people. The automatic check in the repo covers one state of two cases, narrower than the full run.

## The code

- Study: [org_frontier/studies/forgetful_learner/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/forgetful_learner)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/forgetful_learner/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/forgetful_learner/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/forgetful_learner/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
