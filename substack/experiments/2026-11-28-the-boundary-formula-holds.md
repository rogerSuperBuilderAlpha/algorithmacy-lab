# The boundary formula we fitted from three points held at every new place we tried

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/maj3_boundary_test/`.*

Earlier today a three-voter majority group showed a sudden jump in its score when voters' misreading level (η) and the random flipping level (ε) crossed a line. We located that line precisely at three places and fitted a simple formula to it: flipping = 0.5 − 0.5 × misreading + misreading². That formula had only one real check. This time we wrote down seven predictions first, then tested it at new places. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

The formula held every time, to about six decimals.

- Misreading 0.15: the jump is at flipping 0.4475, exactly as the formula says.
- Misreading 0.25: 0.4375 (the lowest point of the line).
- Misreading 0.30: 0.4400.
- At flipping 0.44 the score falls by a factor of three between misreading 0.300 and 0.305, as the formula says it must when the line is crossed a second time. At flipping 0.43, below the lowest point of the line, there is no jump anywhere from 0.10 to 0.40.

## What we predicted, and what happened

All seven predictions held: the location at each of three misreading levels, the formula being right to one part in ten thousand, one clean jump of between 2 and 4 times at each, the second crossing at flipping 0.44, and no jump at flipping 0.43.

Of seven predictions, seven held and none were refuted. One caveat: before the full run we ran the quick check once, which showed two points at misreading 0.25 on either side of the predicted line. No prediction was changed afterwards.

## What we saw only after the run (post-hoc, not scored)

We tried five more misreading levels (0.05, 0.10, 0.20, 0.35, 0.40). The line is where the formula says, to within 0.000006, every time. The line is also a mirror image: the same flipping level appears at misreading 0.10 and 0.40, at 0.15 and 0.35, and at 0.20 and 0.30. The formula can be written more simply as 1 − 2 × flipping = misreading × (1 − 2 × misreading); that is the same formula, not a new result.

## What it means

For the three-voter majority, the jump in score sits on a line with a simple formula, confirmed in advance at three new places and afterwards at five more. We still do not know why the line has this shape, and we have only tested one voting rule.

*Reproduce:* `python org_frontier/studies/maj3_boundary_test/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
