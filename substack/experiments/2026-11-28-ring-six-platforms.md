# Six platforms in a ring: the tied splits are still just the rotations

*We checked the ring with six platforms, the biggest we have scored so far. All seven predictions held.*

## The question

Last time we listed the splits that tie for the lowest adjusted cost in the ring (each platform watches only the shared party and
its neighbour). With three, four and five platforms they were always the same shape, just turned around the ring. Does that go on
with six?

## What we ran

We scored every one of the 61,888 possible splits of the six-platform ring, with everyone saying yes. The score is integrated
information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware. The predictions were written
down first, and we ran it once.

## What we found

- Exactly six splits tie, and they are the six rotations of one grouping: two neighbouring platforms each on their own, everyone
  else with the shared party. The software reports one of them, the first it lists.
- Each tied split has the same raw cost, 6, and cuts 21 connections, which gives the lowest adjusted cost, 2/7 (about 0.2857).
- Each grouping can be cut in 13 ways in total, and only one of the 13 ties, as with five platforms. With three and four
  platforms, two of the 13 tied.
- The split that costs least in raw terms (one platform against everyone else, raw cost 2) is again not among the tied splits.

| platforms | splits scored | tied | raw cost of the tied splits |
|---|---|---|---|
| 3 | 150 | 6 | 5 |
| 4 | 1061 | 8 | 5 |
| 5 | 7896 | 5 | 6 |
| 6 | 61888 | 6 | 6 |

## What it means

Up to six platforms the ring's tie is always the same small family. The reported score goes 5, 5, 6, 6. Added after the fact: we have
no rule that explains those numbers or the connection counts (8, 11, 17, 21), so we make no prediction for seven platforms.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/ring_k6_ties/`](../../org_frontier/studies/ring_k6_ties/), with the predictions in `hypotheses.md` and every
number in `results/results.json`.
