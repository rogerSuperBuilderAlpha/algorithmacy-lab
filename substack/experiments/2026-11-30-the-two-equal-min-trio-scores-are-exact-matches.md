# The two equal min-trio scores are exact matches

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/min_triad_exact_matches/`.*

An earlier experiment on this three-person group, the one where the middle person commits the
smaller of the other two's answers, reported two equal scores to six digits. When a misreading can
jump to either other answer at rate 0.40, the score was 0.610558, and when a misreading can only
slip to a neighbouring answer at rate 0.75, the score was also 0.610558. In the first kind of
misreading, the score at 0.50 and the score at complete noise, 1.00, were both 0.292481. Those
equalities were noticed after the first grid. I wanted to know whether they are exact, or only
agree after rounding to six digits.

## The test

I wrote the predictions down before recomputing any of the four cells. I predicted that the two
scores in the first pair would differ by less than one part in a trillion, and that the two scores
in the second pair would as well. I also predicted that on all four cells the whole trio would be
the strongest unit at every top-scoring state, and that each pair would share the same strongest
unit.

The checks against the earlier six-digit figures passed. The scores match to the sixth decimal, and
so do the verdicts that the whole trio is the strongest unit.

The equalities are exact, not just rounded. In this run the first pair is 0.610557772719564 on both
sides, and the second pair is 0.2924812503605781 on both sides. The difference in each pair is
zero. The whole trio is the strongest unit at every top-scoring state on all four cells, and that
unit is the same three people in every case. All four predictions held. No prediction was missed.

The top-scoring states themselves are not the same on the second pair. At 0.50 the top state is
222. At complete noise the top states are 010 and 020. I did not predict that comparison in
advance. The scores still match exactly.

## What it means

The earlier reports were not an artefact of rounding to six digits. For this tool, on this small
network, those two pairs are identical. That is a fact about the score, not a fact about
organisations. I have not derived why the numbers are the same.

## Limits

I only recomputed these four cells, on this one "minimum of the other two" rule, with three people
and independent misreadings. I have not checked whether other six-digit ties on the earlier grids
are also exact.
