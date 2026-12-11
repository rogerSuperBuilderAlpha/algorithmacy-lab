# The vote formula mostly survives weighting

*We have a formula for the quiet-moment score of a vote where everyone counts equally. We guessed a
simple way to extend it to votes where some people count more, and tested it on ten cases. It worked
in eight and failed in two, so the guess is wrong as a general rule.*

## The question

Picture a coordinator who acts when the weighted yes votes reach a quota, and who mishears each
answer some fraction of the time. For equal votes, the score of the quiet moment is a short
expression about the single weakest voter, divided by the number of ways the group can fall short.
Our guess for weighted votes: do the same for each voter, and take the smallest.

## What we found

**Two of the three predictions failed.**

- The guess matched the exact score to nine decimal places in eight of ten cases, including every
  four-person vote we tried.
- It failed for one rule: a heavy voter worth two and two light voters worth one, with a quota of
  three. Here the heavy voter needs one of the light voters to get there. The true score is about
  1.6 times the guess.
- In that rule the weakest link is not one voter but a three-way split that separates both light
  voters. In the other eight cases it was a single light voter, as guessed.
- The score was always on the "cause" side, as for equal votes. That prediction held.

## Why it matters

The simple extension is a good rule of thumb, but not a law. Where two voters can each make or break
the outcome, a different weak link appears.

## Limits

Five weighted rules, two noise levels, the quiet moment only. Our explanation of the failure is a
reading of the output, not yet a test.

*Study: [`org_frontier/studies/naive_weighted_ratio_law/`](../../org_frontier/studies/naive_weighted_ratio_law/). Numbers come from `results/run_output.txt` there.*
