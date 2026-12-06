# Two voters copying the same source still never produce a tie on the effect side

*We hoped to find a tie between equally good "effect" states that actually changes Φ. We built twin nodes, which should
be perfectly symmetric, and found none: 0 ties in 6,144 states. One of six predictions held, two were refuted and three
could not be tested.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

When PyPhi has several equally good states it must pick one. [Last time](2026-11-28-the-coin-that-makes-ties.md) the only
ties on the "effect" side came from a fair coin, and picking either never changed Φ. Twin nodes are another natural place
for a tie, so we tried them.

## What we ran

Three parts: two twins that each copy a third part (with some chance of a mistake), and the third part follows each of the
256 possible rules of the three. Mistake chances of 0.1, 0.25 and 0.4: 768 setups, 6,144 states. We counted ties on both
sides and scored every way of breaking them. Six predictions were written first.

## What we found

- **No effect-side ties.** Zero in all 6,144 states. We had predicted at least 13 of 256 setups would show one at the middle
  noise level. That prediction and the one that at least one tie would change Φ were refuted. The three predictions
  about what such ties would look like could not be tested.
- **Cause-side ties are everywhere.** 74.6%, 85.9% and 85.9% of states had one. That prediction held.

## After the fact

We then made one twin a fair coin only in some states. Still none: 0 of 2,048 states. We chose this because the earlier fair coin
worked. Our reading, which we did not test, is that an effect-side tie needs an exact symmetry that a fair coin in every state
gives and these do not.

## What it means

Ties on the effect side are rare enough that so far they have never mattered. The only effect-side ties we know of come from
a coin that is fair in every state, and they never change Φ. We have not found one that does.

## Source

- Study: [org_frontier/studies/twin_effect_ties/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/twin_effect_ties)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/twin_effect_ties/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/twin_effect_ties/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/twin_effect_ties/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
