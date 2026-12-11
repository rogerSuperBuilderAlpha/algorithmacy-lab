# The shortcut found the right answer

*Earlier today some groups got a score below zero, which should not really happen. We learned that
the software stops searching as soon as it finds a score at or below zero, so it might have stopped
too early. We checked every one of the 7,896 possible cuts. It had not stopped too early.*

## The question

Our score measures how much a group holds together. The software gets it by trying ways to cut the
group into pieces and keeping the cheapest. In a five-person majority vote where three people's
mistakes are linked, the score went below zero, as low as −0.067.

Another study in the project showed that the software takes a shortcut. Once a cut scores zero or
less, it stops and reports that cut, without trying the rest. So a below-zero score could be just
the first such cut, not the lowest one.

We predicted that:

- the reported cut would be the first one at or below zero;
- some later cut would score even lower;
- the lowest cut would still be below zero.

## What we found

**The first and third predictions held. The second failed.**

We scored all 7,896 cuts in eight versions of the group: two noise levels, and four amounts of
linked mistakes, six of which give a below-zero score.

The software did stop early, every time, at the 9th cut it tried: separating one person's input
from the rest. But no later cut scored lower. In all six cases, the shortcut's answer was also the
true lowest. This is also the cut that wins when nothing is linked and the score is positive.

## Why it matters

The below-zero scores we reported earlier today are what a full search gives, not side effects of
the shortcut. The puzzle of why the score can go below zero is still open. It is not a search
error.

## Limits

One kind of group, one state, two noise levels. The shortcut can still give a wrong answer in other
groups; we only showed it did not here.

*Study: [`org_frontier/studies/negative_phi_early_stop/`](../../org_frontier/studies/negative_phi_early_stop/). Numbers come from `results/run_output.txt` there.*
