# Our five-voter formula failed its first real test

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/maj5_formula_test/`.*

Last time we noticed that one simple formula placed the score jump for both three voters and five voters (at misreading 0.25), where the jump is the flipping-noise level at which the score suddenly rises. The formula was fitted to two cases, so we tested it the honest way: write down predictions at two new misreading levels (0.15 and 0.30) first, then compute. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- At misreading 0.30 the formula said 0.47. The jump is at 0.4662500 to 0.4662512, nearly 0.004 lower.
- At misreading 0.15 the formula said 0.47375. In the narrow window we had written down in advance, the score only drifts down (0.002027 to 0.001910): no jump at all.
- A check on a case we already measured (five voters at misreading 0.25) passed first.

## What we predicted, and what happened

- **A jump in the window at misreading 0.15: refuted.**
- **A jump in the window at misreading 0.30: held** (the score multiplies by 3.67 across the window), **but at the wrong spot.**
- **The jump is where the formula says at 0.15 and at 0.30: refuted both times.**
- **The jump is big (more than double) at both levels: refuted** (only at 0.30).

One of five predictions held. The formula is wrong for five voters.

## What we saw only after the run (post-hoc, not scored)

We scanned five voters at misreading 0.15 over flipping 0.400 to 0.495 in steps of 0.005. The score drifts down from 0.0027688 to 0.0018761 at 0.480, jumps to 0.0074518 at 0.485 (almost four times higher), and falls again. The jump is at 0.4818267 to 0.4818275, which is about 0.008 above our prediction and outside the window we had set. So our method was fine; the formula just put the window in the wrong place. A first version of that scan looked only below 0.480, found nothing, and we fixed the range and reran it.

If the formula were right, the distance from 0.5 would scale with a fixed number at every misreading level. That number comes out as 5.78, 4.00 and 3.56 at misreading 0.15, 0.25 and 0.30, so it is not constant. We have no replacement formula.

## What it means

The simple formula that works for three voters and for two double-weight rules does not extend to five equal voters. Two data points were not enough to hold it up, and the test said so.

*Reproduce:* `python org_frontier/studies/maj5_formula_test/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
