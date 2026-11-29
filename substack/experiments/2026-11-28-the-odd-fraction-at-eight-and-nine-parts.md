# The odd fraction at eight and nine parts

*All five predictions held.*

## The question

Two posts ago we explained why one side of a group's score has the odd fraction one over (2^n − n − 1): that many past states are not ruled out, and all of them are equally likely. We had checked it up to seven parts.
Does the explanation keep working at eight and nine parts, where we had never run anything?

## What we ran

I predicted 1/247 for eight parts and 1/502 for nine, and wrote down the other predictions before running. For eight parts I scored every possible cut in both setups, 510,313 cuts each. For nine parts there are millions of cuts and I estimated
a full run at over an hour and a half, so I only checked the whole-group picture there (which past states are possible and which one the software picks). The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi).
It says nothing about being alive or aware.

## What we found

- The picture of impossible and possible past states matches exactly at eight and nine parts, in both setups.
- The fraction is 1/247 in every one of the 510,313 cuts at eight parts, in both setups, and 1/502 at nine parts.
- The software picks the same starting state as before: all off in one setup, "two on, the rest off" in the other, at both sizes.
- The after-the-fact rule from last time held ahead of the data: in the all-off setup the focused side is never bigger than the other side. In the all-on setup it is bigger in 44,990 of 510,313 cuts. We made no prediction about that setup and don't know why.

## What it means

The explanation now holds from three to nine parts, with every cut checked up to eight parts. It only covers fully wired groups with matching rules. The difference between the two setups is still open.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/cause_selectivity_k7/`](../../org_frontier/studies/cause_selectivity_k7/), with the predictions in `hypotheses.md` and the numbers in `results/`.
