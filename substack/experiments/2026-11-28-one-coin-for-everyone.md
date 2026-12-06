# One coin for everyone: a shared flip, and a silent unit that changed the baseline

> **Update (Nov 28, 2026):** we tested our explanation for the failed control in [A silent unit](2026-11-28-a-silent-unit.md), and it was not confirmed. Until the cause is found, every comparison below to the five-unit baseline, including the prediction we said "held" (H4), is not valid. The numbers for the six-unit system on its own are PyPhi's, but they are not anchored to the five-unit model.

*Earlier, each person's view of the coordinator's memory was flipped independently. This time all three people see the same flipped view. To build that we had to add a coin as an extra unit, and the extra unit by itself changed one of our baseline numbers, so our own control check failed.*

## The question

In the [noisy readers post](2026-11-28-a-smudged-view-of-the-memory.md), each of the three people saw the memory flipped independently. The open question was what changes if they all see the same flip.

We measured integrated information Φ (IIT 4.0, computed exactly with PyPhi), which says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

PyPhi treats each unit as independent of the others given the past, so a coin shared by three people cannot be written as three separate flips. We added the coin as a sixth unit, N, that is on with probability 10% or 30% each step, and the people see the memory flipped whenever N is on. That makes this a different system from the earlier one, not only a different noise pattern. We used one rule pair, (2,1), with the coordinator misreading 10% of the time, and both readings (strict and loose): 4 cases plus 2 checks with the coin switched off.

## What we found

Strength of the strongest group in each case (and which group it is):

| reading | coin always off | 10% coin | 30% coin |
|---|---:|---:|---:|
| strict | 1.000000 (the memory alone) | 1.000000 (the memory alone) | 1.000000 (the memory alone) |
| loose | 1.000000 (the memory alone) | 1.854569 (coordinator + three people) | 1.854569 (coordinator + three people) |

The whole six-unit group's Φ is exactly 0 in every case.

**Our control check failed.** Before running, we said that with the coin always off, the strict case should give the same strongest value, 1.236379, that the five-unit version gave. It gave 1.000000, so we should have stopped by our own rule. We continued and are reporting it. The loose case passed (1.000000 both ways). For one subgroup (the coordinator and two people) the five-unit system gives 1.2363795 but the six-unit system gives 0.2906019, even though the coin is always off. At the time we guessed that PyPhi treats units outside a group as unconstrained in the past, so a unit that is always off still adds noise. The follow-up test did not confirm that guess.

Five of six predictions held and one was refuted.

**Refuted.** We predicted the memory alone would be the strongest group for the loose reading at both coin levels. It is the coordinator and the three people together, with strength 1.854569 at both.

**What held.** The coin is never part of the strongest group, and the whole six-unit group's Φ is 0, as predicted. The strict reading stays at its value when the coin goes from 10% to 30%. The memory alone is the strongest group in 2 of the 4 cases, as predicted.

**A prediction whose comparison is not valid (H4).** We predicted the strict strongest value at 10% would fall below 1.236379. It is 1.000000, but that is only because the baseline we used is the number the control failed to reproduce; with the coin off, the six-unit value is already 1.000000, so the shared flip changes nothing for the strict reading.

**Seen afterward.** For the loose reading the strongest group switches from the memory alone to the coordinator and three people as soon as the coin is on, with the same strength at 10% and 30%. That strength, 1.854569, also appeared in a different study, for a different rule pair with no coin; we did not test whether that means anything. Many single states give negative values in PyPhi; we take the highest across states and have not looked into why they appear.

## What it means

In these models a shared flip does not lift the whole group's Φ off zero, and the way we had to build it changed one baseline value, which shows that adding an always-off unit can change PyPhi's verdict about the other units, although the follow-up showed it does not do so merely by being there. This is about these models, not about real organisations.

## Limits

One rule pair, one coordinator error rate, two coin levels, a coin built as an extra unit, a failed control for the strict reading, and a failed-control explanation that the follow-up did not confirm.

## The code

- Study: [org_frontier/studies/shared_flip/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/shared_flip)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/shared_flip/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/shared_flip/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/shared_flip/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
