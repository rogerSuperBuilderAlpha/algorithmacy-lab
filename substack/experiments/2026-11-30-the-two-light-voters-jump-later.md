# The two light voters jump later, by two

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/f1_joint_cut/`.*

Earlier, a four-voter rule with two people who count as two and two who count as one had no jump at the usual table place, in the everyone-on starting state. The cheapest cut was already a joint cut of the two light voters, leaving the two heavier voters with the source. We wrote a formula for when that joint cut gives way to the full split, and tested it at four misreading levels, including three new ones. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All four tests landed on the predicted place. The jump is 2, not 4, and it sits later than the usual table place.

- At misreading 0.10, the jump is at 0.4713471 to 0.4713480, against the usual table place 0.4636364. Jump 1.99993.
- At misreading 0.15, the jump is at 0.4630539 to 0.4630549, against 0.4543478. Jump 1.99995.
- At misreading 0.20, the jump is at 0.4583971 to 0.4583980, against 0.4500000. Jump 1.99996.
- At misreading 0.30, the jump is at 0.4593029 to 0.4593039, against 0.4538462. Jump 1.99996.

Before the jump, the cheapest cut silences the two light voters together. After it, the full split is cheapest.

## What we predicted, and what happened

- **The 0.10 place, with a jump of two: held.**
- **The 0.15 place, with a jump of two: held.**
- **The 0.20 place, with a jump of two: held.**
- **The 0.30 place, with a jump of two: held.**
- **Cheapest cut is the two light voters together, then the full split, in all four: held.**

Five of five predictions held.

## What it means

When two light voters are equally cheap to silence, the cheap cut in the everyone-on state is not silencing one of them, but silencing both at once. That cut stays cheapest past the usual table formula, and when the full split finally wins, the score only doubles, because of how PyPhi rescales the two cuts. The place can be read off the table.

*Reproduce:* `python org_frontier/studies/f1_joint_cut/derivation.py`, then `run.py --quick`, then `run.py --write`.
