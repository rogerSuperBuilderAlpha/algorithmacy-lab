# Every way of splitting the group costs the same, and we had been quoting the biggest one

*We wrote down five predictions about which split of a fully connected group is cheapest. All five were wrong, because we had misread what the measure picks. Here is the correction.*

## The question

For a group where every platform watches every other platform and one shared party, the score has come out as k × (k + 1): 12,
20, 30 for three, four and five platforms. An earlier post said this number is the price of the cheapest split of the group,
the one that separates every member from every other. We wanted to look at the price of every split, not just the winner.

## What we ran

For three, four and five platforms (everyone saying yes) we scored every possible split on its own: 150, 1061 and 7896 splits.
The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or
aware. The predictions were written down first and they assumed the measure picks the split with the lowest raw cost. I ran the
script twice: the first time showed the problem, the second added the extra columns that explain it. The predictions did not
change.

## What we found

All five predictions were refuted as written. The raw cost of splits ranges widely: at three platforms it runs from 3 to 12, at
four from 4 to 20, at five from 5 to 30. But the measure does not pick the lowest raw cost. It divides each cost by the number
of connections the split cuts, and picks the lowest result. For every one of these splits that result is exactly 1.0, so they all
tie, and the tie is broken by choosing the split with the largest raw cost. That is the split that cuts everything.

| platforms | splits tried | lowest raw cost | cost after dividing, every split | reported score |
|---|---:|---:|---:|---:|
| 3 | 150 | 3.0 | 1.0 | 12.0 |
| 4 | 1061 | 4.0 | 1.0 | 20.0 |
| 5 | 7896 | 5.0 | 1.0 | 30.0 |

## What it means

The score k × (k + 1) is the raw cost of the largest split, which equals the number of one-way connections in the group
(k + 1 members, each watching k others). Added after the fact: it counts links, it is not the price of the cheapest break. So
the earlier post's phrase "cheapest split" was wrong for this group, and we have added a correction to it. We checked only this
one group (matching rules, everyone saying yes, three to five platforms). Other rule pairs and the ring were checked in a [follow-up](2026-11-28-ties-beyond-and.md): the matching "any yes" group ties completely, the
ring has a few tied splits, and the mismatched group has one clear cheapest split. Other states are not checked.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/cut_catalogue/`](../../org_frontier/studies/cut_catalogue/), with the predictions in `hypotheses.md`
and every number in `results/results.json`.
