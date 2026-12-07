# When any helper will do

*Last time our vote formula failed for one kind of weighted vote: a leader who needs just one helper
to say yes. We predicted that every vote of that kind would break the formula in the same way, and
that a slightly different vote would not. All three predictions held.*

## The question

Picture a coordinator who acts when one heavy voter, the leader, says yes along with at least one of
several light voters, the helpers, and who mishears each answer some fraction of the time. Our
formula for the score of the quiet moment assumes the weakest link is one voter. For a leader with
two helpers it was not. We asked whether the same thing happens with three or four helpers, and
whether it goes away when the leader needs two helpers instead of one.

## What we found

**All three predictions held.**

- With three or four helpers, the true score was again higher than the formula, by about two times.
- The weakest link was the same kind as before: the leader stays with the coordinator, and every
  helper is cut off on their own.
- When the leader needs two helpers out of three, the formula is exact again, and the weakest link is
  a single helper.

## Why it matters

The formula fails in a predictable place: where any one helper is enough. There, no single helper is
the weak spot; losing all of them separately is. Anyone using the formula now knows which votes to
check by hand.

## Limits

Three kinds of vote, two noise levels, the quiet moment only. We do not yet have a formula for the
votes where it fails.

*Study: [`org_frontier/studies/heavy_and_any_cut/`](../../org_frontier/studies/heavy_and_any_cut/). Numbers come from `results/run_output.txt` there.*
