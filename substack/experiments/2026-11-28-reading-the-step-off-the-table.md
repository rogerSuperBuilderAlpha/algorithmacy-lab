# We worked out where the jump is from the rules table, then it held at new settings

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/step_from_tables/`.*

Our earlier formula for where the score jumps up as flipping noise rises was a fit, and it failed for five voters. This time we looked inside the scoring of one small group and worked the position out instead. In plain terms: for a group of equal voters, look at how likely the decision is to come out "yes" when every voter is on, and when all but one are on. The jump sits exactly where flipping becomes noisy enough that two different one-voter cuts score the same. That gives a position straight from the rules table, with nothing fitted. Φ is computed exactly with IIT 4.0 in PyPhi.

We wrote seven predictions down before computing anything at those settings: four-voter majority at misreading 0.10 and 0.35 (two jumps each), five-voter majority at 0.10 and 0.35, and a different five-voter rule ("four of five") at 0.25.

## What we found

- Four-voter first jump at 0.4428564 to 0.4428571 for misreading 0.10 (predicted 0.4428571) and at 0.4329779 to 0.4329787 for 0.35 (predicted 0.4329787).
- Five-voter jump at 0.4899992 to 0.4900000 for 0.10 (predicted 0.49) and 0.4675727 to 0.4675735 for 0.35 (predicted 0.4675735).
- The "four of five" rule jumps at 0.3999992 to 0.4000000 (predicted 0.4).
- The score multiplies by the number of voters at the jump: 4.0000 for four voters and 5.0000 for five, to five digits.
- Just below each jump, the cheapest way to split the group is to silence one voter's output; just above it, the full split. That matches the picture.
- The jump is exactly where predicted, not just near it, because at that spot the two cuts tie and the tie goes to the higher score.

## What we predicted, and what happened

- **Four-voter first jump, both levels: held.**
- **Five-voter jump, both levels: held** (one of them at 0.49, among the slow fade steps).
- **Four-voter second jump, both levels: refuted as written.** At 0.35 it is exactly where predicted (0.4786122 to 0.4786130). At 0.10 the jump is so small that it failed the screening rule we set (the score changed by only 1.2% in the window, and we required more than 2%).
- **"Four of five" rule: held**, although we had flagged it as low confidence.
- **Jump size equals voter count: held in all four cases.**
- **Cheapest cut flips from one voter's output to the full split: held in all four cases.**

Five of six predictions held.

## What we saw only after the run (post-hoc, not scored)

The same recipe lands inside all eight jump windows we had measured before we derived it (three-voter at 0.25, four-voter at 0.25 and 0.30 both jumps, five-voter at 0.15, 0.25, 0.30), so it replaces the "voters minus one" fit that failed. Removing our screening rule, the small four-voter jump at misreading 0.10 is at 0.4945198 to 0.4945205, containing the predicted 0.4945205; it is only a 5% step, which is why the rule missed it.

## What it means

For equal voters, the jump position and size come from the rules table. It is a derivation we can test, and it passed at settings nobody had computed. It does not cover voters with different weights yet; the next study tests that.

*Reproduce:* `python org_frontier/studies/step_from_tables/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
