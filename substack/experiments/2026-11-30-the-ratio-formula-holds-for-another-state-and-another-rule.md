# The slightly-negative-cut formula holds for another state and another rule

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/ratio_other_rules/`.*

An earlier study found that when everyone but the last light voter is on, under the rule with weights 3, 1, 1 and 1, the 24th cut's backward-looking ratio equals 4ε(1 − ε). This study asks whether that formula also holds for a different starting state of the same rule, and for the same-numbered cut of a nearby rule with weights 2, 1, 1 and 1. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

The formula held in every case we scored, to machine precision.

For the other starting state of the original rule — last-but-one light off — the walk again stops at the 24th cut with a slightly negative score whose ratio is 4ε(1 − ε), and among all 1,061 cuts the unique cheapest is the later isolate of the missing voter, at position 301.

- At misreading 0.15 and noise 0.470, the ratio is 0.9964. The score is −0.000352479. The unique cheapest cut is position 301, at −0.001511842.
- At misreading 0.15 and noise 0.490, the ratio is 0.9996. The score is −0.000036322. The unique cheapest cut is position 301, at −0.000458536.
- At misreading 0.25 and noise 0.460, the ratio is 0.9936. The score is −0.000566133. The unique cheapest cut is position 301, at −0.001838042.
- At misreading 0.25 and noise 0.485, the ratio is 0.9991. The score is −0.000072609. The unique cheapest cut is position 301, at −0.000614060.

For the nearby rule, the same-numbered 24th cut also has ratio 4ε(1 − ε): 0.9964 at misreading 0.15 and noise 0.470, and 0.997696 at misreading 0.30 and noise 0.476.

One thing we did not predict, and so did not score: under the nearby rule the walk does not stop at the 24th cut. It stops one cut earlier, at the 23rd, with a score of exactly 0. The 24th cut itself is slightly negative (−0.000341958 and −0.000178680 at the two points) and is never reached. The formula still describes that unreached cut.

## What we predicted, and what happened

- **In all four cases of the other starting state, the walk stops at cut 24 and the ratio equals 4ε(1 − ε): held.**
- **In all four of those cases, the stop score is below zero: held.**
- **In all four of those cases, the unique cheapest cut among the 1,061 is the isolate of the missing voter at position 301: held.**
- **Under the nearby rule, at misreading 0.15 and noise 0.470, the 24th cut's ratio equals 4ε(1 − ε): held.**
- **The same at misreading 0.30 and noise 0.476: held.**

Five of five predictions held.

## What it means

The formula is not special to one starting state, and it is not special to one rule. It also describes the same-numbered cut of a nearby four-voter rule, even when the walk stops a cut earlier and never reports that cut. Next: a derivation of 4ε(1 − ε) from the table, term by term.

*Reproduce:* `python org_frontier/studies/ratio_other_rules/derivation.py`, then `run.py --quick`, then `run.py --write`.
