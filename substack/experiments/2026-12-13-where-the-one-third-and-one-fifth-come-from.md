# Where the 1/3 and the 1/5 come from

*13 December 2026 · from the lab's study [`weight_tie_selectivity_derivation`](../../org_frontier/studies/weight_tie_selectivity_derivation/)*

Earlier today we wrote down two short formulas for a small voting setup: one coordinator, one party with two
votes and two with one vote each, where the coordinator sometimes misreads a vote. The formulas told us exactly
when the setup's most tightly bound moment switches from one situation to another (at a misreading rate of
about 22.8%). But two numbers in them, a 1/3 and a 1/5, were read off the computer's output rather than explained.

## What we did

We rebuilt the formulas from scratch, from the voting rule and the definitions in integrated information
theory, using exact fractions and without asking PyPhi for any of the values. Then we checked them against PyPhi.

## What we found

- **The 1/3 and 1/5 are counts.** Of the 8 ways the coordinator can read the three votes, 3 lead to "no" and 5
  lead to "yes". The 1/3 belongs to the situation where the coordinator said no, and the 1/5 to the one where
  it said yes.
- **The rebuilt formulas match PyPhi** to within about one part in a quadrillion, across 150 ways of cutting
  the group and 52 cases.
- **One miss.** At a 46% misreading rate the old formulas stop applying: the score has turned negative and
  comes from a different part of the calculation. We had predicted they would hold at every rate we checked,
  so that prediction counts as failed.
- **Four voters: why no switch.** Add one more one-vote party and the "yes" situation's count becomes 12 of 16,
  so its score is divided by 12 instead of 5, and its weakest link costs it only a tiny, second-order amount.
  Across misreading rates from 5% to 40%, it never catches up.
- **Four voters: why the tie at 45%.** There, both situations are scored on what happens next, and what happens
  next depends only on the four parties, who look identical in both. So the two scores are the same number:
  −0.091047020.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`.*
