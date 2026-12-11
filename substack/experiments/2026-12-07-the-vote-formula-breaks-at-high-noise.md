# The vote formula breaks at high noise

*Last time a formula for the score of a quiet vote passed nine fresh tests. Those tests only used
fairly clear hearing. This time we turned the mishearing up almost to coin-flip level. The formula
held in 15 of 16 cases, and failed in one, in the same way an earlier formula failed.*

## The question

Picture a coordinator who acts when at least k of n people say yes, and who mishears each answer
some fraction of the time. We have a formula for the score of the quiet moment, when nobody is
saying yes. Every earlier check used mishearing of 30% or less. We asked: does the formula still
hold at 35%, 40%, 45% and 49%? We guessed it would, for every vote we tried.

## What we found

**All three predictions failed, because of one case.**

- For "two of three", "three of four" and "three of five", the formula held at every noise level,
  to nine decimal places. The scores shrink towards zero as the hearing gets worse.
- For "two of four" it held up to 45% and then broke at 49%. The score there is −0.022, below
  zero, where the formula says +0.001.
- The cause is the same one we found for "anyone says yes" votes: at that much noise, the most
  telling next step for the coordinator switches from staying quiet to acting, and the score jumps
  below zero.

We had guessed that if any vote broke, it would be "two of four". That part was right.

## Why it matters

The formula is a good description of these votes until the noise gets very high, and then it stops.
Anyone using it needs to know where that edge is. For "anyone says yes" votes we have a formula for
the edge. For "two of four" we only know it lies between 45% and 49%.

## Limits

Four kinds of vote, four noise levels, the quiet moment only. We have not found the exact breaking
point, or why only "two of four" breaks in this range.

*Study: [`org_frontier/studies/ratio_law_high_noise/`](../../org_frontier/studies/ratio_law_high_noise/). Numbers come from `results/run_output.txt` there.*
