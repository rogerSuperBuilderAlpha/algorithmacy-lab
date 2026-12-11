# Shared mistakes can raise the score

*All day, linking people's mistakes has lowered our "holding together" score, sometimes to zero.
Here we linked the mistakes of the two less important members of a group where one person's vote
counts double. The score went up.*

## The question

A coordinator listens to three people and sometimes mishears them. The third person's vote counts
double. The rule is "act if the third person says yes, or if both others do". A second rule, "the
third person and at least one other", turned out to behave the same way.

We made the two lighter members' mistakes linked: some share of the time, they are misheard
together. Earlier today, linking mistakes made a symmetric group's score drop sharply, because the
software stopped breaking a tie one way. Here there was a smaller tie, between the two lighter
members.

We predicted that:

- the score would not jump;
- the tie between the two lighter members would last;
- linking mistakes would lower the score;
- the two rules would score the same.

## What we found

**The first and last predictions held. The middle two failed.**

There was no jump. Linking mistakes 0.1% of the time barely moved the score.

The tie did not last. Once the mistakes were linked a quarter of the time, the cheapest cut was
different: both lighter members split off together from the coordinator and the heavy member.

The score went up, not down. At 20% noise, after a tiny dip, it climbed from 0.024 to 0.041 as the link grew
to full. At 10% noise it dipped slightly at first, then rose from 0.018 to 0.022.

## Why it matters

"Shared mistakes weaken a group" is not a general rule. It held for groups where everyone counts the
same. In a group with one heavy vote, linking the two light members' mistakes made the group hang
together more. We do not yet know why.

## Limits

One small group, two noise levels, six amounts of linking, one state each.

*Study: [`org_frontier/studies/light_pair_errors/`](../../org_frontier/studies/light_pair_errors/). Numbers come from `results/run_output.txt` there.*
