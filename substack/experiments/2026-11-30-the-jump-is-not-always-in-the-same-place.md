# The jump is not always in the same place

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/other_state_steps/`.*

Last time, in a voting rule with a "3" voter and three "1" voters needing 4 votes, the everyone-on situation jumped exactly where a table-based formula said it would, at three noise levels, and two other situations shared that same place at misreading 0.30. This time we checked those other situations at new noise levels, and we checked whether the everyone-off situation follows the table's flip formula. The predictions were written down first. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

- When the source is off and every voter is on, the jump sits exactly at the predicted place for misreading 0.40 (0.4913036 to 0.4913043, predicted 0.4913043), and the score multiplies by 3.99998, so by four. At misreading 0.15 it still jumps by 3.99978, and the cheapest cut is still one "1" voter and then the full split, but the jump is at 0.4959693 to 0.4959700, a little earlier than the predicted 0.4960177.
- When the source is on and every voter is off, the jump sits exactly at the predicted place for misreading 0.40, again by 3.99998. At misreading 0.15 it does not jump at that place (the full split is already cheapest), and it also does not jump at the flip formula's place (a single "1" voter is still cheapest).
- The everyone-off situation does not jump at the flip formula's place at misreading 0.15, 0.30 or 0.40. The cheapest cut there is already a joint cut of the three "1" voters.

## What we predicted, and what happened

- **Source off, every voter on: jump at the predicted place, by four, with the same cut, at both new levels: refuted.** It held at 0.40. At 0.15 the size and the cut were as predicted, but the place was slightly early.
- **Source on, every voter off, at misreading 0.40: jump at the predicted place, by four, with the same cut: held.**
- **Source on, every voter off, at misreading 0.15: no jump at the usual predicted place: held** (partly seen beforehand).
- **That same situation jumps at the flip formula's place at misreading 0.15 (exploratory): refuted.** No jump in that window.
- **Everyone off jumps at the flip formula's place at all three levels (exploratory): refuted.** No jump in any of those windows.

Two of five predictions held.

## What we saw only after the run (post-hoc, not scored)

At misreading 0.15, the "source on, every voter off" situation is still a single-voter cut at the high end of the flip-formula window (0.4791247) and is already the full split at the low end of the usual window (0.4959177). So a jump sits between those two places, at neither predicted position. We did not measure it more tightly. The everyone-off situation's cheapest cut, a joint cut of the three "1" voters, is a kind of cut we have not yet written a formula for.

## What it means

Sharing a jump at one noise level does not mean sharing it at every level, and the table's flip formula did not mark a jump in the everyone-off situation. Next: why the source-off jump sits slightly early at one level, and where the missing jumps actually are.

*Reproduce:* `python org_frontier/studies/other_state_steps/run.py --quick`, then `run.py --write`.
