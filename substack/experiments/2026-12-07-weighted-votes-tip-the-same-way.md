# Weighted votes tip the same way

*Our formulas for when a vote tips over, and how far its score drops, were worked out for votes where
everyone counts equally. We tested them on votes where some people count double or triple. All
three predictions held.*

## The question

Picture a coordinator who acts when the yes votes add up to a quota, where some people's votes
count more than others, and who mishears each answer some fraction of the time. Our two formulas
only use two numbers: how likely the coordinator is to stay quiet when everyone is quiet, and how
likely it is to stay quiet when the answers are random. Nothing in them cares who counts for how
much. So we predicted they would work for weighted votes too.

## What we found

**All three predictions held.**

- Four weighted votes tip exactly where predicted, between 42.67% and 47.96% mishearing.
- Four others were predicted never to tip before 50%, and none did.
- After the tipping point, the three scores we computed matched the formula to nine decimal places,
  and the weakest link was the coordinator itself, as with equal votes.

## Why it matters

How the votes are weighted changes the numbers, but not the rule. The same two probabilities decide
whether a weighted vote tips, where, and how far it drops.

## Limits

Eight weighted votes of three or four people, the quiet moment only. We do not yet have a formula for
the score of weighted votes before the tipping point.

*Study: [`org_frontier/studies/weighted_switch_test/`](../../org_frontier/studies/weighted_switch_test/). Numbers come from `results/run_output.txt` there.*
