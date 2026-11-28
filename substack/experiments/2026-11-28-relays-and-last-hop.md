# Two go-betweens, then a copying step: the costs still multiply, and the third noise source costs less than the second

*We sent the coordinator's decision through two go-betweens, and then let each of three people copy the last go-between with some chance of getting it wrong. For "any yes" the three cost factors multiplied to nine decimal places in every case we ran.*

## The question

Two earlier results were sitting side by side. When the decision passes through two go-betweens that each flip it with probability q, the group's Φ is (1 − q) times the one-go-between value ([two go-betweens](2026-11-28-two-go-betweens.md)). When each of the three people copies the last message with a flip chance p, "any yes" loses a factor (1 − p)³ ([noise twice](2026-11-28-noise-twice.md)). Do those two stack when both are present?

Φ here is integrated information, IIT 4.0, computed exactly with PyPhi. It measures how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

A coordinator reads three people (perfectly, or with 10% misreading) and applies "any yes" or a majority vote. The decision goes through two go-betweens, each flipping with probability q (10% or 20%). Each of the three people then copies the second go-between and flips with probability p (10% or 20%). Six parts, twelve cases, plus checks that switching the noise off reproduces our earlier numbers. The predictions, with numbers, were committed before the run.

## What we found

| rule | coordinator mistakes | go-betweens | people copy-flip | Φ without copy flips | Φ with copy flips |
|---|---|---:|---:|---:|---:|
| "any yes" | none | 10% | 10% | 0.686877 | 0.500734 |
| "any yes" | none | 20% | 20% | 0.433966 | 0.222191 |
| "any yes" | 10% | 10% | 20% | 0.500734 | 0.256376 |
| majority | 10% | 10% | 10% | 0.021854 | 0.021824 |
| majority | 10% | 20% | 20% | 0.017268 | 0.017002 |

**Stacking.** For "any yes" the copy flips multiply the value by 0.729 at 10% and by 0.512 at 20% (that is 0.9 cubed and 0.8 cubed), for both go-between levels, with and without coordinator mistakes: eight cases, to nine decimals. All five predictions held.

**The majority barely moves.** The factor is 0.998630 at 10% and 0.984615 at 20%, the same for both go-between levels. These match the pattern we saw one step earlier.

**Which noise hurts more.** In all three rows, 20% go-between noise with 10% copy flips gives a lower Φ than 10% go-between noise with 20% copy flips. For "any yes" with a perfect coordinator that is 0.316361 against 0.351681, for the coordinator-mistake row 0.230627 against 0.256376, and for the majority 0.017244 against 0.021518. Go-between noise cost more at the same size, as predicted.

**A coincidence we predicted.** "Any yes" with a perfect coordinator at 10% go-between and 10% copy noise is 0.500734, and with a 10% coordinator mistake rate and no copy noise at the same go-between level it is also 0.500734. In both cases one step with three people losing 10% each costs the same factor, 0.9 cubed.

## What it means

In these small models the cost of a message passing through a chain, then being copied by several people, can be estimated by multiplying the cost of each stage. This is about these models, not about real platforms.

## Limits

Two go-betweens, two noise levels each, symmetric flips, three people. We only computed the whole group's Φ here, so nothing in this study says which smaller group is strongest.

## The code

- Study: [org_frontier/studies/relays_and_last_hop/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/relays_and_last_hop)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/relays_and_last_hop/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/relays_and_last_hop/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/relays_and_last_hop/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
