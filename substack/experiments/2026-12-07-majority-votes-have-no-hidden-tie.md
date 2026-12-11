# Majority votes have no hidden tie

*An earlier check today found that, for "anyone says yes" and "everyone says yes" groups, the
reported score is three or five times bigger than it would be under another, equally good answer.
We checked groups that need a middle number of yeses, such as a majority. Their score is not
inflated.*

## The question

Our score measures how much a group holds together. The software tries every way of cutting the
group and keeps the cheapest. When several cuts tie, it reports the biggest number among them. For
"anyone" and "everyone" groups, that made the score several times larger than the cheapest cut.

We checked five even groups that need a middle number of yeses: 2 of 3 people (two noise levels),
and 2, 3 or 4 of 5 people. We also looked at each group's tightest-knit part, the piece that holds
together best.

We predicted that:

- the whole-group score would not be inflated;
- at least one tightest-knit part would be inflated;
- the ties would be exactly the "split off one person" cuts, one for each person.

## What we found

**The first and third predictions held. The second failed.**

In every group, the tied cuts all give the same number. They are simply the cuts that split off
one person, and with everyone treated alike, every person gives the same answer. So the reported
score is the cheapest cut, with no inflation.

No tightest-knit part was inflated either. Most of them are the coordinator plus one person, which
can only be cut one way.

We also noticed that the software's own count of ties jumped around between 1 and 5 for groups that
all have the same kind of tie. The tied numbers differ only in the 17th digit, and the software
counts only the ones that match exactly.

## Why it matters

The inflation found earlier today belongs to "anyone" and "everyone" groups only. Scores for
majority-style groups, and drops measured from them, can be taken at face value. The software's
tie count should not be trusted as a measure of how many ties there are.

## Limits

Five small, even groups, one state each. Uneven groups were not tried.

*Study: [`org_frontier/studies/threshold_hub_near_ties/`](../../org_frontier/studies/threshold_hub_near_ties/). Numbers come from `results/run_output.txt` and `results/results.json` there.*
