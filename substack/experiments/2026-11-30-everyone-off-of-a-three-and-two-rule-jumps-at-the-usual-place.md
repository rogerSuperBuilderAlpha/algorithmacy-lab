# Everyone-off of a three-and-two rule jumps at the usual place

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/alloff_tt_and_other_states/`.*

When everyone is on in the five-voter rule weighted 3, 2, 1, 1 and 1, the jump comes later than usual, from a joint cut of the three light voters. Everyone-off of two other later-jumping rules, by contrast, jumped at the usual place. This study tests everyone-off of the 3-2-1-1-1 rule, and also tests one light voter off of those other two rules. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

A table-only comparison said everyone-off of 3-2-1-1-1 should jump at the usual place, with a jump of five, because the joint-cut places sit earlier. For one light voter off, a party-pattern ratio predicted a jump of four or five. A similar one-light-off prediction already failed on a different four-voter rule, so confidence was low.

## What we found

Everyone-off of the 3-2-1-1-1 rule did jump at the usual place, with a jump of five. The two one-light-off states did not jump where we predicted. Their cheapest cuts stayed slightly negative.

- At misreading 0.15, everyone-off of (3, 2, 1, 1, 1) jumps at 0.4935290 to 0.4935300, against the everyone-on place 0.4751287 and the three-light joint-cut place 0.4870625. Jump 4.99970. Before the jump, the cheapest cut silences one light voter; after it, the full split is cheapest.
- At misreading 0.30, that same everyone-off jump is at 0.4872120 to 0.4872129, against 0.4722420 and 0.4833894. Jump 4.99987. Same cheapest cuts.
- At misreading 0.20, one light off of (2, 2, 1, 1) has no jump in the predicted window. The cheapest cut silences both light voters together, with slightly negative scores (−0.002869983 and −0.002825685).
- At misreading 0.20, one light off of (2, 2, 2, 1, 1) does change cheapest cut later than the predicted place, at 0.4976354 to 0.4976364, but the scores stay below zero and the new cut is not the full split.

## What we predicted, and what happened

- **Everyone-off of (3, 2, 1, 1, 1) at misreading 0.15, jump of five at the usual place: held.**
- **The same at misreading 0.30: held.**
- **One light off of (2, 2, 1, 1) at misreading 0.20, jump of four at the party-pattern place: failed.** There was no jump in the window.
- **One light off of (2, 2, 2, 1, 1) at misreading 0.20, jump of five at the party-pattern place: failed.** A later cut change sits past the predicted place, and the scores stay below zero.
- **Cheapest cuts as predicted in all four cases: failed**, because the two one-light-off cases did not follow the predicted cuts.

Two of five predictions held.

## What it means

Everyone-off of this later-jumping all-on rule follows the usual everyone-off place, as the other two later-jumping rules did. One light voter off does not follow the simple party-pattern jump; the cheapest cut stays slightly negative, as it did for a missing light voter on a different four-voter rule. Next: a closer look at those slightly negative one-light-off cuts.

*Reproduce:* `python org_frontier/studies/alloff_tt_and_other_states/derivation.py`, then `run.py --quick`, then `run.py --write`.
