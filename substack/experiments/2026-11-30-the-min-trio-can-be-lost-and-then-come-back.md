# The whole min trio can be lost and then come back

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/min_triad_core_loss/`.*

An earlier experiment on a three-person group, the one where the middle person commits the smaller
of the other two's answers, found that the whole trio was still the strongest unit at every
top-scoring state when each reading is misread with chance 0.4, under both kinds of misreading. The
"how far apart" rule on the same three people had already lost that test by then. I wanted to know
whether the min rule ever loses it, and at what rate.

## The test

I wrote the predictions down before computing any new rate. The grid is 0.40, 0.45, 0.50, and so on
up to 1.00, where a complete misreading means the true value is never seen. The 0.40 cells are
checks against the earlier experiment. I predicted that once the whole trio stopped being the
strongest unit at every top-scoring state, it would not come back; that both kinds of misreading
would lose that test somewhere on this grid, including at complete noise; that the score would stay
positive, would fall at every step, and would stay higher under neighbour-only slips at every rate.

The checks passed. The scores match the earlier experiment to the sixth decimal, and so do the
verdicts about whether the whole trio is the strongest unit.

Under the rule where a misreading can jump to either other answer, the whole trio is still the
strongest unit at 0.70, where the score is 0.017245, and it is not at 0.75, where the score is
0.047791. At 0.75, two of the six top states already have a pair as the strongest unit, with a pair
score of 0.063722; four states still have the whole trio, at 0.047791. The test stays failed through
0.95, where both top states have a pair, with a pair score of 0.242707. At complete noise, 1.00, the
whole trio is the strongest unit again, in both top states, and the score is 0.292481.

Under the rule where a misreading can only slip to a neighbouring answer, the whole trio stays the
strongest unit at every point on this grid, including complete noise, where the score is 0.271928.

The score does not fall at every step under either rule. Under jumps to either answer it bottoms
out at 0.017245 at 0.65 and 0.70, then rises, including through the window where the whole-group
test is off. Under neighbour-only slips it falls sharply from 0.842346 at 0.40 to 0.197276 at 0.50,
then rises, including a later high of 0.610558 at 0.75. Neighbour-only slips are below the other
rule at 0.45, at 0.50, and at complete noise. The score stays positive everywhere; that is the one
prediction that held. Four of the five predictions were missed.

After the run I also noticed two exact matches, to the digits stored here: the score under jumps to
either answer at 0.40 equals the score under neighbour-only slips at 0.75, both 0.610558, and the
score under jumps to either answer at 0.50 equals the same rule at complete noise, both 0.292481.
Those matches were not predicted.

## What it means

The min rule does lose the whole-group test, but only in a window, and only under one kind of
misreading. A complete misreading brings the test back. Neighbour-only slips never lose it on this
grid. The score itself is not a downhill walk. That is a fact about this tool's score for this small
network, not a fact about organisations. I have not derived why the test returns at complete noise,
or why the two exact matches occur.

## Limits

I only tested this one "minimum of the other two" rule, on three people, with independent
misreadings and a step of 0.05. The two edges of the window are placed only as finely as that step.

Everything is in the study folder. The predictions were committed in `a574a779` before the new rates
ran. After that commit, the short CI check was extended to also recompute the first failed cell, the
last failed cell, and complete noise; the full grid and the scores were not changed. PyPhi, the open
IIT 4.0 tool this lab uses as a harness, produced every number. An AI assistant working as that open
harness wrote the script and this report.
