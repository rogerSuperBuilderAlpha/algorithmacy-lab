# The cheapest way to split a ring never changes shape, and the cheapest way to split a fully connected group is to separate everyone

> **Correction:** a later experiment ([every cut ties](2026-11-28-every-cut-ties.md)) showed that "cheapest" below is wrong for the
> fully connected group. All splits tie once costs are divided by the connections cut, and the reported one is the biggest of the
> tied splits. The numbers below are what the software returns; the word "cheapest" is not justified. A [follow-up](2026-11-28-ties-beyond-and.md) found the ring's reported split is also the biggest of a few tied splits.

*We looked at the exact split that sets each group's score. The ring's split stays the same as the group grows. We guessed the fully connected group's would be a simple two-way split, and it isn't.*

## The question

The ring of platforms scores 5.0, 5.0, 6.0, 6.0 with three to six platforms, and the fully connected group scores
k(k+1), which is 12, 20, 30 and 42. We had never looked at which split of the group gives that minimum. Before we ran
anything, we had peeked at the ring with three and four platforms and seen that two platforms stand alone while
everything else stays together. We guessed the same shape for five and six platforms, and a simple two-way split, one
member against the rest, for the fully connected group.

## What we ran

For each of eight groups (ring and fully connected, three to six platforms, everyone saying yes) we recorded the exact
split of the whole group that costs the least. The score is integrated information Φ (IIT 4.0, computed exactly with
PyPhi): how far a group fails to split into independent parts. It is not a claim that anything is alive or aware. The
predictions were written down before the run, with the peek disclosed, and the controls matched earlier numbers.

## What we found

Four of five predictions held. The failed one is the fully connected group.

- **Ring:** at five and six platforms the cheapest split has three parts, with platforms 1 and 2 each alone and
  everyone else together. That is the same shape as at three and four. The score still moves 5, 5, 6, 6, so the dip is
  not a change in who gets separated.
- **Fully connected:** the cheapest split is not two-way. It separates every member from every other, so a group of
  k platforms and the shared member splits into k + 1 single-member parts. Our guess of a two-way split was refuted.
  (Our guess that the single member would be a platform was technically right, but only because every member is alone.)

| platforms | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| ring: parts | 3 | 3 | 3 | 3 |
| ring: score | 5.0 | 5.0 | 6.0 | 6.0 |
| fully connected: parts | 4 | 5 | 6 | 7 |
| fully connected: score | 12.0 | 20.0 | 30.0 | 42.0 |

## What it means

The ring's score changes while its split doesn't, so the explanation for 5, 5, 6, 6 lies in what that same split costs
at each size, not in a different split. Added after the fact: the fully connected group is torn apart into single
members, the most breakable split there is, and that is where k(k+1) comes from. We haven't tried to derive the formula
from it. We also didn't check whether other splits tie with these.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/cut_shapes/`](../../org_frontier/studies/cut_shapes/), with the predictions in `hypotheses.md`
and every number in `results/results.json`.
