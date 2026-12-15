# Why the cuts tie just below the tipping point, and which one the computer names

*13 December 2026 · from the lab's study [`cut_tie_structure`](../../org_frontier/studies/cut_tie_structure/)*

When the lab scores a group, it tries every way of cutting the group apart and keeps the cheapest cut. Just below the noise
level where the score turns negative, many cuts come out exactly equally cheap. The last study saw this and could not explain
it. This one does.

## Why they tie

The cheapest cut for a set of voters is the one that cuts each voter in the set off from every other node. Two things follow.

1. **Equivalent voters are interchangeable.** If two voters have the same weight, swapping them gives a different cut with
   the same score. For the simple "any one voter is enough" rule, every non-empty set of voters scores in proportion to its
   size, so all of them tie: 3, 7, 15 and 31 tied cuts for 2, 3, 4 and 5 voters.
2. **The cost is divided by the number of severed connections, and that count includes connections between voters that do not
   exist in the network.** Cutting a set of voters one by one severs more such connections than cutting them as a single
   group, so the one-by-one cut has the lowest score per connection and the group version does not tie. Without that count
   the group cuts would tie as well.

## What we tested

We wrote the prediction down before running anything: how many cuts tie for each of the 13 voting rules, and which tied cut
PyPhi returns. Then we checked against PyPhi for up to five voters, and on six new rules we had not looked at before.

- **The number of tied cuts: right for all 13 rules.** The sizes are 3, 7, 15, 4, 2, 3, 2, 1, 31, 5, 4, 4 and 3. The set of
  tied cuts matches the full list of cuts (7,896 for five voters) at all 57 test points, including the six new rules.
- **Which cut PyPhi returns: wrong at 13 of 57 points.** Where PyPhi sees the ties as exact, it returns the first tied cut in
  its list, 42 of 42 times. But PyPhi only treats numbers as tied if they are identical to the last digit. For the "any one
  voter" rules the tied scores differ at the sixteenth decimal place, so PyPhi sees one winner, not several. We predicted
  this for those rules. We also expected the other rules to match, and two of them did not.
- **Something we saw afterwards, not predicted:** in all 12 of those "any one voter" points, the cut PyPhi returned was the last
  tied cut in its list. We do not know why.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`.*
