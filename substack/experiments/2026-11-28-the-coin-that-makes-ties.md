# Ordinary noise never creates a tie on the effect side, but one fair coin creates them everywhere

*When PyPhi has several equally good states it has to pick one. So far every tie we met was on the "cause" side. We
tested whether noise would create ties on the "effect" side. It did not, in any of 4,248 states. Two of six predictions
held, three were refuted and one could not be tested. After the fact, we found one thing that does it: a coin flip.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In our four-voter family, ties between equally good states showed up on the cause side in 2,696 of 2,704 states and on
the effect side never. That left half of the tie rule untested. We guessed that adding noise would create effect-side ties.

## What we ran

200 random three-part networks, each part following a random rule, each made noisy so that it does the wrong thing with
probability 0, 0.1 or 0.25. In every state each network can be in (4,248 in total) we counted the tied states on both
sides and scored every way of resolving them. Six predictions were written first.

## What we found

- **No effect-side ties at all.** None in 1,048 states with no noise, none in 1,600 states at each noise level. We
  had predicted that between 2% and 30% of networks would show one, so those two predictions were refuted. The prediction
  of none without noise held, and the one about the share of effect-side ties being lower than cause-side held trivially.
- **Cause-side ties are everywhere.** Some state had a cause-side tie in 198 of 200 networks at every noise level. The
  share of states with one was 39.3% without noise, 50.4% at 0.1 and 57.5% at 0.25. We had predicted it would fall with
  noise, so that was refuted. The sets of states differ between levels, so this comparison is rough.
- **One prediction could not be tested**, because it was about how much effect-side ties change Φ and there were none.

## After the fact

We then replaced one part with a fair coin (an even chance of either result, whatever else happens). This was chosen
after seeing the empty result, on the reasoning that a coin gives both outcomes the same probability. Every one of the
3,054 states then had an effect-side tie, always between exactly two states. Yet the choice never changed Φ: 0 of
3,054. This is a description, not a test.

## What it means

Effect-side ties need exactly equal chances. Random noise on its own does not produce them; a fair coin does. In that
case the tie is harmless, since both choices give the same Φ. We have still not found an effect-side tie that matters.

## Source

- Study: [org_frontier/studies/effect_side_ties/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/effect_side_ties)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/effect_side_ties/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/effect_side_ties/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/effect_side_ties/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
