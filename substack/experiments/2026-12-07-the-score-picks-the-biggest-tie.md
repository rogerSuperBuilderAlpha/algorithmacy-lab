# When several answers tie, the score reports the biggest one

*Many of today's experiments started from a perfectly even group: a coordinator and three or five
people, everyone equally likely to be misheard. We checked how the software scores those groups.
In every one, many different ways of cutting the group are tied, and the software reports the
largest tied number: three or five times the smallest.*

## The question

Our score measures how much a group holds together. To get it, the software tries every way of
cutting the group into pieces. It compares the cuts on a size-adjusted scale and reports the
cheapest one. An earlier experiment today found that, for a "yes if anyone says yes" group of
three, two very different cuts come out equal on that scale. We wanted to know how often this
happens in the even groups we have been using as starting points.

We predicted that:

- every even group would have several tied cuts;
- the software would report the largest tied number;
- that number would be exactly the group size (3 or 5) times the smallest;
- the software's own list of ties would miss most of them.

## What we found

**All four predictions held.**

We tried six even groups: "anyone says yes" and "everyone says yes", with three people at two
noise levels and with five people at one. With three people, 7 of the 150 possible cuts tie. With
five people, 31 of the 7,896 cuts tie.

The tied cuts differ only in how many people they split off. Splitting off one person scores, for
example, 0.62. Splitting off two scores 1.24. Splitting everyone apart scores 1.85, exactly three
times as much. On the size-adjusted scale all of these are equal, so the software takes the
biggest. With five people, the reported 1.11 is exactly five times the one-person value of 0.22.

The software's own list of ties showed just one entry every time. It only counts cuts that match
on both the adjusted and the unadjusted number, and here no two do.

We first thought tiny rounding errors might be choosing the winner. They are not. The software
treats numbers that differ by less than 0.0000000000001 as equal, so it sees a true tie and breaks
it by taking the biggest number.

One mistake on our side: our first attempt failed its own check. It mixed up cuts that look alike
when printed. We fixed how cuts are matched and ran it again.

## Why it matters

When an even group is made slightly uneven, the tie breaks, and the reported score can drop to a
third or a fifth with no real change in the group. Several of today's comparisons started from
these even groups. Their results stand as computed, but part of each "drop" comes from how the
software breaks ties, not from anything in the group.

## Limits

Six small groups, one state each, all with equal weights. We did not check majority-vote groups.
Another study in the project had already described this tie rule for simpler groups; this one
checks it on the noisy groups we used today.

*Study: [`org_frontier/studies/symmetric_hub_near_ties/`](../../org_frontier/studies/symmetric_hub_near_ties/). Numbers come from `results/run_output.txt` and `results/posthoc_output.txt` there.*
