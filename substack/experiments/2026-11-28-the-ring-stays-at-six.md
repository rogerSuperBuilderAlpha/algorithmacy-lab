# We guessed the ring would climb to 7 at six platforms. It stayed at 6.

*The ring of platforms scored 5, 5, 6 as it grew. We made one more guess and it was wrong.*

## The question

In the ring, each platform watches the shared member and only the next platform in the circle. Its whole-group
score was 5.0 with three platforms, 5.0 with four and 6.0 with five. Nobody knows why it dips and comes back. With
two platforms, where the ring and the fully connected version are the same system, the score is 6.0. We guessed
that the ring would keep climbing and reach 7.0 with six platforms. That guess rested on no theory at all.

## What we ran

Six platforms and the shared member, seven members in all, with "everyone must say yes" and "anyone can say yes"
rules. We computed the whole group's score in every one of the 65 states each setup can actually reach, 130 exact
runs in all. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a group fails
to split into independent parts. It is not a claim that anything is alive or aware. The predictions were written
down before the run, and the control (the three-platform ring scoring 5.0) passed. We did not compute the score of
smaller sub-groups here, so this run says nothing about which part is strongest.

## What we found

Four of five predictions held. The one that failed was the number.

- The six-platform ring scores **6.0**, not 7.0, for both rule pairs.
- In each setup exactly one of the 65 states has a score above zero: everyone saying yes, or everyone saying no.
  That matches what we saw at three, four and five platforms.
- The two rule pairs give the same number.

| platforms | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| ring | 6.0 | 5.0 | 5.0 | 6.0 | **6.0** |
| fully connected | 6.0 | 12.0 | 20.0 | 30.0 | 42.0 |

## What it means

The ring does not grow the way the fully connected group does. Its score moved 6, 5, 5, 6, 6 as platforms were
added, and we have no formula for it. Added after the fact: the whole score is always the score of a single state
where everyone agrees, which narrows where to look. We wrote our 7.0 guess without a reason, and it failed. The
next step is to look at which way of splitting the group costs the least, and to say what we expect before looking.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/ring_k6/`](../../org_frontier/studies/ring_k6/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
