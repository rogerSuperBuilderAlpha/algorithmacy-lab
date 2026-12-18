# The order of the search can change the score

*2026-12-13*

## The question

To score how tightly a group hangs together, the software tries every way of cutting the group
into pieces and keeps the weakest cut. It has a shortcut: as soon as it finds a cut that scores zero
or less, it stops looking. It also keeps the first cut it meets when two cuts tie exactly.

Both rules depend on the order in which the cuts are tried. We shuffled that order 20 times for
four small groups and checked whether the answer changed.

## What we predicted

- An even three-person "anyone says yes" group gives the same answer every time.
- A three-person "two of three" group gives the same number every time, but the cut it names
  changes.
- A five-person group whose score is below zero gives a different number in at least one order.
- Every time the shortcut fires, the answer is simply the first cut at or below zero.

## What we found

**All four predictions held.**

The first two groups behaved as expected. The "two of three" group always scored 0.027, but three
different cuts got the credit, because three cuts tie exactly.

The five-person group is the surprise. In the usual order it scores −0.067. Across 20 shuffled
orders it scored 0 fifteen times, −0.034 twice and −0.067 three times. Of its 7,896 cuts, 25 score
zero or less: 16 score exactly 0, 6 score −0.034 and 3 score −0.067. The software reports whichever
of them it reaches first. The usual order happens to reach one of the lowest first.

A similar group with less shared error had only three cuts below zero, all with the same value, so
the number never changed.

## Why it matters

Earlier we reported several scores below zero for groups like this. Those numbers are the true
lowest cut, but the software returns them only because it always searches in the same order. If the
order ever changed, the same group could be reported as 0. When a score comes out at zero or below,
check it by trying every cut.

## Limits

Four small groups, one state each, 20 orders, no parallel runs. We first ran this test on 7 December;
that run's files were lost, so this post reports a fresh run of the same test, with the same result.

*Study: [`org_frontier/studies/partition_order_pick/`](../../org_frontier/studies/partition_order_pick/). Numbers come from `results/run_output.txt` there.*
