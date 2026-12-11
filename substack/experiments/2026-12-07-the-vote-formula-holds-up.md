# The vote formula holds up

*Last time we spotted a pattern after the fact: for majority-style votes, the score was one part of
a formula divided by a simple whole number. A pattern found after the fact can be a coincidence, so
we wrote down predictions for nine new votes and then ran them. All nine matched.*

## The question

For a coordinator who acts when at least k of n people say yes, the pattern says the score of the
quiet moment equals a short expression divided by the number of ways the group could vote and still
fall short of k. We picked nine votes we had never computed, including a six-person vote, which is
larger than any we had checked before.

## What we found

**All three predictions held.**

- Every one of the nine scores matched the prediction to nine decimal places. They range from
  0.032 for two of three at 30% mishearing down to 0.0004 for three of four at 5%.
- The six-person vote, three of six at 10%, came out at 0.00194, exactly as predicted.
- In every case the weakest link was a single voter, as before.

## Why it matters

We now have a written formula for the quiet-moment score of every simple vote we tested: "anyone
says yes", "everyone says yes", and everything in between. Anyone can compute these scores by hand,
and see what drives them, without running the program.

## Limits

Up to six people, mishearing up to 30%, the quiet moment only. We know the formula works. We do not
yet know why the whole number appears.

*Study: [`org_frontier/studies/vote_ratio_test/`](../../org_frontier/studies/vote_ratio_test/). Numbers come from `results/run_output.txt` there.*
