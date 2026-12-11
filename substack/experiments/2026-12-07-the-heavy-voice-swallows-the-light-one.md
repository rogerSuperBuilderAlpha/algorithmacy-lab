# The heavy voice swallows the light one

*When a light member and the heavy member of a group are always misheard together, the group's
"holding together" score is exactly zero. We traced how it gets there. It fades smoothly, with one
detour on the way, and what is left holding together is just the coordinator and the heavy
member.*

## The question

A coordinator listens to three people. One person's vote counts double, and the rule is "act if the
heavy person says yes, or if both others do". In the last experiment, linking the mistakes of one
light member and the heavy member brought the score to zero once the link was total.

We predicted that:

- the score is zero at a full link, at every noise level;
- it fades smoothly rather than dropping suddenly at the end;
- the cheapest cut changes shape once, and stays changed;
- at a full link, the light member is no longer part of the best-connected piece.

## What we found

**Three predictions held. The one about the cut changing once failed.**

The score was zero at all four noise levels we tried. It faded smoothly: 0.0069 at a 90% link,
0.0007 at 99%, 0.00007 at 99.9%.

The cheapest cut changed twice, not once. Between a 65% and an 80% link, a different cut was
cheapest and the score briefly climbed to 0.026. After that, the original cut came back and the
score fell away.

At a full link, the best-connected piece is the coordinator and the heavy member alone. The light
member has dropped out. Its mistakes are the heavy member's mistakes, so it adds nothing of its own.

## Why it matters

Tying a minor member's errors to a major member's does not just weaken the group. It slowly folds
the minor member into the major one, until the group is a coordinator listening to one voice.

## Limits

One group, one rule, one noise level for the fine steps, which were 5% apart.

*Study: [`org_frontier/studies/heavy_light_limit/`](../../org_frontier/studies/heavy_light_limit/). Numbers come from `results/run_output.txt` there.*
