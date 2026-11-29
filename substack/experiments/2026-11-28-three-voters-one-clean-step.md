# Three voters have one clean step, and it is exactly a tripling

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/maj3_second_upsteps/`.*

When three voters decide by "two of three" and the flipping noise rises, the group's score jumps up at one spot. Other rules we have tested show a second, smaller jump above the first, so we asked whether three voters do too. We also checked a number we had worked out by looking inside one three-voter group: that the jump is a factor of exactly 3. We did both at five misreading levels never computed for three voters: 0.08, 0.18, 0.27, 0.38 and 0.44. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- One jump and only one, at every misreading level, scanning flipping from 0.4000 to 0.4975.
- Each jump is where the formula says, pinned down to a window about a millionth wide: for example 0.4378998 to 0.4379004 at misreading 0.27 (formula 0.4379) and 0.4735999 to 0.4736005 at 0.44 (formula 0.4736).
- The score multiplies by 3 across each jump, to within 0.00006 (2.99994 to 2.99999).
- A check on a case we already knew (misreading 0.25) passed first.

## What we predicted, and what happened

- **The formula's spot is inside the jump at all five levels: held.**
- **Exactly one jump at each level: held.** We had said this was a low-to-moderate-confidence guess.
- **The jump is a factor of 3, within 3%: held** (it is within 0.006%).

All three predictions held.

## What it means

Three voters have no second jump on this grid. The tripling comes from a short argument we made from the exact scoring rule: at the jump, the cheapest cut changes from one that silences a single voter's output to the full split, and the full split scores exactly three times what a one-voter input cut scores. That argument predicts a jump of about four for four voters and about five for five voters; the next study tests that, and tests a formula for the jump position derived the same way, at settings nobody has computed.

A note on what we did not show: the absence of a second jump is on a 0.0025 grid with a 5% size threshold, so a smaller or narrower jump could have been missed.

*Reproduce:* `python org_frontier/studies/maj3_second_upsteps/run.py --quick`, then `run.py --write`.
