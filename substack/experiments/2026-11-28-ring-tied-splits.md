# The ring's tied splits are all the same shape, just rotated

*We listed the splits that tie for cheapest in the ring. Five of our six predictions held, one had nothing to test, and our first analysis got one wrong.*

## The question

In the ring, each platform watches only the shared party and its neighbour. Last time we found that 6, 8 and 5 different splits
tie for the lowest adjusted cost with three, four and five platforms, and the one the software reports has the biggest raw cost of
the tied group. We did not list them. Are they a messy mix, or one family?

## What we ran

We scored every split of the ring again (150, 1061 and 7896 of them) with everyone saying yes, and looked at exactly which ones tie.
The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware. The
predictions were written down first.

## What we found

- Every tied split has the same shape: two platforms each on their own, and everyone else (including the shared party) together.
- The tied groupings are exactly the ring's rotations of the reported one: platform 1 alone, its neighbour alone, the rest together,
  moved around the ring. That is 3, 4 and 5 groupings.
- With three and four platforms, each grouping appears twice among the tied splits, as two different ways of cutting the same
  groups (6 = 3 × 2 and 8 = 4 × 2). With five, each appears once (5 = 5 × 1). Every grouping has 13 ways of being cut in total.
- All the tied splits have the same raw cost, 5, 5 and 6. So the "largest raw cost wins" rule changes nothing here. The reported
  split is simply the first of them in the order the software lists them.
- The split that costs least in raw terms (one platform against everyone else, raw cost 2) is not one of the tied splits.

One prediction, about tied splits that are not rotations, had nothing to test because there are none. We call that vacuous, not
supported.

## Two things to be upfront about

Our first analysis lumped together different ways of cutting the same groups. It said one prediction had failed, and that was our
error. We fixed it after seeing that output and reran; both outputs are in the repo. Added after the fact: we did not explain why the
tied cuts sever 8, 11 and 17 connections, or why only one way of cutting each grouping ties with five platforms. We did not try six
platforms in this study; [the next one](2026-11-28-ring-six-platforms.md) did.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/ring_ties/`](../../org_frontier/studies/ring_ties/), with the predictions in `hypotheses.md` and every number
in `results/results.json`.
