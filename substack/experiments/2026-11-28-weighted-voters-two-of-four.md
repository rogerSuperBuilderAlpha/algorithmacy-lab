# Voters with different weights: the jump formula held in two of four cases, and we can see why it missed the others

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/weighted_step_test/`.*

Last time we worked out where the score jumps for groups of equal voters, straight from the rules table, and it held. Here we asked whether the same idea carries over to groups where some voters count for more than others (a "2" voter and three "1" voters, say). The idea: in the all-on situation, find the voter whose removal changes the decision least, and the jump is where cutting that voter off ties with the full split. We wrote the six predicted jump positions down before computing anything for these groups. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- Four voters weighted 2-1-1-1, needing 3 votes, misreading 0.15: the jump is at 0.4750586 to 0.4750594, predicted 0.4750594.
- The same four voters needing 4 votes, misreading 0.30: the jump is at 0.4399992 to 0.4400000, predicted 0.44.
- In both, the score multiplies by 3.99998 at the jump (four voters, so 4), and the cheapest cut just before is one weight-1 voter's output. After the jump it is the full split.
- Two cases showed no jump in the overall score: weights 2-2-1-1 needing 4 votes (misreading 0.15) and weights 3-1-1-1 needing 4 votes (misreading 0.30).
- The opposite side of each rule (everyone off), which we predicted as a long shot, landed on the predicted value in both cases tried: 0.4861531 to 0.4861538 (predicted 0.4861538) and 0.4930147 to 0.4930155 (predicted 0.4930155).

## What we predicted, and what happened

- **Jump at the predicted place for the 2-1-1-1 rules: held.**
- **The same for 2-2-1-1 and 3-1-1-1: refuted.** There was no jump in the overall score where we looked.
- **Jump size always four: refuted as written,** because two of the four cases had no jump to measure. Where there was a jump, it was 4.
- **Cheapest cut is one low-weight voter's output, then the full split: refuted as written,** for the same reason. It held in the two cases with a jump.
- **Everyone-off side matches (30% sure beforehand): held,** in both cases.

Two of five predictions held.

## What we saw only after the run (post-hoc, not scored)

- **3-1-1-1 does jump, but the overall score hides it.** In the all-on situation the score goes from 0.001237 to 0.004887 across the window, and the cut changes from one voter's output to the full split, just as the idea says. But the overall score is the best over all situations, and a different situation (everyone off, 0.005226) sets it before the jump, so the maximum rises only from 0.005226 to 0.005573. We did not measure the exact jump size in that situation.
- **2-2-1-1 does not jump anywhere we looked.** In the all-on situation the cheapest cut is both weight-1 voters cut together, before and after. Our idea assumed a single voter is always the cheapest cut. When two voters are equally irrelevant, cutting both can be cheaper. That is our reading of the cuts we saw, not a derivation.

## What it means

The table-based jump position carries over to weighted groups in the cases where one low-weight voter is the cheapest cut. It misses when a pair of voters is the cheapest cut, and the overall score can hide a real jump. Next: derive the position for pair cuts.

*Reproduce:* `python org_frontier/studies/weighted_step_test/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
