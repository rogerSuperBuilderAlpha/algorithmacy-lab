# Where "two of n" votes tip over

*Last time we found that the formula for a "two of four" vote breaks somewhere between 45% and 49%
mishearing. This time we found the exact breaking point, and checked two bigger votes. All four
predictions held.*

## The question

Picture a coordinator who acts when at least two of n people say yes, and who mishears each answer
some fraction of the time. At low noise, the score of the quiet moment follows a known formula. At
some noise level, the coordinator's most telling next step switches from staying quiet to acting,
and the score drops below zero. We asked where that happens for groups of four, five and six, and
predicted that bigger groups would tip over sooner.

## What we found

**All four predictions held.**

- "Two of four" tips over at 45.18% mishearing. "Two of five" tips at 41.68%, and "two of six" at
  38.78%. Bigger groups tip sooner, as predicted.
- Each vote tips once and stays tipped. Just before the tipping point the old formula is still exact.
  Just after, the score falls from about +0.006 to between −0.10 and −0.19, with the biggest
  drop in the biggest group.
- At the tipping point the weakest link also changes, from one voter to the coordinator itself.

## Why it matters

This is the same sharp tipping we found for "anyone says yes" votes, which tip at lower noise: 32%,
29% and 27% for groups of four, five and six. Requiring two yeses instead of one pushes the tipping
point up, but does not remove it. Anyone using the formula for these votes now knows where it stops
working.

## Limits

Only "two of n" votes, groups of four to six, and only the quiet moment. We located the tipping
points by computer search. We do not yet have a formula for them.

*Study: [`org_frontier/studies/two_of_n_flip/`](../../org_frontier/studies/two_of_n_flip/). Numbers come from `results/run_output.txt` there.*
