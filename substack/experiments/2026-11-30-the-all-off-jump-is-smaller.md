# The all-off jump is smaller

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/joint_cut_00000/`.*

Last time, in a voting rule with a "3" voter and three "1" voters needing 4 votes, the "everyone off" situation did not jump at the usual all-off table place. The cheapest cut was already a joint cut of the three light voters, leaving the heavy voter with the source. We wrote a formula for when that joint cut gives way to the full split, and tested it at four misreading levels. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All four tests landed on the predicted place. The jump is 4/3, not 4, and it sits later than the old all-off place, still short of the usual all-on place.

- At misreading 0.10, the jump is at 0.4892022 to 0.4892029, against the old all-off place 0.4827751. Jump 1.33332.
- At misreading 0.15, the jump is at 0.4863029 to 0.4863037, against 0.4790247. Jump 1.33327.
- At misreading 0.20, the jump is at 0.4848286 to 0.4848293, against 0.4777778. Jump 1.33327.
- At misreading 0.40, the jump is at 0.4908352 to 0.4908359, against 0.4892857, and still short of the usual all-on place 0.4913043. Jump 1.33329.

Before the jump, the cheapest cut silences the three light voters together. After it, the full split is cheapest.

## What we predicted, and what happened

- **The 0.10 place, with a jump of four thirds: held.**
- **The 0.15 place, with a jump of four thirds: held.**
- **The 0.20 place, with a jump of four thirds: held.**
- **The 0.40 place, with a jump of four thirds: held.**
- **Cheapest cut is the three light voters together, then the full split, in all four: held.**

Five of five predictions held.

## What it means

When everyone is off, the cheap cut is not silencing one light voter, but silencing all three at once. That cut stays cheapest past the old all-off formula, and when the full split finally wins, the score only multiplies by four thirds, because of how PyPhi rescales the two cuts. The place can be read off the table. Next: the same kind of rule with five voters.

*Reproduce:* `python org_frontier/studies/joint_cut_00000/derivation.py`, then `run.py --quick`, then `run.py --write`.
