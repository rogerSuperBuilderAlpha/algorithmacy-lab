# Add noise to a group that takes turns, and it still never holds together as a whole

*Last time we found that a group acting in turns splits apart. Noise is what makes a majority vote hold together when everyone acts at once. We added it to the turn-taking groups: 225 cases, and the whole group stayed split in every one.*

## The question

In the [turn-taking post](2026-11-23-taking-turns.md) and the [who-moves-first post](2026-11-23-who-moves-first.md), a coordinator and three people updated in an order, with no noise. The group held together as a whole only when everyone acted on the same beat, or when the coordinator went first together with at least one person. Separately, we found that a little noise can make a plain majority vote hold together as a whole when everyone acts at once ([noisy majorities](2026-11-23-noisy-majorities.md)).

So: can noise rescue a group that takes turns? We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three rules ("any yes", majority, "all yes"). The coordinator misreads each person's answer with probability 5%, 10% or 20%. Turn orders: only those where the coordinator acts in the last block, 26 of the 75 possible, because only for those can PyPhi take the model exactly (the people's moves are then fixed by the previous step, and only the coordinator is random). That is 312 setups including no noise, about 21 seconds. Predictions were committed before the run. We did not compute orders where the coordinator goes before some people.

## What we found

**Every non-simultaneous order stayed split.** Whole-group Φ is exactly 0 in all 225 cases (25 turn orders × 3 rules × 3 noise levels). For the same rules acting at the same moment, noise gives a majority vote a whole-group Φ of 0.015761, 0.026981 and 0.036624 at 5%, 10% and 20%, and "any yes" and "all yes" lose Φ as noise grows (3.0 → 2.381786, 1.854569, 1.041518).

**The reason is simple, and we wrote it down first.** Anyone who acts before the coordinator has their previous state overwritten by the coordinator's last decision before anyone reads it. Their past answer influences nothing, so they cannot be part of a bound group.

**Noise breaks the two-person bonds that turn-taking left.** Without noise, when the coordinator acts together with one person, "any yes" and "all yes" bind the coordinator and that person at Φ = 2.0. At 5% error that bond is gone. The strongest unit is the coordinator alone, at 0.853953. It is a jump, not a slide, and we did not test why.

| coordinator acts last with | noise 0 | 5% | 10% | 20% |
|---|---|---|---|---|
| nobody ("any yes", "all yes") | coordinator, 1.0 | coordinator, 0.857195 | coordinator, 0.727558 | coordinator, 0.500548 |
| one person ("any yes", "all yes") | coordinator + person, 2.0 | coordinator alone, 0.853953 | 0.716095 | 0.467219 |
| two people ("any yes", "all yes") | ties at 2.0 | coordinator + both, 1.587858 | 1.236379 | 0.694346 |

**One prediction was wrong.** We predicted noise would not change who is in the strongest unit for a majority vote. When the coordinator acts with two people, the strongest unit changes from the coordinator plus both (Φ 2.0) to a tie between the coordinator plus either one of the two (Φ 0.779847 at 5%).

## What it means

In these models, noise and turn-taking work against each other. Noise can give a majority group a small amount of whole-group Φ, but only if everyone acts at the same moment. Turn-taking removes whole-group Φ in a way noise cannot put back, because the people who go early stop mattering to anyone. In algorithmacy terms, a platform that hands decisions along in sequence stays a pipe, even if it is a noisy one.

## Limits

Three-person yes/no models. Noise only on the coordinator's reading. Only the 26 orders where the coordinator acts last. The orders where the coordinator goes first need a different kind of model that we did not compute.

## The code

- Study: [org_frontier/studies/partial_sync_noise/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/partial_sync_noise)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/partial_sync_noise/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/partial_sync_noise/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/partial_sync_noise/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
