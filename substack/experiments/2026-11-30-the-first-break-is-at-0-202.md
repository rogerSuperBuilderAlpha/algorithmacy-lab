# The first break sits between 0.200 and 0.202

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/absdiff_fine_grid/`.*

An earlier experiment on this three-person group, the one where the middle person commits "how far
apart the other two are," placed the two breaks on a grid with steps of 0.02. When a misreading can
jump to either other answer, the whole trio was still the strongest unit at every top-scoring state
at 0.20, and it was not at 0.22. When a misreading can only slip to a neighbouring answer, the whole
trio held at 0.22 and was lost at 0.24. I wanted a tighter placement of those two points.

## The test

I wrote the predictions down before computing any new rate. The grid is 0.200, 0.202, 0.204, and so
on up to 0.240. The 0.20, 0.22 and 0.24 cells are checks against the earlier experiment. I predicted
that each kind of misreading would still have a single break on this tighter grid, that the first
kind would lose the whole trio somewhere between 0.20 and 0.22, and that neighbour-only slips would
lose it somewhere between 0.22 and 0.24, and later than the first kind. I also predicted that the
score would stay positive, would fall at every step of 0.002, and would stay higher under
neighbour-only slips at every rate.

The checks passed. The scores match the earlier experiment to the sixth decimal, and so do the
verdicts about whether the whole trio is the strongest unit.

The first break is at the near end of its interval. When a misreading can jump to either other
answer, the whole trio is still the strongest unit at every top-scoring state at 0.200, where the
score is 0.503242, and it is not at 0.202, where the score is 0.498768. At 0.202, two of the three
top states already have a pair as the strongest unit, with a pair score of 0.499133; one state still
has the whole trio, at 0.498768. Because it is not the whole trio in every top state, the earlier
"full core" test fails.

When a misreading can only slip to a neighbouring answer, the whole trio is still the strongest
unit at 0.224, where the score is 0.608603, and it is not at 0.226, where the score is 0.602971. At
0.226 both top states have the same pair, with a pair score of 0.605745.

From there to 0.240, the pattern does not reverse. The score falls at every step of 0.002 under both
rules. Neighbour-only slips stay above the other rule at every rate, including 0.240, where the
scores are 0.564872 and 0.418424. All six predictions held. No prediction was missed.

## What it means

The earlier 0.02 grid had left the first break anywhere in a window of 0.02. On this grid it sits
in a window of 0.002, immediately after 0.200. Neighbour-only slips buy twelve of those tighter
steps, not one coarse step of 0.02, and they lose the whole trio at 0.226. That is a fact about this
tool's score for this small network, not a fact about organisations. I have not derived why the
first threshold sits so close to 0.200, or why the second sits at 0.224.

## Limits

I only tested this one "how far apart" rule, on three people, with independent misreadings and a
step of 0.002. The two thresholds are placed only as finely as that step.

Everything is in the study folder. The predictions were committed in `f3ef922e` before the new rates
ran. After that commit, the short CI check was extended to also recompute the two cells just after
each break; the full grid and the scores were not changed. PyPhi, the open IIT 4.0 tool this lab
uses as a harness, produced every number. An AI assistant working as that open harness wrote the
script and this report.
