# The cause half: same calculation, plus a weight

*Two predictions held and two failed. The failures taught us the most.*

## The question

Last time we explained why a cut's score equals the number of connections it severs, but only for the "effect" half of the score. The "cause" half matched the same number, and we had no reason why.

## What we did

We read the software's own code, which turned out to compute the cause half as the chance that the present state follows a particular past state. That is the same calculation as the effect half, run from that past state. If so, the cause half should be the cut count whenever that past state is the present state, and should equal the effect half in other states too. We wrote those predictions down before looking, then checked every cut. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we found

- Where everyone needs everyone (and everything is on), or the mirror group (everything off), the cause half is the count in every cut we tried: 22, 150, 1,061 and 7,896 cuts, for 2 to 5 platforms. The chances were exactly 1 when whole and one half to the power of the cut count when cut. Both predictions for those groups held.
- Two predictions failed. In the same groups with the opposite state, the cause half and the effect half mostly disagree (for example only 3 of 22 cuts agree with two platforms). In the "needs either" group with everything on, the software's chosen past state is not "everything on" at all: it is something like on, on, off.
- Looked at afterwards, and not predicted: every cause value is the same calculation multiplied by a fixed weight for that group. The weight is exactly 1 where the cause half is the count, and 0.25, then 1/11, then 1/26 for 2, 3 and 4 platforms in the other cases. Those three weights fit 1 divided by (2 to the power of the number of parts, minus the number of parts, minus 1), but that is three points, and we do not know why.

We also tried one explanation that was wrong (that the cause half cuts the connections in the opposite direction). It matched only some cuts, and we dropped it.

## What it means

The cause half equals the count for the same reason as the effect half, in the cases where its weight is 1. Why the weight is 1 there, and what it is elsewhere, is still open.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/cause_side_derivation/`](../../org_frontier/studies/cause_side_derivation/), with the predictions in `hypotheses.md` and the numbers in `results/`.
