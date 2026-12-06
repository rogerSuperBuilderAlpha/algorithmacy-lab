# Four voters step up earlier than three or five, so our "in between" guess was wrong

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/maj4_boundary_scan/`.*

For three-voter and five-voter majority we know where the score jumps up as the flipping noise rises: 0.4375 for three voters and 0.46875 for five, both at misreading 0.25. We wrote down, before computing anything, that four voters (a decision needs three of the four) would jump somewhere in between. Φ is computed exactly with IIT 4.0 in PyPhi, at misreading 0.25 and 0.30.

## What we found

- Four voters jump much earlier: at flipping 0.4166663 to 0.4166669 for misreading 0.25 (that is about 5/12), and at 0.4217389 to 0.4217395 for misreading 0.30.
- That is below the three-voter spot (0.4375, 0.44) and far below the five-voter spot (0.46875, 0.46625). So the jump position does not grow steadily with the number of voters: 4 voters, then 3, then 5.
- The four-voter rule with a quota of two scores the same as with a quota of three, at all 44 points we compared, to 10⁻¹⁵.
- At misreading 0.30 there is a second, smaller upward jump at 0.4784857 to 0.4784863.
- Overall the score still fades between flipping 0.4 and 0.4975 at both misreading levels.

## What we predicted, and what happened

- **At least one jump below 0.48 at both levels: held.**
- **Exactly one jump at each level: refuted.** Misreading 0.30 has two.
- **The jump lies between the three- and five-voter spots, at 0.25 and at 0.30: refuted both times.**
- **Quota two equals quota three: held.**
- **Lower score at flipping 0.4975 than at 0.4: held.**

Of six predictions, three held and three were refuted. A check on a case we already knew (three voters at misreading 0.25) passed first.

## What we saw only after the run (post-hoc, not scored)

At misreading 0.25 the four-voter jump sits 1/12 (0.0833) below flipping 0.5; for three voters that gap is 0.0625 and for five voters 0.03125. The gaps do not follow the number of voters in any simple way. The size of the first four-voter jump (score multiplied by 3.896) is the same at both misreading levels, and we do not know why.

## What it means

The "steps between neighbours" guess is dead, and four voters sit outside the three- and five-voter pattern. We have no formula for four voters yet.

*Reproduce:* `python org_frontier/studies/maj4_boundary_scan/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
