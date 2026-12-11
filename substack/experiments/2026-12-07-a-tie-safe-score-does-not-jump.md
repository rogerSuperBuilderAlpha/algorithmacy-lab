# A tie-safe score does not jump

*2026-12-07*

## The question

Earlier today we found that the score for a perfectly even group depends on how the software breaks
a tie. Several ways of cutting the group come out equal on the measure that picks the weakest cut.
The software then reports the biggest of their raw numbers. In a three-person "anyone says yes"
group that is three times the smallest. Make the group a tiny bit uneven and the tie goes away, so
the score drops to a third with no real change in the group.

We tried a simple fix. Among the tied cuts, report the smallest raw number instead of the biggest.

## What we predicted

- The drop is already there when the group is made uneven by one part in a million.
- With the fix, the score at the even point is within 0.1% of the score one part in a million away.
- Once the group is uneven, the fix gives the same score as the software.
- In a four-person even group, the fix gives a quarter of the software's score.

## What we found

**All four predictions held.**

At noise level 0.1, the software scores the even three-person group 1.85. One part in a million of
shared mistakes brings it to 0.62. The fixed score is 0.62 in both places; the two differ by about
one part in ten million.

At noise level 0.2 the picture is the same: the software goes from 1.04 to 0.35, and the fixed
score is 0.35 in both places.

In the eight uneven cases we tried, the fixed score and the software's score were the same. In the
four-person group the software reports 2.23 and the fixed score is 0.56, a quarter of it.

## Why it matters

The fix only changes the number at the exactly even point, and there it gives the value every
nearby group also gets. That makes comparisons between an even group and a slightly uneven one
fair. We suggest printing it next to the software's score whenever parties are interchangeable.

## Limits

One kind of group, with three and four people, one state each and one tie tolerance. The fix is
our reporting choice, not part of the theory.

*Study: [`org_frontier/studies/tie_robust_phi/`](../../org_frontier/studies/tie_robust_phi/). Numbers come from `results/run_output.txt` there.*
