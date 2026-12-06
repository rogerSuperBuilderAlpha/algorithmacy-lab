# A coordinator that learns to trust does not hold the group together, and the memory itself mostly stays on the sidelines

*We gave the coordinator a memory that learns: once everyone has said yes together, it relaxes its rule. I expected the group to bind. Instead the whole group came out at zero whenever the coordinator reads its people perfectly. Three of my five predictions were wrong.*

## The question

Earlier we let a coordinator tighten or loosen its rule based on its own last decision ([the sticky coordinator](2026-11-28-sticky-coordinator.md)). Here the memory is separate: a learner that remembers whether everyone once agreed. What does a coordinator with a real memory do to the group's bond?

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

Three people and a coordinator, plus a learner. The people copy the coordinator. The coordinator reads them (perfectly, or with 10% misreading) and applies a vote rule: one rule while the learner is off, another once it is on. Four rule pairs: majority then any-yes, all-yes then any-yes, all-yes then majority, and any-yes then all-yes. Two kinds of memory: a latch (once everyone has said yes together, trust stays on forever) and a one-step memory (trust is on only right after such a moment). Sixteen cases of five parts each. Predictions were committed first. I ran a quick smoke test of two single numbers before committing them; I did not change anything afterwards.

## What we found

| rule pair | coordinator mistakes | latch | one-step memory |
|---|---|---:|---:|
| majority → any yes | none | 0 | 0 |
| all yes → any yes | none | 0 | 0 |
| all yes → majority | none | 0 | 0 |
| any yes → all yes | none | 0 | 0 |
| majority → any yes | 10% | 0.022626 | 0.018100 |
| all yes → any yes | 10% | 0.000826 | 0.121090 |
| all yes → majority | 10% | 0.000826 | 0.110083 |
| any yes → all yes | 10% | 0.008816 | 0.008435 |

**With a perfect coordinator the whole group never binds.** I predicted it would bind for two of the four pairs. It was zero in all eight cases, for both kinds of memory. That prediction was refuted.

**With 10% misreading, the latch gives a very weak bond.** My predicted range for majority → any yes was 0.05 to 0.2. The result was 0.022626. That prediction was also refuted. For comparison, the earlier coordinator without a separate learner gave 0.107922.

**One-step memory is better than permanent memory for two pairs.** At 10% misreading, all yes → any yes gives 0.121090 with one-step memory and 0.000826 with the latch (and 0.110083 and 0.000826 for all yes → majority). I predicted the two kinds of memory would differ in at least five of eight cases; they differed in four, so that prediction was refuted too. After the run, this looks like a one-way effect: once the latch is on, it never goes off, so the learner stops depending on anything, and the four-part group behaves like a plain rule with the learner fixed. I did not test that explanation.

**The learner mostly stays out.** The strongest bound unit is the coordinator and the three people, without the learner, in most cases (for example 3.0 at no misreading and 1.854569 with 10% misreading). The learner is in the strongest unit in only 2 of 16 cases, as I predicted (at most 7). My last prediction, a drop below 3.0 for all yes → any yes at no misreading, held, but trivially: the value was 0, down from 3.0 for the same rule without a separate learner.

## What it means

In these small models, a coordinator that adds a one-way memory does not bind more tightly with its people; the memory sits outside the tightly bound core. This is about these models, not about real platforms.

## Limits

One learning rule (everyone said yes together), two kinds of memory, four rule pairs, 0% and 10% misreading. No learner that can forget, and no learning from disagreement.

## The code

- Study: [org_frontier/studies/learning_coordinator/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/learning_coordinator)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/learning_coordinator/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/learning_coordinator/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/learning_coordinator/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
