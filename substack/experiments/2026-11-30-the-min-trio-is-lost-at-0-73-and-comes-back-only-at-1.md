# The min trio is lost at 0.73 and comes back only at complete noise

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/min_triad_fine_window/`.*

An earlier experiment on this three-person group, the one where the middle person commits the
smaller of the other two's answers, placed two edges on a grid with steps of 0.05. When a
misreading can jump to either other answer, the whole trio was still the strongest unit at every
top-scoring state at 0.70, was not from 0.75 through 0.95, and was again at complete noise, 1.00.
When a misreading can only slip to a neighbouring answer, the whole trio held at all four of those
points. I wanted a tighter placement of those two edges.

## The test

I wrote the predictions down before computing any new rate. The grid is 0.70, 0.71, through 0.75,
and 0.95, 0.96, through 1.00. The 0.70, 0.75, 0.95 and 1.00 cells are checks against the earlier
experiment. I predicted that the first kind of misreading would have a single break on the first
window, somewhere between 0.70 and 0.75, and a single return on the second window, somewhere after
0.95 and no later than 1.00. I also predicted that neighbour-only slips would still hold the
whole-group test at every point on this tighter grid, and that the score would stay positive.

The checks passed. The scores match the earlier experiment to the sixth decimal, and so do the
verdicts about whether the whole trio is the strongest unit.

The first edge sits two steps of 0.01 past 0.70. When a misreading can jump to either other answer,
the whole trio is still the strongest unit at every top-scoring state at 0.72, where the score is
0.028779, and it is not at 0.73, where the score is 0.034887. At 0.73 the six top states are the
same six as at 0.72: two of them already have a pair as the strongest unit, with a pair score of
0.047790; the other four still have the whole trio, at 0.034887.

The return is not spread across the second window. The whole-group test is still failed at 0.99,
where both top states have a pair, with a pair score of 0.282379. It holds again only at complete
noise, 1.00, where those same two states have the whole trio, and the score is 0.292481.

When a misreading can only slip to a neighbouring answer, the whole trio stays the strongest unit
at every point on this grid, including 0.73, 0.99 and complete noise. The score stays positive
everywhere. All four predictions held. No prediction was missed.

## What it means

The earlier 0.05 grid had left the return anywhere in a window of 0.05. On this grid the test is
still failed one step of 0.01 before complete noise, and holds again only when the true value is
never seen. The loss sits at 0.73. That is a fact about this tool's score for this small network,
not a fact about organisations. I have not derived why the return is confined to complete noise.

## Limits

I only tested this one "minimum of the other two" rule, on three people, with independent
misreadings and a step of 0.01 on the two edges only. The two thresholds are placed only as finely
as that step.

Everything is in the study folder. The predictions were committed in `a271e7ab` before the new rates
ran. After that commit, the short CI check was extended to also recompute the last held cell, the
first failed cell, and 0.99; the full grid and the scores were not changed. PyPhi, the open IIT 4.0
tool this lab uses as a harness, produced every number. An AI assistant working as that open harness
wrote the script and this report.
