# Everyone-off jumps at the usual place

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/all_off_f1_and_five/`.*

In two earlier studies, when everyone was on, a joint cut of the two light voters stayed cheapest past the usual table place, and the jump came later. A different four-voter rule had shown the same kind of later jump for everyone-off. This study asks whether everyone-off of those two later-jumping rules also jumps later than usual. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

A table-only comparison said no: the two-light joint cut crosses earlier than the usual everyone-off place, and at that usual place the full split is already cheaper. The observed jump should be the usual place, with a jump of four for the four-voter rule and five for the five-voter rule.

## What we found

All four tests landed on the usual everyone-off place. The jump is four for (2, 2, 1, 1) and five for (2, 2, 2, 1, 1).

- At misreading 0.15, the (2, 2, 1, 1) jump is at 0.4930151 to 0.4930161, against the usual everyone-on place 0.4543478. Jump 3.99964.
- At misreading 0.30, that rule jumps at 0.4851239 to 0.4851249, against 0.4538462. Jump 3.99973.
- At misreading 0.20, the (2, 2, 2, 1, 1) jump is at 0.4865671 to 0.4865680, against the everyone-on place 0.4876712. Jump 4.99963.
- At misreading 0.30, that rule jumps at 0.4815690 to 0.4815700, against 0.4844380. Jump 4.99994.

Before the jump, the cheapest cut silences one light voter. After it, the full split is cheapest.

## What we predicted, and what happened

- **The (2, 2, 1, 1) place at misreading 0.15, with a jump of four: held.**
- **The (2, 2, 1, 1) place at misreading 0.30, with a jump of four: held.**
- **The (2, 2, 2, 1, 1) place at misreading 0.20, with a jump of five: held.**
- **The (2, 2, 2, 1, 1) place at misreading 0.30, with a jump of five: held.**
- **Cheapest cut is one light voter, then the full split, in all four: held.**

Five of five predictions held.

## What it means

Everyone-off of these two rules does not follow the later-jump pattern of their everyone-on states. The usual everyone-off table place is the one that landed. Next: other starting states of these rules, including one light voter off.

*Reproduce:* `python org_frontier/studies/all_off_f1_and_five/derivation.py`, then `run.py --quick`, then `run.py --write`.
