# Backlog: factor_crossover

1. Test the post-hoc two-curve rule min(factor, R (1 − ε)^n) on rules not used here, with every number written
   down first. (Started as `factor_branches`.)
2. Explain the region above ε ≈ 0.44, where whole Φ rises above Φ(η, 0) and depends on η.
3. Why (1,1,1,3) q3 stays on the factor past its predicted crossover (ε* = 0.423; matched at 0.44 and 0.48).
4. Why 2-of-5 at ε = 0.4 reads 30 × 0.6^5 = 2.3328 times Φ(η, 0).
5. Derive R (1 − ε)^n and the factor from the partition that attains the minimum.

Status: open as of 2026-11-28. Item 1 of `majority_factor_split/BACKLOG.md` (the split) is not answered here;
item 2 (the 0.648) is: 0.648 = 5 × 0.6^4 for 2-of-4 (post-hoc).

PR note: CI nudge after the atlas snapshot pin, so checks run on a human-authored commit.
PR note: second CI nudge after the post-main-merge atlas snapshot pin.
