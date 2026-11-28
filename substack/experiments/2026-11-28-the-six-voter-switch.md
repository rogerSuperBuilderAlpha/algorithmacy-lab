# The six-voter switch, to the seventh decimal, and the steps are levelling off

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/or6_bisect/`.*

In a group where one "yes" from any voter is enough, there is a level of voter misreading at which the all-quiet state stops being the strongest. For two to five voters we had it to six decimals. For six voters we only knew it was between 0.2679 and 0.2680. We wrote seven predictions first, then narrowed it. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- With six voters the switch is between 0.267996484 and 0.267996680 (about 0.2679966).
- It is one clean collapse: the all-quiet score is 0.5076 just before and −0.1847 just after, and none of the 21 points we probed fell in between.
- Measured as 1 divided by the misreading level, each added voter makes a smaller step: 0.3488 (2 to 3 voters), 0.3235 (3 to 4), 0.3119 (4 to 5), 0.3026 (5 to 6).

## What we predicted, and what happened

All seven predictions held: the switch is in the upper half of its 0.0001 cell (it sits 97% of the way up); one clean collapse; the same collapse size as at the grid points; the last step between 0.3025 and 0.3040; the ratio of steps still rising but below 1; the rise smaller than last time; and a final bracket narrower than a millionth.

Of seven predictions, seven held and none were refuted. Three of them (the last-step range, the ratio, and the smaller rise) were already pinned down by what we knew about the grid before we started, so they were close to certain; the real tests were where in the cell the switch sits and that the collapse stays clean.

## What we saw only after the run (post-hoc, not scored)

Each step is a different fraction of the one before: 0.928, then 0.964, then 0.970. The ratio keeps rising but its rise is shrinking (0.036, then 0.006), so the steps are levelling off rather than shrinking by a fixed factor. We have not fitted a law.

## What it means

Six voters behave like two to five: one sharp switch, a little lower each time, with the gaps getting smaller. We still do not know why the switch sits where it does, or what happens for seven or more voters. We have not tested that.

*Reproduce:* `python org_frontier/studies/or6_bisect/run.py --quick`, then `run.py --write`.
