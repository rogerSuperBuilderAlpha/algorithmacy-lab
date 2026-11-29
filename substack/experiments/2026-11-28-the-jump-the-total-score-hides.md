# The jump the total score hides: it is there, exactly where the table says

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/weighted_state_step/`.*

Last time one voting rule, with a "3" voter and three "1" voters needing 4 votes, showed no jump in its overall score where our table-based formula said there should be one. A quick look afterwards suggested the jump was there in one particular situation (everyone on) but hidden by the overall score, which takes the best over all situations. This time we measured that jump properly, at three noise levels, with the predicted positions written down first. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- In the everyone-on situation, the score jumps at 0.4905751 to 0.4905759 for misreading 0.30 (predicted 0.4905759), at 0.4960169 to 0.4960177 for 0.15 (predicted 0.4960177) and at 0.4913036 to 0.4913043 for 0.40 (predicted 0.4913043).
- The score multiplies by 3.99998 at the jump in all three, so by four, as for the equal-voter groups.
- Before the jump the cheapest cut silences one of the "1" voters. After it, the full split is cheapest.
- Two other situations (the source on and every voter off, and the source off and every voter on) jump at the same place at misreading 0.30, by the same factor.
- The overall score does not show it. Its change across the jump is 1.09 times at misreading 0.30, 1.0 times at 0.15 and 1.05 times at 0.40.

## What we predicted, and what happened

- **Jump at the predicted place at all three levels: held** (one level, 0.30, was partly seen beforehand, so only two were fully in advance).
- **Jump size four: held.**
- **Cheapest cut is one low-weight voter, then the full split: held.**
- **The other two situations jump at the same place (exploratory): held.**
- **The overall score shows a jump of more than two times at one of the two new levels: refuted.** It showed 1.0 and 1.05.

Four of five predictions held.

## What we saw only after the run (post-hoc, not scored)

At misreading 0.30 and 0.40 the overall score is set by "everyone off" before the jump and by "source on, every voter off" after it, and both are higher than the everyone-on situation even after its jump (0.004943 against 0.005637 at 0.30). At 0.15 the overall score is set by "source on, every voter off" on both sides of the jump. We did not check whether that situation jumps at 0.15 or 0.40.

## What it means

The table-based jump position is right for this rule in the everyone-on situation. The overall score is the best across situations, so a jump in one of them can be invisible in it. Next: why the other situations share the position.

*Reproduce:* `python org_frontier/studies/weighted_state_step/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
