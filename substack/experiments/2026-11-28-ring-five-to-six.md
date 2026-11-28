# Why the ring's tie moves from five to six

*We looked at all 13 ways of cutting the ring's tied split and found a simple race between two of them. Five of six predictions held; one was wrong.*

## The question

In the ring, the cheapest split is always "two neighbouring platforms each on their own, everyone else together", turned around the
ring. But the number of tied cuts goes 2, 2, 1, 1 for three to six platforms, the reported score steps from 5 to 6, and the
connections cut go 8, 11, 17, 21. What is behind that?

## What we ran

That grouping can be cut in 13 different ways. We scored all 13 for three, four, five and six platforms, with everyone saying yes.
The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware. The
predictions were written down first.

## What we found

- The 13 ways are always 13 different cuts, and their raw scores are always one of four values: 4, 5, 6 or 7 (2, 6, 3 and 2 cuts).
- The cuts that tie for lowest adjusted cost are always alone at the bottom, with a clear gap to the next one.
- One prediction was wrong. We guessed the two tied cuts for three and four platforms were mirror images, swapping the two lone
  platforms. They are not: in one, a single platform cuts all its connections and the other cuts one; in the other, both cut everything.

Added after the fact, from the numbers: adjusted cost is raw score divided by the connections cut. The best any raw-5 cut can do
is 5 divided by (3n − 4), and the best any raw-6 cut can do is 6 divided by (4n − 7), where n is the number of members. With four
members, raw-5 wins; with five, raw-5 wins; with six and seven, raw-6 wins. The two cross between four and five platforms. That is
why the reported score steps from 5 to 6, why two cuts tie at first and then one, and where 8, 11, 17, 21 come from.

| platforms | best raw-5 cut | best raw-6 cut | winner |
|---|---|---|---|
| 3 | 5/8 = 0.625 | 6/9 = 0.667 | raw 5 |
| 4 | 5/11 = 0.4545 | 6/13 = 0.4615 | raw 5 |
| 5 | 5/14 = 0.357 | 6/17 = 0.353 | raw 6 |
| 6 | 5/17 = 0.294 | 6/21 = 0.286 | raw 6 |

## What it means

The ring's tie is a race between two kinds of cut, and a size crossover decides it. We did not explain why only four raw scores
appear, or why the best-case counts are straight lines in the group size. We did not run seven platforms; if the pattern held, the
reported score would stay at 6, but that is a guess.

One more disclosure: we ran the study twice. The first run showed us the race; we then added a summary of it to the script and reran. Both outputs are in the repo.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/ring_matrices/`](../../org_frontier/studies/ring_matrices/), with the predictions in `hypotheses.md` and every
number in `results/results.json`.
