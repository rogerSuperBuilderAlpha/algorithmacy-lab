# A three-and-two rule also jumps later

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/three_two_joint_cut/`.*

In two earlier five-voter rules, the everyone-on jump was not at the usual table place. A joint cut of the light voters stayed cheapest past that place, and the later crossing with the full split had a formula read from the table. This study tests the same kind of formula on a nearby rule: one voter who counts as three, one who counts as two, and three who count as one, needing 5 votes. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All four tests landed on the predicted place. The jump is five thirds, and it sits later than the usual table place, by about 0.001.

- At misreading 0.10, the jump is at 0.4820220 to 0.4820229, against the usual table place 0.4807860. Jump 1.66658.
- At misreading 0.15, the jump is at 0.4765258 to 0.4765266, against 0.4751287. Jump 1.66665.
- At misreading 0.20, the jump is at 0.4732410 to 0.4732420, against 0.4718750. Jump 1.66662.
- At misreading 0.30, the jump is at 0.4731820 to 0.4731829, against 0.4722420. Jump 1.66662.

Before the jump, the cheapest cut silences the three light voters together. After it, the full split is cheapest.

## What we predicted, and what happened

- **The 0.10 place, with a jump of five thirds: held.**
- **The 0.15 place, with a jump of five thirds: held.**
- **The 0.20 place, with a jump of five thirds: held.**
- **The 0.30 place, with a jump of five thirds: held.**
- **Cheapest cut is the three light voters together, then the full split, in all four: held.**

Five of five predictions held.

## What it means

This is the third five-voter weighting in a row where the everyone-on jump is later than the usual table formula, and the cheap cut is a joint cut of the light voters. The place can again be read off the table. The gap here is only about 0.001, tighter than in the earlier five-voter cases, but the jump still landed on the predicted side of the usual place. Next: other starting states of this rule, and other states of the earlier five-voter and four-voter rules, including everyone-off.

*Reproduce:* `python org_frontier/studies/three_two_joint_cut/derivation.py`, then `run.py --quick`, then `run.py --write`.
