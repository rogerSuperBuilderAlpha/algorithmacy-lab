# Why the first-light-off walk stops at cut 26

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/why_11011_cut26/`.*

An earlier study found that when the first light voter is off and the other two are on, PyPhi's walk does not stop at the isolate of the missing voter. It stops earlier, at the 26th cut, with a slightly negative score, and the cheaper isolate is never reached. This study asks why the walk stops there, writes a formula for that cut's backward-looking ratio, and checks whether the later isolate is the cheapest cut in the whole list. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

A look at already-measured points had shown that the 24th and 25th cuts, which come first, are still positive in this starting state, so the walk continues, and that the 26th cut's backward-looking ratio equals 4ε(1 − ε), the same formula as the 24th cut in the other missing-voter states. This study tests both claims, and the true-cheapest claim, at four new points.

## What we found

All five predictions held. In every case the walk stops at the 26th cut with a slightly negative score whose backward-looking ratio equals 4ε(1 − ε) to machine precision, the two earlier cuts stay positive, and among all 1,061 cuts the unique cheapest is the later isolate of the missing voter, at position 45.

- At misreading 0.15 and noise 0.470, the ratio is 0.9964, matching 4ε(1 − ε). The score is −0.000352479. The 24th and 25th cuts score 0.011060569 and 0.052283587. The unique cheapest cut is position 45, at −0.001511842.
- At misreading 0.15 and noise 0.490, the ratio is 0.9996. The score is −0.000036322. The 24th and 25th cuts stay positive. The unique cheapest cut is again position 45, at −0.000458536.
- At misreading 0.25 and noise 0.460, the ratio is 0.9936. The score is −0.000566133. The unique cheapest cut is position 45, at −0.001838042.
- At misreading 0.25 and noise 0.485, the ratio is 0.9991. The score is −0.000072609. The unique cheapest cut is position 45, at −0.000614060.

## What we predicted, and what happened

- **In all four cases, the walk stops at cut 26: held.**
- **In all four cases, that cut's backward-looking ratio equals 4ε(1 − ε), and the score is below zero: held.**
- **In all four cases, cuts 24 and 25 stay positive, which is why the walk reaches 26: held.**
- **In all four cases, the later isolate at position 45 is cheaper than the reported cut: held.**
- **In all four cases, the unique cheapest cut among the 1,061 is that isolate: held.**

Five of five predictions held.

## What it means

The first-light-off walk stops at a different slightly negative cut than the other missing-voter states, but the reason is the same: the first non-positive cut in the list has a backward-looking ratio of 4ε(1 − ε), and a later, cheaper isolate of the missing voter is never reached. Next: the remaining sister state, with the heavy voter off.

*Reproduce:* `python org_frontier/studies/why_11011_cut26/derivation.py`, then `run.py --quick`, then `run.py --write`.
