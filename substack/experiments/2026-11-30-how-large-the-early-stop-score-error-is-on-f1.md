# How large the early-stop score error is on F1

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/f1_early_stop_error/`.*

An earlier census of all 32 starting states of F1, a nearby four-voter rule, found that in 28 of them, PyPhi's walk stops at the first slightly negative cut and never reaches a later, cheaper one, so the reported score is not the true cheapest cut. A companion study then measured how large that gap is on the four-voter rule (3,1,1,1), at a new misreading rate and a new noise rate. This study asks how large the same gap is on F1, at that same new point. The error is the reported score minus the true cheapest score from a full walk of all 1,061 cuts. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All five predictions held. At misreading 0.25 and noise 0.470, the same 28 of 32 states of F1 stop at a slightly negative cut, and in every one of them the reported score is higher than the true cheapest cut. The four exceptions — all-on, all-off, only the background node off, and only the background node on — have error zero: the reported score equals the true cheapest cut, and the walk goes through the whole list of 1,061 cuts.

The errors among those 28 states are small but not all the same. The smallest gap is 0.001097532271, a tie between states 00001 and 00010. The largest is 0.002973385126, in state 01011, and that largest gap is more than twice the smallest (about 2.71 times as large). The two states with one light voter off share one error, 0.001460819287, and in each of them the unique cheapest cut is a later cut the walk never reaches.

- In 11110, the walk stops at cut 23 with normalized score −0.000436633432. The unique cheapest cut is position 151, at −0.001897452718. The error is 0.001460819287.
- In 11101, the walk stops at cut 23 with the same score. The unique cheapest cut is position 302, at −0.001897452718. The error is the same.
- In 01011, the error is 0.002973385126, the largest in the census.
- In 00001 and 00010, the error is 0.001097532271, the smallest among the 28 states with a gap.

## What we predicted, and what happened

- **In every state that stops at a slightly negative cut, the error is strictly positive, and in the four named exceptions the error is zero: held.** This happened in 28 of 32 states, with error zero in all-on, all-off, only the background node off, and only the background node on.
- **The two one-light-off states share one error: held.** The shared error is 0.001460819287.
- **In both one-light-off states, the walk stops at a slightly negative cut, and a later cut is cheaper: held.** Both stop at cut 23, with score −0.002619800591.
- **In both one-light-off states, the cheapest cut is unique: held.** Those cuts sit at positions 151 and 302.
- **The largest error is more than twice the smallest strictly positive error: held.** The ratio is about 2.71.

Five of five predictions held.

## What it means

At this new misreading rate and this new noise rate, F1 shows the same 28-of-32 early-stop pattern as before, and the size of the score error is now measured. The gap is never huge in these 32 states — the largest is a little under 0.003 — but it is real, it is always an over-estimate of the true cheapest cut, and it is more than twice as large in some states as in others. The two missing-voter states share one mid-sized error. The ranking of which state has the largest error is not the same as on (3,1,1,1): here the largest is 01011, and the smallest gap is a tie between 00001 and 00010. That same ranking already appeared in the earlier F1 census at a different point, so it is a fact about this rule, not a one-off. Next: the same error census on other nearby rules.

*Reproduce:* `python org_frontier/studies/f1_early_stop_error/derivation.py`, then `run.py --quick`, then `run.py --write`.
