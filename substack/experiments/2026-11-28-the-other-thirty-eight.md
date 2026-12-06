# The tie-order explanation holds for all 62 five-voter rules, not just the 24 we tried first

*Last time we explained why a five-voter rule and its yes/no mirror image can get different default answers from PyPhi, but only for 24 of 62 rules. We ran the other 38.
Every prediction held.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Last time ([flip the tie order](2026-11-28-flip-the-tie-order.md)) the claim was: PyPhi settles ties by taking the first state in its numbering, and swapping yes and no
reverses the numbering. So the mirror image's default answer should equal what you get from the original by taking the last tied state. It worked for 24 rules. The
open question was whether it would also work for the 38 we had not run.

## What we guessed

Before running anything we wrote down: for all 38, taking the last tied state gives the mirror image's default value, and taking the first gives the rule's own default,
and over all 62 both checks pass 62 of 62. For these 38 we already knew the default and the mirror image's default agree, so we expected the first and last choices to give the
same number. We also guessed the 38 runs would take under 45 minutes.

## What we found

- **Last tied state matches the mirror image's default in 38 of 38**, and first tied state matches the rule's own default in 38 of 38.
- **Over all 62 rules, both checks pass 62 of 62.**
- **No ties on the effect side, and the first and last choices gave the same number for all 38,** as predicted.
- **The run took 24 minutes** (limit we set: 45), on a shared machine.
- 26 of the 38 rules score above zero under one of the tie choices.

## What it means

The whole difference between a rule and its mirror image, in this family, is PyPhi's choice among tied states. One tie table per rule predicts both default answers.
One caution: for these 38 the two defaults already agreed, so the stronger test was 76 of 76 comparisons with the stored values, not the "first equals last" part.

## Source

- Study: [org_frontier/studies/flip_default_rest/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/flip_default_rest)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flip_default_rest/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/flip_default_rest/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/flip_default_rest/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
