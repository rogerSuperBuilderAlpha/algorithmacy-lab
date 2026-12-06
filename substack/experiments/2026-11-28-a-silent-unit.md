# A silent unit: our earlier explanation did not hold up

*Last time, adding a coin that was always off changed one of our numbers, and we guessed why. This time we tested the guess. It was only partly right: a silent unit on its own changes nothing, but one wired in a certain way does.*

## The question

In [the one-coin post](2026-11-28-one-coin-for-everyone.md), our control check failed. With the shared coin always off, one group (the coordinator and two people) had a strength of 0.2906019, not the 1.2363795 it had in the five-unit version. We guessed that PyPhi treats a unit outside the group as unconstrained in the past, so even an always-off unit adds noise. We wrote down our predictions first (commit `7442dd90`, with two small fixes in `a4986b77` made before any result was seen).

We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

The same group (coordinator and two people), the "and" reading, rule pair (2,1), the coordinator misreading 10% of the time, and the memory on. We compared:

- the original five-unit system,
- the same plus a sixth unit that is always off and not connected to anything,
- the same with the sixth unit always off but wired in through an OR gate,
- the shared-coin system, with the coin always off, and with the coin on 10%, 30% and 50% of the time,
- the same group with the coin currently on,
- and an "or" version of the first and the shared-coin systems.

Our rule said the run would stop with no scoring if either control (the first and the shared-coin system) did not reproduce its earlier value. Both did, so it ran.

## What we found

| case | strength |
|---|---:|
| original five-unit system | 1.2363795 |
| plus an unconnected always-off unit | 1.2363795 |
| plus an always-off unit through an OR gate | 1.2363795 |
| shared-coin system, coin always off | 0.2906019 |
| shared-coin system, coin on 10%, 30%, 50% (coin currently off) | 0.2906019 (identical to 9 decimals) |
| shared-coin system, coin on 50%, coin currently on | 0.0000000 |

For the "or" reading, with the memory off, the five-unit and six-unit values are the same, 0.0269806.

**Held.** An unconnected silent unit changes nothing. The shared-coin value does not depend on how often the coin is on. With the coin currently on, the strength is 0.

**Refuted.** We predicted the OR-gate silent unit would lower the strength. It did not (1.2363795 both ways). We predicted the "or" reading would also drop. It did not. And we predicted the order original = unconnected > OR gate > shared coin, which fails because the OR-gate case equals the original.

**Two fixes made before any result was seen.** The first run passed both controls and then crashed, because one state we picked cannot occur in the system we chose (PyPhi raises an error). We changed two cases to states that can occur, wrote that down and pushed it, and then ran.

**Seen afterward, not predicted.** At the memory-off state all three versions give 0. At the state with the coordinator on and the memory on, the original gives 0.0103066 and the shared-coin system 0.0058249; at two other states they are equal (0.0057824). So the shared-coin system differs from the original in some states and not others. One idea we did not test: when the memory is on, an OR gate cannot depend on the silent unit, but the shared coin's flip always does, which might be why only the coin changes the number.

## What it means

Our earlier explanation, as written, is not confirmed. A silent unit can change PyPhi's verdict about other units, but not by merely being there, and not through every kind of wiring we tried. The five-unit and six-unit systems are different for PyPhi, and we do not yet know exactly why. So the comparisons in the one-coin post to the five-unit baseline, including one prediction that seemed to hold, should not be relied on. This is about these models, not about real organisations.

## Limits

One rule pair, one error rate, one group, one kind of OR gate, and an "or" comparison at a state where nothing happens.

## The code

- Study: [org_frontier/studies/silent_unit/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/silent_unit)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/silent_unit/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/silent_unit/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/silent_unit/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
