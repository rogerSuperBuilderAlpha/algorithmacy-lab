# The walk stopped at a slightly negative cut

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/why_11110_negative_mip/`.*

In an earlier test, with the source and the heavy voter on and one light voter off, there was no jump where we said there would be. The cut the program reported as cheapest stayed the same through the window, and its score was slightly below zero. This study asks why. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

The program walks a fixed list of cuts and stops at the first cut whose score is zero or negative. The cut it reported last time is the 25th cut in that list (position 24). Its backward-looking probability ratio is slightly below 1, so that side of the score is slightly negative, and the system score is the smaller of the two sides. A later cut, which isolates the off voter, is actually cheaper, but the walk never reaches it once it has stopped.

## What we found

All four new tests landed on that same cut, at the same place in the list, with a slightly negative score. In each case the later cut was cheaper than the one the program reported.

- At misreading 0.10 and noise 0.474, the walk stops at position 24. The score is −0.000276890. The backward-looking ratio is 0.997296.
- At misreading 0.10 and noise 0.476, it stops at position 24. The score is −0.000234186. The ratio is 0.997696.
- At misreading 0.30 and noise 0.474, it stops at position 24. The score is −0.000209754. The ratio is 0.997296.
- At misreading 0.30 and noise 0.476, it stops at position 24. The score is −0.000177404. The ratio is 0.997696.

## What we predicted, and what happened

- **At misreading 0.10 and noise 0.474, the walk stops at position 24 with a slightly negative score: held.**
- **At misreading 0.10 and noise 0.476, the same: held.**
- **At misreading 0.30 and noise 0.474, the same: held.**
- **At misreading 0.30 and noise 0.476, the same: held.**
- **The backward-looking ratio is below 1, and the later cut is cheaper, in all four: held.**

Five of five predictions held.

## What it means

The missing jump was not a failure of the numbers we already had for the predicted cuts. The program stopped earlier, at a slightly negative cut, and never compared the cuts we had been watching. A cheaper cut sits later in the same list. Next: other patterns with one light voter off, and a formula for when this early stop happens.

*Reproduce:* `python org_frontier/studies/why_11110_negative_mip/derivation.py`, then `run.py --quick`, then `run.py --write`.
