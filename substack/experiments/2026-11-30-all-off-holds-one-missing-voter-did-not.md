# The all-off jump holds near the switches; one missing voter did not jump where we said

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/other_states_near_switch/`.*

Last time, in a voting rule with a "3" voter and three "1" voters needing 4 votes, two situations stopped jumping early at a predicted switch in the misreading level. The everyone-off situation already had its own formula, with a smaller jump of four thirds, later than the usual off-side table place. This study tests that everyone-off formula at two new misreading levels, one near each of those switches, and also tests a new starting state: everyone on except one light voter. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

The everyone-off formula held at both new misreading levels. The new starting state did not jump in the window we had locked, and those two predictions failed.

- At misreading 0.17, everyone-off jumps at 0.4855500 to 0.4855510, later than the usual off-side place 0.4782528. Jump 1.33329.
- At misreading 0.206, everyone-off jumps at 0.4847400 to 0.4847410, later than 0.4777738. Jump 1.33330.
- At misreading 0.17, "everyone on except one light voter" does not jump in 0.47395 to 0.47595. The cheapest cut stays the same, and the score is slightly below zero at both ends of the window.
- At misreading 0.18, that same situation again has no jump in 0.47350 to 0.47550, with a slightly negative score throughout.

Before the everyone-off jump, the cheapest cut silences the three light voters together. After it, the full split is cheapest.

## What we predicted, and what happened

- **The 0.17 everyone-off place, with a jump of four thirds: held.**
- **The 0.206 everyone-off place, with a jump of four thirds: held.**
- **The 0.17 "one light voter off" place, with a jump of four: failed.** There was no jump in the locked window.
- **The 0.18 "one light voter off" place, with a jump of four: failed.** There was no jump in the locked window.
- **Cheapest cuts as predicted in all four cases: failed.** The two everyone-off cases matched; the other two did not.

Two of five predictions held.

## What it means

The everyone-off formula does not change at the switches that matter for the two earlier states. A starting state with one light voter already off is a different situation: in the window we tested, the cheap cut is not silencing one remaining light voter, the score is slightly below zero, and we did not look outside that window. Next: the other starting states of this rule, and whether the five-voter rules have the same kind of everyone-off jump.

*Reproduce:* `python org_frontier/studies/other_states_near_switch/derivation.py`, then `run.py --quick`, then `run.py --write`.
