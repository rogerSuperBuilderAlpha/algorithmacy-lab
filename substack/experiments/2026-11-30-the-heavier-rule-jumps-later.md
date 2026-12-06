# The heavier rule jumps later, by five thirds

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/five_party_joint_cut/`.*

Last time, a five-voter rule with one person who counts as three had no jump at the usual table place, in the everyone-on starting state. The cheapest cut was already a joint cut of three of the four light voters, leaving the heavy voter and one light voter with the source. We wrote a formula for when that joint cut gives way to the full split, and tested it at four misreading levels, including two new ones. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All four tests landed on the predicted place. The jump is 5/3, not 5, and it sits later than the usual table place.

- At misreading 0.10, the jump is at 0.4881490 to 0.4881500, against the usual table place 0.4842308. Jump 1.66662.
- At misreading 0.15, the jump is at 0.4851749 to 0.4851759, against 0.4814192. Jump 1.66657.
- At misreading 0.20, the jump is at 0.4837339 to 0.4837349, against 0.4807547. Jump 1.66665.
- At misreading 0.30, the jump is at 0.4846739 to 0.4846749, against 0.4835849. Jump 1.66662.

Before the jump, the cheapest cut silences three of the four light voters together. After it, the full split is cheapest.

## What we predicted, and what happened

- **The 0.10 place, with a jump of five thirds: held.**
- **The 0.15 place, with a jump of five thirds: held.**
- **The 0.20 place, with a jump of five thirds: held.**
- **The 0.30 place, with a jump of five thirds: held.**
- **Cheapest cut is three light voters together, then the full split, in all four: held.**

Five of five predictions held.

## What it means

When a voter counts as three, the cheap cut in the everyone-on state is not silencing one light voter, but silencing three at once. That cut stays cheapest past the usual table formula, and when the full split finally wins, the score only multiplies by five thirds, because of how PyPhi rescales the two cuts. The place can be read off the table.

*Reproduce:* `python org_frontier/studies/five_party_joint_cut/derivation.py`, then `run.py --quick`, then `run.py --write`.
