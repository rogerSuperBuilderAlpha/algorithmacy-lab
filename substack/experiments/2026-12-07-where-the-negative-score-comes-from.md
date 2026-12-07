# Where the below-zero score came from

*Two of today's experiments gave a score below zero, which should not happen for a measure of how much a group hangs together. We took the calculation apart to find out where it came from.*

## The question

Our measure asks how much worse you could predict a group's behavior if you cut it into separate
pieces. If cutting makes no difference, the score is zero. Below zero should mean that cutting
helps, which sounds impossible. Yet a five-person majority vote, with three readings misheard
together, came out below zero.

The calculation has two halves. One looks back: what the group's present state says about its
past. The other looks forward: what it says about its next step. The score is the smaller of the
two. Before running, we predicted that the forward half was the one going below zero, and that it
always happened with the same cut: the first person split off from everyone else.

## What we found

**All four predictions held.**

- The backward half always stays above zero. The forward half goes below zero in every case with a
  below-zero score.
- In those cases, splitting off the first person makes the group's next step *easier* to predict.
  With the mistakes always shared, the connected group gives its likely next step an 80% chance,
  while the split version gives it 84.8%.
- As more mistakes are shared, both chances fall steadily, but the connected one falls faster. They
  cross just before the halfway point, and that is exactly where the score turns negative.
- With independent mistakes, the forward half never goes below zero.

## Why it matters

The below-zero score is not a computer glitch. It is what the formula gives when cutting the group
apart makes its next step look more predictable. Whether that should simply count as zero is a
question about the theory itself, and we have flagged it rather than settled it.

## Limits

One kind of group (a five-person majority with three readings misheard together). One version of
the software.

*Study: [`org_frontier/studies/negative_phi_anatomy/`](../../org_frontier/studies/negative_phi_anatomy/). Every number above comes from `results/run_output.txt` there.*
