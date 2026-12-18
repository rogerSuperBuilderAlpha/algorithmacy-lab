# How the weakest cut is chosen, and why it no longer needs the computer's list

*13 December 2026 · from the lab's study [`cut_normalization_derivation`](../../org_frontier/studies/cut_normalization_derivation/)*

To score how bound together a group is, the lab tries every way of cutting the group apart and keeps the cut that costs the
least. "Costs the least" has a twist: each cut's cost is divided by how many connections it severs, so that cutting more
things is not penalized for doing more damage. Until now we took PyPhi's list of cuts and its dividing numbers on trust.

## What we did

We wrote the list of cuts and the dividing numbers ourselves, from their definitions: every way to split the nodes into
groups, each group cut off in one direction or both, and then the dividing number is simply one over the count of severed
connections. Then we compared with PyPhi.

## What we found

- **The list is the same.** For groups of 3, 4, 5 and 6 nodes we get 22, 150, 1,061 and 7,896 cuts, and PyPhi has the same
  cuts. The dividing number matches for every one of them, exactly. That it is "one over the count" is a rule of the theory,
  so we reproduced it rather than proved it.
- **The weakest cut at the tipping point comes out right.** At the point where the score turns negative, our own list picks
  the cut that severs only the voters' connections into the coordinator, for all 13 voting rules, up to five voters
  (7,896 cuts to choose from for five voters). It is the only best cut, with a clear margin: the runner-up is about half as
  negative. PyPhi picks the same cut and the same score, to 15 decimal places.
- **The tipping point itself is found again.** Scanning noise levels and checking every cut, the score turns negative exactly at the tipping point from the earlier
  studies, for all 13 rules.
- **One prediction failed.** Just below the tipping point we predicted that our best cut would be the identical cut PyPhi
  reports. For 6 of the 13 rules it is not: several cuts tie exactly (they are the same cut with equivalent voters swapped),
  and PyPhi names a different one. The score is the same either way. We had to add a note about ties before scoring, and the
  original prediction counts as failed.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`.*
