# Five voters have the same kind of jump, further along the noise line

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/maj5_boundary_scan/`.*

*Update 2026-11-28, evening: the "voters minus one" divisor suggested below was tested ahead of time and refuted for five voters; see [the five-voter formula fails](2026-11-28-the-five-voter-formula-fails.md).*

The three-voter majority rule has a sudden jump in its score as the flipping noise rises. We asked whether the five-voter majority has one too, and where. Each score for five voters takes about two minutes to compute exactly, so we looked at one misreading level (0.25) and wrote seven predictions first. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- Yes: one clean upward jump, between flipping 0.465 and 0.470 on our grid. The score goes from 0.003276 to 0.015210, a factor of 4.6.
- Narrowed down, the jump sits between 0.4687494 and 0.4687502, a window less than a millionth wide.
- The three-voter majority's jump at the same misreading level is at 0.4375, so the five-voter jump is further along (by 0.03125).
- On each side of the jump the score drifts down: from 0.004330 at flipping 0.400 to 0.003276 at 0.465, and from 0.015210 at 0.470 to 0.002111 at 0.495.

## What we predicted, and what happened

All seven predictions held: a jump exists; there is exactly one in 0.400 to 0.480; it goes up; it is not at the three-voter spot; it is above the three-voter spot (a low-confidence guess, as we said in advance); the score at 0.495 is below the score at 0.400; and every score on the grid is above a millionth. A check that the three-voter scores match the stored ones passed first.

## What we saw only after the run (post-hoc, not scored)

The jump position fits one simple pattern for both group sizes: flipping = 0.5 − misreading × (1 − 2 × misreading) / (number of voters − 1). That gives 0.4375 for three voters and 0.46875 for five, and 0.46875 is inside the window we found. We saw this after looking at the window, so it is a candidate from two data points, not a result. It is not the formula for the rules where one voter counts double, which has a different divisor.

## What it means

The jump is not special to three voters: five-voter majority has its own, at a larger flipping rate, and a divisor of "voters minus one" would fit both. Testing that pattern at other misreading levels, and at four or seven voters, is next.

*Reproduce:* `python org_frontier/studies/maj5_boundary_scan/run.py --quick`, then `run.py --write` (about 25 minutes) and `posthoc.py --write`.
