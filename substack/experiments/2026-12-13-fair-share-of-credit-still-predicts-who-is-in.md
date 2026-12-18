# A fair-share measure of credit still predicts who is in the core with five members

*13 December 2026 · study: `org_frontier/studies/shapley_n5_hub/`*

When several parties coordinate through a system, the lab asks which of them form the tightly bound core.
One way to guess is to give each party a fair share of the credit: look at every possible group of
parties, see how much more tightly bound the group becomes when this party joins, and average. Economists
call this the Shapley value. Earlier work found it predicted membership well with three and four members.
We tested five.

## What we did

We built 150 setups where four people reach each other only through one system in the middle. Each person
reacts to the system in one of four simple ways, and the system reacts to all four people by a random rule.
For each setup we computed the core exactly, each member's fair-share credit, and a simpler measure: how
often a member can change the system's next move on its own. We wrote down what we expected first.

## What we found

- Fair-share credit predicts membership very well: a score of 0.968, where 1 is perfect and 0.5 is a coin flip.
- The simpler measure does worse: 0.814.
- Members with zero credit were never in the core: 0 of 205.
- But a slightly negative credit does not always mean you are out. 8 of the 278 members with negative
  credit were in the core anyway, all with values close to zero. We had predicted none.
- No member had a large credit (0.5 or more), so we could not test whether a large credit guarantees a place.

## What this does not show

These setups are all one shape (a hub with no direct links between people), so the high score may come from
the shape rather than the size. It is still small, made-up setups, and says nothing yet about real workplaces.

*Every number above is in `org_frontier/studies/shapley_n5_hub/results/analyze_output.txt`.*
