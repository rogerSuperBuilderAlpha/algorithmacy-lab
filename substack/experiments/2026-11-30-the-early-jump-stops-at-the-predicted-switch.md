# The early jump stops at the predicted switch

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/early_offset_switch/`.*

Last time, in a voting rule with a "3" voter and three "1" voters needing 4 votes, two situations sometimes jumped a little earlier than the usual table place. We had a formula for that offset, read from the rules table. The formula also said where the early jump should stop: just after a misreading level of about 0.176 when the source is off and every voter is on, and just after about 0.21 when the source is on and every voter is off. This study is a tight check of those two switches, at four new misreading levels just below and just above them. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

At the exact switches themselves, the early place and the usual place sit closer together than our usual 0.000001 resolution, so a tight bracket could not tell them apart. We therefore tested nearby levels where the two places are farther apart than that.

## What we found

All four tests landed on the predicted place, with a jump of four, from a cut that silences one "1" voter to the full split.

- At misreading 0.17, "source off, every voter on" still jumps early: 0.4951481 to 0.4951491, against the usual place 0.4951616. Jump 3.99952.
- At misreading 0.18, that same situation jumps at 0.4947300 to 0.4947310, which is the usual place. Jump 3.99971.
- At misreading 0.206, "source on, every voter off" still jumps early: 0.4936152 to 0.4936162, against the usual place 0.4936267. Jump 3.99984.
- At misreading 0.212, that situation jumps at 0.4933790 to 0.4933800, which is the usual place. Jump 3.99954.

## What we predicted, and what happened

- **The 0.17 "source off, voters on" place, still a little early: held.**
- **The 0.18 "source off, voters on" place, equal to the usual one: held.**
- **The 0.206 "source on, voters off" place, still a little early: held.**
- **The 0.212 "source on, voters off" place, equal to the usual one: held.**
- **Cheapest cut is one low-weight voter, then the full split, in all four: held.**

Five of five predictions held.

## What it means

The early jump does not fade gradually. Below the switch, the formula's early place is the one that shows up; above it, the usual table place is exact again. The two switches sit where the table formula said they would. Next: other starting states of this rule near the switches, and whether similar switches show up in the five-voter rules.

*Reproduce:* `python org_frontier/studies/early_offset_switch/derivation.py`, then `run.py --quick`, then `run.py --write`.
