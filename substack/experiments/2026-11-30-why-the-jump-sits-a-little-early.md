# Why the jump sits a little early

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/early_offset_formula/`.*

Last time, in a voting rule with a "3" voter and three "1" voters needing 4 votes, two situations jumped a little earlier than the usual table place, and only at a low misreading level. We wrote a formula for that offset, read from the rules table, and tested it at two new misreading levels. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All four new tests landed on the predicted place, with a jump of four, from a cut that silences one "1" voter to the full split.

- At misreading 0.10, "source off, every voter on" jumps at 0.4979094 to 0.4979102, about 0.00008 earlier than the usual place 0.4979899. Jump 3.99937.
- At misreading 0.20, that same situation jumps at 0.4938772 to 0.4938781, which is the usual place. Jump 3.99960.
- At misreading 0.10, "source on, every voter off" jumps at 0.4978766 to 0.4978773, about 0.00011 earlier than the usual place 0.4979899. Jump 3.99942.
- At misreading 0.20, that situation is still a little early: 0.4938518 to 0.4938526, against the usual place 0.4938776. Jump 3.99953.

## What we predicted, and what happened

- **The 0.10 "source off, voters on" place, not the usual one: held.**
- **The 0.20 "source off, voters on" place, equal to the usual one: held.**
- **The 0.10 "source on, voters off" place, not the usual one: held.**
- **The 0.20 "source on, voters off" place, still a little early: held.**
- **Cheapest cut is one low-weight voter, then the full split, in all four: held.**

Five of five predictions held.

## What it means

When the source and the voters disagree, the "what would have produced this" side of the full split can be slightly cheaper than the "what happens next" side. That makes the full split win a little sooner than the usual formula. Once misreading is high enough, the "what happens next" side is the tighter one again, and the usual formula is exact. The offset itself can be read off the table; we did not have to fit it after the fact. Next: the all-off situation, whose cheapest cut is a joint cut of three voters, and then five-party rules.

*Reproduce:* `python org_frontier/studies/early_offset_formula/derivation.py`, then `run.py --quick`, then `run.py --write`.
