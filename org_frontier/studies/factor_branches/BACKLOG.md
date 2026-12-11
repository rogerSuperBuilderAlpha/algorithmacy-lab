# Backlog: factor_branches

1. Identify g(ε), the n-independent extra factor on the extreme rules (1-of-n, n-of-n): 1 at ε ≤ 0.2, then
   0.715893, 0.590701, 0.457680, 0.387915 at ε = 0.3, 0.34, 0.38, 0.4. Pre-register a form and test it on 1-of-5
   and 5-of-5.
2. Find the ε between 0.2 and 0.3 where the extreme rules leave (1 − ε)^n (the grid had no point there).
3. Derive R (1 − ε)^n and the factor from the minimizing partitions; the rule is still empirical.
4. Rerun the non-extreme cases at η = 0.05 to check the rule does not depend on η (`factor_crossover` showed this
   only for 2-of-4).
5. The region above ε ≈ 0.44, left open in `factor_crossover/BACKLOG.md` item 2.

Status: open as of 2026-11-28. Closes item 1 of `factor_crossover/BACKLOG.md` (the rule held on new non-extreme rules).

PR note: CI nudge after the atlas snapshot pin, so checks run on a human-authored commit.
