# Shared mistakes wear a group down gradually, until they push the score below zero

*We found earlier that with five voters, two readings that always go wrong together are enough to break a majority vote. This time we let the readings go wrong together only some of the time, to see whether the break is sudden or gradual.*

## The question

Picture a coordinator who goes with whatever at least three of five people say, and sometimes
mishears them. In our last experiment, the first two (or three) people were always misheard
together. Now they are misheard together only part of the time: a quarter, half, or three quarters
of the time. The rest of the time each one is misheard on their own.

We predicted a gradual decline and a score that stays above zero until the mistakes are always
shared.

## What we found

**With two people sharing mistakes, the decline is gradual.** At the higher noise level the score
goes 0.0043, 0.0032, 0.0021, 0.0010 and then 0, falling by about the same amount at each step.
There is no sudden break.

**With three people sharing mistakes, our predictions failed.** The score falls faster, and by the
time the three are misheard together half the time it is below zero (−0.001 and −0.012 at the two
noise levels). From there it keeps falling, reaching −0.067 when the mistakes are always shared. We
had predicted that below-zero values would appear only with fully shared mistakes. They do not.

## Why it matters

Shared faults in how a coordinator reads a group do not need to be total to matter. With three of
five readings tied together half the time, the group already scores no better than a set of
unconnected parts on our measure. The below-zero values are still unexplained, and we report them
as they came out.

## Limits

Small computer models of a five-person majority with two noise levels. We measured only the score
for the whole group, not which part of it holds together.

*Study: [`org_frontier/studies/shared_block_partial/`](../../org_frontier/studies/shared_block_partial/). Every number above comes from `results/run_output.txt` there.*
