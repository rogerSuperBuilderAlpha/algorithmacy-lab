# The tie pattern is a rule

*Earlier today we found that "anyone says yes" groups of three and five people get a reported score
exactly three or five times their cheapest cut. We predicted the same pattern for groups of four,
and for five people at a new noise level. It held exactly, every time.*

## The question

Our score measures how much a group holds together. The software tries every way of cutting the
group and reports the cheapest. For "anyone says yes" and "everyone says yes" groups, many cuts tie,
and the software reports the biggest of the tied numbers.

With three people, 7 cuts tied, and with five people, 31. Those numbers fit a simple pattern: one
tied cut for every possible set of people you could split off. If that is a real rule, a group of
four should have 15 tied cuts. The reported score should be four times the cheapest cut. Splitting
off 1, 2, 3 or 4 people should cost exactly 1, 2, 3 or 4 times as much. "Anyone" and "everyone"
should score the same.

## What we found

**All four predictions held.**

For four people with a 10% chance of mishearing, 15 cuts tied. Splitting off one person scored
0.56, and splitting off all four scored 2.23, exactly four times as much. That is the reported
score. The same held at 20% noise, and for "everyone says yes". For five people at 10% noise, 31
cuts tied, and the reported score of 2.50 was exactly five times the cheapest cut.

One thing we cannot explain yet: at 20% noise, four people and five people get the same reported
score, 1.11.

## Why it matters

For these groups, the reported score is always the group size times the score of the cheapest cut.
To compare one of these groups with an uneven one, divide by the group size first.

## Limits

Groups of three to five, equal weights, one state each.

*Study: [`org_frontier/studies/or_and_tie_law/`](../../org_frontier/studies/or_and_tie_law/). Numbers come from `results/run_output.txt` there.*
