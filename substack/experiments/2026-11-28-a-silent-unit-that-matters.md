# When an always-off unit changes the answer, and when it doesn't

*We gave the same always-off unit four different wirings. It lowered a group's strength by about three quarters when the people's reading of the memory depended on it, and not at all when it couldn't matter.*

## The question

In [the last post](2026-11-28-a-silent-unit.md) a unit that is always off changed one group's strength when it was wired into the shared coin's flip, but not when it was unconnected or fed through an OR gate. We suspected that it only matters when the people's reading depends on it. We wrote down our predictions first (commit `4ea6d476`).

We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

The same group (coordinator and two people), "and" reading, rule pair (2,1), coordinator misreading 10% of the time, memory on. A sixth unit, Z, is always off. The three people read the memory through Z in one of four ways: not at all, "memory or Z", "memory and not Z", or "memory xor Z". With Z always off, all four read exactly the memory, so only the wiring differs. Before scoring, the run checks two controls (the five-unit value 1.2363795 and the shared-coin value 0.2906019); both reproduced, so it went on.

## What we found

| how Z is wired in | strength of the group |
|---|---:|
| not at all | 1.2363795 |
| memory or Z | 1.2363795 |
| memory and not Z | 0.2863235 |
| memory xor Z | 0.2906019 |

Four of five predictions held. The xor value equals the shared-coin system's value, as predicted.

**Refuted.** We predicted the order xor lower than "and not" lower than the original. It is the other way round: "and not" is slightly lower than xor (0.2863235 against 0.2906019).

**What held.** Not wiring Z in, or wiring it through "or", leaves the strength unchanged. "And not" lowers it. And the two lower values differ from each other.

## What it means

The earlier guess that any always-off unit adds noise was too broad. What we see is narrower: an always-off unit lowered the strength when the people's reading depended on it with the memory on, and did not when it could not matter. That fits one group in one state, so it is a pattern and not a proof of the mechanism. It also tells us the shared-coin study's six-unit system is not like-for-like with the five-unit one, so its own coin-off values are the fair baseline. This is about these models, not about real organisations.

## Limits

One group, one state, one rule pair, four wirings, and no check of other states or groups.

## The code

- Study: [org_frontier/studies/silent_gates/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/silent_gates)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/silent_gates/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/silent_gates/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/silent_gates/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
