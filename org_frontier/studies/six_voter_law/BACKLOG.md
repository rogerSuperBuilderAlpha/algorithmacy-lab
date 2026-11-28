# Backlog: six_voter_law

1. A weighted six-voter rule, e.g. (1,1,1,1,2,2) quota 4, against the generalized R; the weighted rules at four
   voters drifted with η (`weighted_ratio_law`).
2. Party-side flips at six voters: does the two-curve rule of `factor_crossover` / `factor_branches` hold with
   n = 6 (a seven-node case needs about 1.5 CPU-hours per ε)?
3. Whether the top tie set at η = 0.05 (the coordinator with any 1, 2 or 3 voters) grows with smaller η for every
   quota, to be rechecked with tie-aware scoring.

Status: open as of 2026-11-28. Item 1 of `quorum_ratio_law`'s limits (n ≤ 5) is lifted to n = 6 for equal weights.

PR note: CI nudge after the atlas snapshot pin, so checks run on a human-authored commit.
