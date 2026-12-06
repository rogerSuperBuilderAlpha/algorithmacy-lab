# Why 12, 20, 30, 42: it is just counting pairs

*The scores we kept finding for fully connected groups turn out to be a simple count. All five predictions held.*

## The question

For a fully connected group of k platforms and a shared party, where everyone follows the same rule, we kept getting scores of 12, 20,
30 and 42 for k = 3, 4, 5 and 6. We had found that every possible split ties, and that the software reports the one with the biggest
raw score. Is that raw score just the number of connections the split cuts?

## What we ran

We scored every possible split (22, 150, 1061, 7896 and 61,888 of them for two to six platforms) for two versions of the group, "all
yes needed" with everyone saying yes and "any yes will do" with everyone saying no, and counted the connections each split cuts. The
score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware. The
predictions were written down first.

## What we found

- For every one of the tens of thousands of splits, the raw score is exactly the number of connections it cuts. Nothing else.
- The most connections any split can cut is every pair of different members, one way each: 6, 12, 20, 30 and 42 for two to six
  platforms, which is the number of members times one fewer. Exactly one split does it: everyone on their own. That is the one the
  software reports.
- The fewest connections a split cuts is the number of platforms: 2, 3, 4, 5, 6.
- The results are identical for the two versions of the group.

| platforms | splits | fewest connections cut (lowest score) | most connections cut (reported score) |
|---|---|---|---|
| 2 | 22 | 2 | 6 |
| 3 | 150 | 3 | 12 |
| 4 | 1061 | 4 | 20 |
| 5 | 7896 | 5 | 30 |
| 6 | 61888 | 6 | 42 |

## What it means

Since every split scores its own cut count, they all tie once the score is divided by the cut count, and the software picks the biggest
raw one. So 12, 20, 30 and 42 are not the price of breaking the group at its weakest point. They are simply how many one-way
connections a fully connected group has. We did not work out why a split's score equals its cut count; we only showed it does.

One small disclosure: our quick check printed the three-platform result before the full run.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/pairs_cut/`](../../org_frontier/studies/pairs_cut/), with the predictions in `hypotheses.md` and every number
in `results/results.json`.
