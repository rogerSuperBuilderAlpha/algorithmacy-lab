# How large the early-stop score error is

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/early_stop_error/`.*

An earlier census of all 32 starting states of the four-voter rule (3,1,1,1) found that in 28 of them, PyPhi's walk stops at the first slightly negative cut and never reaches a later, cheaper one, so the reported score is not the true cheapest cut. This study asks how large that gap is, at a new misreading rate and a new noise rate. The error is the reported score minus the true cheapest score from a full walk of all 1,061 cuts. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All five predictions held. At misreading 0.25 and noise 0.470, the same 28 of 32 states stop at a slightly negative cut, and in every one of them the reported score is higher than the true cheapest cut. The four exceptions — all-on, all-off, only the background node off, and only the background node on — have error zero: the reported score equals the true cheapest cut, and the walk goes through the whole list of 1,061 cuts.

The errors among those 28 states are small but not all the same. The smallest gap is 0.000677854519, in state 00111. The largest is 0.002301366783, a tie between 01000 and 11000, and that largest gap is more than twice the smallest (about 3.40 times as large). The three states with one light voter off share one error, 0.001266383389, and in each of them the unique cheapest cut is the isolate of the missing voter, which the walk never reaches.

- In 11110, the walk stops at cut 24 with normalized score −0.000051198068. The unique cheapest cut is position 152, at −0.001317581457. The error is 0.001266383389.
- In 11101, the walk stops at cut 24 with the same score. The unique cheapest cut is position 301, at −0.001317581457. The error is the same.
- In 11011, the walk stops at cut 26 with the same score. The unique cheapest cut is position 45, at −0.001317581457. The error is the same.
- In 01000 and 11000, the error is 0.002301366783, the largest in the census.
- In 00111, the error is 0.000677854519, the smallest among the 28 states with a gap.

## What we predicted, and what happened

- **In every state that stops at a slightly negative cut, the error is strictly positive, and in the four named exceptions the error is zero: held.** This happened in 28 of 32 states, with error zero in all-on, all-off, only the background node off, and only the background node on.
- **The three one-light-off states share one error: held.** The shared error is 0.001266383389.
- **States 01000 and 11000 are tied for the strictly largest error: held.** That error is 0.002301366783.
- **In all three one-light-off states, the unique cheapest cut is the isolate of the missing voter: held.** Those isolates sit at positions 152, 301, and 45.
- **The largest error is more than twice the smallest strictly positive error: held.** The ratio is about 3.40.

Five of five predictions held.

## What it means

At this new misreading rate and this new noise rate, the early-stop pattern is the same as before, and the size of the score error is now measured. The gap is never huge in these 32 states — the largest is a little over 0.002 — but it is real, it is always an over-estimate of the true cheapest cut, and it is more than three times as large in some states as in others. The three missing-voter states share one mid-sized error, equal to the gap between the early stop and the isolate of the missing voter. Next: the same error census on nearby rules.

*Reproduce:* `python org_frontier/studies/early_stop_error/derivation.py`, then `run.py --quick`, then `run.py --write`.
