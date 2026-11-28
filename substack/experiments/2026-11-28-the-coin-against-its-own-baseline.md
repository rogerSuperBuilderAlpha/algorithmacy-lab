# The shared coin, measured against the right baseline

*Our one-coin study compared its six-unit system to the earlier five-unit one, and the comparison turned out not to be fair. Here we compare it to itself with the coin switched off, and test a second rule pair.*

## The question

In [one coin for everyone](2026-11-28-one-coin-for-everyone.md) a coin shared by the three people was built as an extra unit, and our control check against the five-unit system failed. Two follow-ups ([a silent unit](2026-11-28-a-silent-unit.md) and [when an always-off unit changes the answer](2026-11-28-a-silent-unit-that-matters.md)) showed the two systems are not like-for-like. So the fair baseline is the same six-unit system with the coin off. We re-scored the earlier results that way, and ran a new rule pair, (3,1), with predictions written first (commit `a1698540`).

We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## A first attempt that stopped

Our first attempt (commit `27d2531f`) stopped on its own control check, as we had written it should, before computing anything else. The check was written wrongly: it asked for a value of 1.000000 in a state where the value is 0.9768927 (1.000000 is the highest over states). We fixed only that check, kept every prediction, committed again, and ran. The record is in the study folder.

## What we ran

Part A re-scores numbers we already had (rule pair (2,1)); it carries no predictive weight. Part B is new: rule pair (3,1), the coordinator misreading 10% of the time, both readings (strict "and" and loose "or"), a coin on 0%, 10% or 30% of the time: 6 cases. Before scoring, the run checks three earlier numbers: both readings' coin-off values (1.000000 and 1.000000) and 0.2906019 for the coordinator and two people; all reproduced.

## What we found

**Part A, against the coin-off value.** Strict, (2,1): the strongest group stays at 1.000000 when the coin is on, so the coin changes nothing there. Loose, (2,1): it goes from 1.000000 to 1.854569, a rise of 0.854569.

**Part B, rule pair (3,1):**

| reading | coin always off | 10% coin | 30% coin |
|---|---:|---:|---:|
| strict | 1.000000 (the memory alone) | 1.854569 (coordinator + three people) | 1.854569 (coordinator + three people) |
| loose | 1.000000 (the memory alone) | 1.854569 (coordinator + three people) | 1.854569 (coordinator + three people) |

The whole six-unit group's Φ is 0 in all six cases. Five of seven predictions held.

**Refuted.** We predicted the strict reading's strongest value would not change with the coin, as it did not for (2,1). For (3,1) it changes from 1.000000 to 1.854569, and the strongest group becomes the coordinator and the three people instead of the memory alone.

**What held.** For the loose reading the strongest value is the same at 10% and 30%, higher than with the coin off by 0.854569, with the coordinator and the three people as the strongest group, and equal to 1.854569.

**Seen afterward, not predicted.** The strict and loose values agree to 14 decimal places but come from different states. The same rise, 0.854569, appears for (2,1) loose and for both readings at (3,1). We did not test why.

## What it means

Measured against its own baseline, the shared coin changes the strongest group for the loose reading at both rule pairs, and for the strict reading only at (3,1). The old comparison with the five-unit system should be set aside. This is about these models, not about real organisations.

## Limits

Two rule pairs (one re-scored from earlier data), one coordinator error rate, two coin levels, strongest group only, and no explanation for the shared 1.854569.

## The code

- Study: [org_frontier/studies/shared_flip_fair/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/shared_flip_fair)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/shared_flip_fair/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/shared_flip_fair/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/shared_flip_fair/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
