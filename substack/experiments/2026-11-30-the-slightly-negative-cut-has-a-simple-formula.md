# The slightly negative cut has a simple formula

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/cause_ratio_pos24/`.*

An earlier study found that when everyone but the last light voter is on, PyPhi's walk stops at the 24th cut with a slightly negative score, because looking backward the uncut-to-cut probability ratio is slightly below 1, and that a later cut isolating the missing voter is cheaper. This study writes a formula for that ratio, and checks whether that later cut is the cheapest among every cut in the list, not only cheaper than the 24th. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

The formula, read off already-measured ratios, is 4ε(1 − ε), where ε is the flip-noise rate. It does not depend on the misreading rate. For ε below one half it is below 1, which is why the backward-looking score is slightly negative. A full walk of the 1,061-cut list at four already-measured points had already found a unique cheapest cut at position 152; this study tests both claims at four new points.

## What we found

The formula held at all four new points, to machine precision. In each case the walk still stops at the 24th cut with a slightly negative score, and among all 1,061 cuts the unique cheapest is the later isolate-off cut at position 152.

- At misreading 0.15 and noise 0.470, the ratio is 0.9964, matching 4ε(1 − ε). The score is −0.000352479. The unique cheapest cut is position 152, at −0.001511842.
- At misreading 0.15 and noise 0.490, the ratio is 0.9996. The score is −0.000036322. The unique cheapest cut is again position 152, at −0.000458536.
- At misreading 0.25 and noise 0.460, the ratio is 0.9936. The score is −0.000566133. The unique cheapest cut is position 152, at −0.001838042.
- At misreading 0.25 and noise 0.485, the ratio is 0.9991. The score is −0.000072609. The unique cheapest cut is position 152, at −0.000614060.

## What we predicted, and what happened

- **The ratio equals 4ε(1 − ε) at misreading 0.15 and noise 0.470, and the walk stops at cut 24 with a slightly negative score: held.**
- **The same at misreading 0.15 and noise 0.490: held.**
- **The same at misreading 0.25 and noise 0.460: held.**
- **The same at misreading 0.25 and noise 0.485: held.**
- **In all four cases, the unique cheapest cut among the 1,061 is the isolate-off cut at position 152: held.**

Five of five predictions held.

## What it means

The slightly negative score of the 24th cut is now a closed function of the flip-noise rate, and the later isolate-off cut is the true cheapest cut, not only cheaper than the one the walk reports. Next: a derivation of 4ε(1 − ε) from the table, term by term.

*Reproduce:* `python org_frontier/studies/cause_ratio_pos24/derivation.py`, then `run.py --quick`, then `run.py --write`.
