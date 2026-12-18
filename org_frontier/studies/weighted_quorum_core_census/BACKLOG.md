# Backlog — weighted_quorum_core_census (O01)

1. Pin down the exact `η` where `2111q2`'s top/whole ratio dips below `n + 1 = 5` (observed at
   `η = 0.40`, `ratio = 4.8046`) and rebounds above 6 by `η = 0.45` (`6.1942`).
2. Derive why zero-deterministic-core asymmetric rules (`3221q4`, `2111q3`) have rising or symmetric
   top/whole ratios across `η ∈ (0, 0.5)`, whereas deterministic-core asymmetric rules (`top_phi(0) = 2`)
   all fall.
3. Upstream PyPhi PRs from the instrument audit:
   - Fix `sia()` short-circuiting on negative `phi` (`pyphi/new_big_phi/__init__.py:389`).
   - Fix dead-code typo `if partitions == "GENERAL":` -> `if partition_scheme == "GENERAL":`
     (`pyphi/new_big_phi/__init__.py:352`).
