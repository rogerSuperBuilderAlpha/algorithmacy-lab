# The slightly-negative-cut formula holds for a whole family of cuts

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/ratio_cut_family/`.*

An earlier study found a simple formula for the backward-looking ratio of the slightly negative cut at which PyPhi often stops: 4ε(1 − ε), where ε is the flip-noise rate. A look at already-measured points had shown that this formula was not just about that one stop cut: six cuts shared it, three of them a two-part cut toward the missing voter and one other voter, and three of them a closer split of the same links. This study tests whether that six-cut family still follows the formula at new noise rates, on two other voting rules, and when the heavy voter is the one who is off. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All five predictions held. The six-cut family has backward-looking ratio 4ε(1 − ε) at both new noise rates of the original rule, on the F1 rule, on the nearby five-party rule with a weight-4 voter, and — in the analogous six cuts — when the heavy voter is off instead of a light voter. In the four one-light-off cases, the six cuts also share a single raw score at each point.

- At misreading 0.20 and noise 0.460 on (3,1,1,1), all six cuts have ratio 0.9936 and share the raw score −0.000608553104.
- At misreading 0.20 and noise 0.490 on the same rule, all six have ratio 0.9996 and share the raw score −0.000034026845.
- On F1 at misreading 0.20 and noise 0.460, the same six positions have ratio 0.9936 and share the raw score −0.000755783694. The walk itself still stops earlier, at cut 23, which is not in the family.
- On (4,1,1,1) with quota 5, at the same point, the same six positions have ratio 0.9936 and share the raw score −0.000608553104, the same shared score as (3,1,1,1) at that point.
- When the heavy voter is off (state 10111), the analogous six cuts also have ratio 0.9936 and share that same raw score −0.000608553104.

## What we predicted, and what happened

- **On (3,1,1,1) at both new noise rates, all six family cuts have ratio 4ε(1 − ε): held.**
- **On F1, the same six positions have that ratio: held.**
- **On (4,1,1,1), the same six positions have that ratio: held.**
- **When the heavy voter is off, the analogous six cuts have that ratio: held.**
- **In the four one-light-off cases, the six family cuts share one raw score: held.**

Five of five predictions held.

## What it means

The formula 4ε(1 − ε) is not a property of whatever cut the walk happens to stop at. It belongs to a six-cut family that can be named in advance, and that family keeps the formula on nearby rules and when a different voter is the one who is off. The walk may stop earlier at a different cut, as it does on F1 and when the heavy voter is off, but the family is still there, later in the list, with the same formula. Next: a derivation of the formula from the transition table, and whether a two-off state has an analogous family.

*Reproduce:* `python org_frontier/studies/ratio_cut_family/derivation.py`, then `run.py --quick`, then `run.py --write`.
