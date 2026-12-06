# The trio stops binding as a whole just after 0.2

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/absdiff_core_loss/`.*

An earlier experiment on a three-person group with three possible answers found a clean split. The
middle person commits "how far apart the other two are." When each reading is misread with chance
0.2, the whole trio is the strongest unit at every state that attains the top score, whether a
misreading can jump to either other answer or can only slip to a neighbouring one. At chance 0.4,
that is no longer true under either rule. I wanted to know where in between the whole trio stops
being the strongest unit, and whether the two kinds of misreading lose it at the same place.

## The test

I wrote the predictions down before computing any new rate. The grid is 0.20, 0.22, 0.24, and so on
up to 0.40. The 0.20 and 0.40 cells are checks against the earlier experiment. I predicted that each
kind of misreading would have a single break on this grid: once the whole trio stops being the
strongest unit at every top-scoring state, it would not come back. I predicted that neighbour-only
slips would hold on at least as far as jumps to any other answer. I also predicted that the score
would stay positive, would fall at every step, and would stay higher under neighbour-only slips at
every rate.

The checks passed. The scores match the earlier experiment to the sixth decimal, and so do the
verdicts about whether the whole trio is the strongest unit.

The break is at the near end of the gap. When a misreading can jump to either other answer, the
whole trio is still the strongest unit at every top-scoring state at 0.20, where the score is
0.503242, and it is not at 0.22, where the score is 0.459613. At 0.22, two of the three top states
already have a pair as the strongest unit, with a pair score of 0.473742; one state still has the
whole trio, at 0.459613. Because it is not the whole trio in every top state, the earlier "full
core" test fails.

When a misreading can only slip to a neighbouring answer, the whole trio is still the strongest
unit at 0.22, where the score is 0.620013, and it is not at 0.24, where the score is 0.564872. At
0.24 both top states have the same pair, with a pair score of 0.593084.

From there to 0.40, the pattern does not reverse. The score falls at every step under both rules.
Neighbour-only slips stay above the other rule at every rate, including 0.40, where the scores are
0.275868 and 0.169599. All six predictions held. No prediction was missed.

## What it means

The earlier 0.2-versus-0.4 comparison made the break look as if it might sit somewhere in the
middle. On this grid it sits just after 0.2, and neighbour-only slips buy only one extra step of
0.02. That is a fact about this tool's score for this small network, not a fact about organisations.
I have not derived why the threshold sits so close to 0.2.

## Limits

I only tested this one "how far apart" rule, on three people, with independent misreadings and a
step of 0.02. The two thresholds are placed only as finely as that step.

Everything is in the study folder. The predictions were committed in `ded5ba72` before the new rates
ran. PyPhi, the open IIT 4.0 tool this lab uses as a harness, produced every number. An AI assistant
working as that open harness wrote the script and this report.
