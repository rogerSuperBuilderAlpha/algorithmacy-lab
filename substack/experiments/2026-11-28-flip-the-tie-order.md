# Flip every yes and no, and PyPhi's default can change its answer: the reason is the order of ties

*Last time, five-voter count rules and their mirror images disagreed under PyPhi's default in 16 of 62 cases. We predicted why, and the prediction was right in
all 24 cases we ran. Five of six predictions held; one was only a timing guess.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Take a rule where five voters copy a mediator and the mediator's next value depends only on how many voters said yes. Swap every yes and no and reverse the
count, and you get the same network described the other way round. Its best-case score is identical
([five voters, count only](2026-11-28-five-voters-count-only.md)). But PyPhi's default answer differed in 16 of the 62 rules.

## What we guessed

PyPhi settles ties by taking the first state in its numbering. Swapping yes and no turns every state number upside down, so "first" becomes "last". If that is
the whole story, the default answer for the mirror image should equal what you get from the original by taking the last tied state instead of the first.

## What we found

- **It was the whole story, in every case we ran.** For all 16 rules whose default differed from their mirror image, taking the last tied state gave the mirror image's
  default value exactly (16 of 16). The same held for 8 rules that agreed (8 of 8).
- **Taking the first tied state reproduced each rule's own default,** 24 of 24.
- **The first and last choices really differ for those 16 rules** (16 of 16) and not for the 8 controls (0 of 8).
- **No ties on the effect side,** as predicted.
- **One guess missed.** We guessed the 24 runs would take under 20 minutes. They took 22 minutes on a shared machine.

## What it means

Two descriptions of the same network can get different default answers, and now we know exactly why in this family: the tie order flips with the description. The best-case
number does not have this problem. We ran 24 of the 62 rules, not all of them.

## Source

- Study: [org_frontier/studies/flip_default_pick/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/flip_default_pick)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flip_default_pick/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flip_default_pick/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/flip_default_pick/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
