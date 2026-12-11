# The score below zero has a formula too

*Past a certain level of mishearing, a vote's quiet-moment score drops below zero. We wrote down a
formula for how far below zero it goes, and tested it on five new cases. All three predictions held.*

## The question

Picture a coordinator who acts when at least k of n people say yes, and who mishears each answer
some fraction of the time. We already had a formula for the score before the tipping point, and
one for where the tipping point is. What was missing was the score after it. Our guess: it measures
how much less likely the coordinator is to act when it hears the real, quiet group than when it hears
random answers.

## What we found

**All three predictions held.**

- All five new scores matched the formula to nine decimal places. They run from −0.037 ("two of
  five" at 48% mishearing) to −0.128 ("two of six" at 42%).
- In each case the weakest link was the coordinator itself, cut off from what the group says.
- In each case the most telling next step was the coordinator acting, as expected past the tipping
  point.

## Why it matters

Together with the earlier results, there is now a written formula for the quiet-moment score of
every simple vote we tested, at every noise level we tried: one before the tipping point, one for where it
tips, and one after. The score goes below zero because acting is less likely when the group is
really quiet than when its answers are random.

## Limits

Five new cases, up to six people, the quiet moment only, and only votes where everyone counts
equally.

*Study: [`org_frontier/studies/negative_phi_formula/`](../../org_frontier/studies/negative_phi_formula/). Numbers come from `results/run_output.txt` there.*
