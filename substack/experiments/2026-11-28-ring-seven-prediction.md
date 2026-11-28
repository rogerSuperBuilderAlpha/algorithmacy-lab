# Seven platforms in a ring: the prediction holds

*Six predictions made before the run. All six held.*

## The question

For a ring of platforms, last time we found afterwards that the best cut for each of four possible scores had a pair count that grows in a straight line with the number of
parts. That explained 3 to 6 platforms. Does the same line predict 7 platforms, which has 8 parts in all and which we had not looked at?

## What we ran

We wrote down the predictions first. For 8 parts the line says: the best "score 5" cut severs 20 connections, the best "score 6" cut severs 25, so the lowest
score per severed connection should be 6 divided by 25, which is 0.24, with 5 divided by 20, which is 0.25, next. Then we scored the 13 cuts of the grouping that
won before, and let the software search every cut of the whole ring. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

## What we found

- The 13 cuts give raw scores of exactly 4, 5, 6 and 7, with 2, 6, 3 and 2 cuts at each, as for smaller rings.
- The best pair counts were 14, 20, 25 and 26, as predicted.
- One cut has the lowest score per severed connection, 0.24 (score 6, 25 connections severed). The next is 0.25. The software's own choice for the whole ring is that cut.

We still cannot say why only four scores appear, or why the pair counts grow in a straight line. We scored only the 13 cuts of the grouping that won before; the rest of the roughly 545,000 ways to cut eight parts were covered only by the software's own search.

## What it means

The line fitted to 3-to-6 platforms predicted a fresh case exactly. That makes it a better candidate for a real rule, not an explanation of one.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/ring_matrices_k7/`](../../org_frontier/studies/ring_matrices_k7/), with the predictions in `hypotheses.md` and the numbers in `results/results.json`.
