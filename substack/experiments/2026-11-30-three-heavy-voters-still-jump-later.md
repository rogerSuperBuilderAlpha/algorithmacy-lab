# Three heavier voters, and the jump is still later

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/five_party_two_light_joint/`.*

The last two studies found a table formula for when a joint cut of equally light voters gives way to the full split: first on a five-voter rule with one person who counts as three, then on a four-voter rule with two people who count as two. We tested the same formula on a new five-voter rule, never measured before: three people who count as two, two who count as one, and a quota of four. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All four tests landed on the predicted place. The jump is 5/2, and it sits later than the usual table place.

- At misreading 0.10, the jump is at 0.4961525 to 0.4961530, against the usual table place 0.4950617. Jump 2.49980.
- At misreading 0.15, the jump is at 0.4929423 to 0.4929431, against 0.4911434. Jump 2.49978.
- At misreading 0.20, the jump is at 0.4899271 to 0.4899280, against 0.4876712. Jump 2.49985.
- At misreading 0.30, the jump is at 0.4865390 to 0.4865400, against 0.4844380. Jump 2.49981.

Before the jump, the cheapest cut silences the two light voters together. After it, the full split is cheapest.

## What we predicted, and what happened

- **The 0.10 place, with a jump of five halves: held.**
- **The 0.15 place, with a jump of five halves: held.**
- **The 0.20 place, with a jump of five halves: held.**
- **The 0.30 place, with a jump of five halves: held.**
- **Cheapest cut is the two light voters together, then the full split, in all four: held.**

Five of five predictions held.

## What it means

The same table formula works on this new five-voter rule, which had not been measured before. When two light voters are equally cheap to silence, the cheap cut in the everyone-on state is silencing both at once. That cut stays cheapest past the usual table place, and when the full split finally wins, the score multiplies by five halves, because of how PyPhi rescales the two cuts. The place can be read off the table.

*Reproduce:* `python org_frontier/studies/five_party_two_light_joint/derivation.py`, then `run.py --quick`, then `run.py --write`.
